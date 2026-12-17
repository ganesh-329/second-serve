#!/usr/bin/env python3
"""Check one volleyball set from a plain-text match log.

Prints the score after every rally, who served it, and both teams'
rotations, and lists every error it finds: a server out of order, a libero
serving or in the front row, an illegal substitution, too many
substitutions, a rally after the set was over, a set that ends at a score
where nobody has won it, and every "expect" check in the log that the
rallies don't support.

Rules are the FIVB 2009-2012 rules in force for the 2012 school year
(see RULES_2012.md): the libero may not serve; six substitutions a set; a
starter leaves once and comes back once, only for the player who replaced
him; a completed rally between two libero replacements.

Usage:
    python3 -I rotation.py LOG_FILE
    python3 -I rotation.py LOG_FILE --quiet      (errors and summary only)

The log format is in MATCH_LOG_FORMAT.md. Standard library only.
Exit code: 0 if no errors, 1 if errors, 2 if the log can't be read.
"""

import copy
import sys

MAX_SUBS = 6
MAX_SOLUTIONS = 1000      # stop counting consistent fills after this many
MAX_BRANCHES = 500000     # give up on a fill search after this many branches


class LogProblem(Exception):
    """The log itself is malformed (not a volleyball error)."""


# ---------------------------------------------------------------- parsing

def parse_score(text, lineno):
    parts = text.split("-")
    if len(parts) != 2 or not all(p.strip().isdigit() for p in parts):
        raise LogProblem(f"line {lineno}: '{text}' is not a score like 12-10")
    return int(parts[0]), int(parts[1])


def parse(lines):
    """Turn the log into a header dict and a list of commands."""
    head = {"names": {}, "lineup": {}, "libero": {}, "first": None,
            "start": (0, 0), "target": 25}
    cmds = []
    for lineno, raw in enumerate(lines, 1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        parts = [p.strip() for p in line.split(";")]
        main = parts[0].split()
        extras = parts[1:]
        word = main[0]
        low = word.lower()

        if low == "team" and len(main) >= 3 and main[1] in ("A", "B"):
            head["names"][main[1]] = " ".join(main[2:])
        elif word in ("A:", "B:"):
            head["lineup"][word[0]] = main[1:]
        elif low == "libero" and len(main) == 3 and main[1] in ("A", "B") and not cmds:
            head["libero"][main[1]] = main[2]
        elif low == "first" and len(main) == 2 and main[1] in ("A", "B"):
            head["first"] = main[1]
        elif low == "start" and len(main) == 2:
            head["start"] = parse_score(main[1], lineno)
        elif low == "target" and len(main) == 2 and main[1].isdigit():
            head["target"] = int(main[1])
        elif word in ("A", "B") and len(main) == 1:
            cmd = {"kind": "rally", "winner": word, "line": lineno}
            for ex in extras:
                bits = ex.split(None, 1)
                if len(bits) == 2 and bits[0].lower() == "expect":
                    cmd["expect"] = parse_score(bits[1], lineno)
                elif len(bits) == 2 and bits[0].lower() == "server":
                    cmd["server"] = bits[1].strip()
                elif bits and bits[0].lower() == "note":
                    cmd["note"] = ex[4:].strip()
                else:
                    raise LogProblem(f"line {lineno}: don't understand '; {ex}'")
            cmds.append(cmd)
        elif low == "sub" and len(main) == 5 and main[1] in ("A", "B") and main[3] == "for":
            cmds.append({"kind": "sub", "team": main[1], "in": main[2],
                         "out": main[4], "line": lineno})
        elif low == "libero" and len(main) == 4 and main[1] in ("A", "B") and main[2] == "for":
            cmds.append({"kind": "libero_in", "team": main[1], "out": main[3],
                         "line": lineno})
        elif low == "libero" and len(main) == 3 and main[1] in ("A", "B") and main[2] == "out":
            cmds.append({"kind": "libero_out", "team": main[1], "line": lineno})
        elif low == "check" and len(main) == 2:
            cmds.append({"kind": "check", "score": parse_score(main[1], lineno),
                         "line": lineno})
        elif low == "server" and len(main) >= 3 and main[1] in ("A", "B"):
            cmds.append({"kind": "server", "team": main[1],
                         "name": " ".join(main[2:]), "line": lineno})
        elif low == "rot" and len(main) >= 3 and main[1] in ("A", "B"):
            cmds.append({"kind": "rot", "team": main[1], "court": main[2:],
                         "line": lineno})
        elif low == "fill" and len(main) == 2:
            cmds.append({"kind": "fill", "score": parse_score(main[1], lineno),
                         "line": lineno})
        elif low == "end" and len(main) == 1:
            cmds.append({"kind": "end", "line": lineno})
        else:
            raise LogProblem(f"line {lineno}: don't understand '{line}'")

    for side in ("A", "B"):
        if side not in head["lineup"]:
            raise LogProblem(f"no lineup line for team {side} ('{side}: name name ...')")
        head["names"].setdefault(side, "Team " + side)
    if len(head["lineup"]["A"]) != len(head["lineup"]["B"]):
        raise LogProblem("the two lineups have different numbers of players")
    if len(head["lineup"]["A"]) < 2:
        raise LogProblem("a lineup needs at least two players")
    if head["first"] is None:
        raise LogProblem("no 'first A' or 'first B' line (who serves first)")
    for side, name in head["libero"].items():
        if len(head["lineup"][side]) != 6:
            raise LogProblem("a libero only makes sense with six players on court")
        if name in head["lineup"][side]:
            raise LogProblem(f"libero {name} is also in team {side}'s lineup")
    return head, cmds


# ---------------------------------------------------------------- state

class Team:
    def __init__(self, side, name, lineup, libero):
        self.side = side
        self.name = name
        self.court = list(lineup)          # index 0 = position 1 (server)
        self.starters = set(lineup)
        self.libero = libero
        self.libero_for = None             # the back-row player the libero replaced
        self.libero_changed_at = None      # rally count at the last libero change
        self.subs = 0
        self.replaced_by = {}              # starter -> the sub who replaced him
        self.came_back = set()             # starters who came back once
        self.used_subs = set()             # subs who have been on court
        self.done = set()                  # players who may not come back this set

    def front_row(self):
        # positions 2, 3, 4 with six players
        return self.court[1:4] if len(self.court) == 6 else []

    def rotate(self):
        self.court = self.court[1:] + self.court[:1]

    def show(self):
        return " ".join(f"{i + 1}:{p}" for i, p in enumerate(self.court))


class State:
    def __init__(self, head):
        self.head = head
        self.team = {s: Team(s, head["names"][s], head["lineup"][s],
                             head["libero"].get(s)) for s in ("A", "B")}
        self.score = {"A": head["start"][0], "B": head["start"][1]}
        self.serving = head["first"]
        self.rallies = 0
        self.over = self.set_won() is not None
        self.rows = []      # printed timeline
        self.errors = []

    def label(self):
        return f"{self.score['A']}-{self.score['B']}"

    def set_won(self):
        t = self.head["target"]
        for s, o in (("A", "B"), ("B", "A")):
            if self.score[s] >= t and self.score[s] - self.score[o] >= 2:
                return s
        return None

    def err(self, cmd, text):
        self.errors.append(f"line {cmd['line']} (at {self.label()}): {text}")


# ---------------------------------------------------------------- the rules

def do_rally(st, cmd):
    if st.over:
        st.err(cmd, f"a rally after the set was already over at {st.label()}")
    serve_team = st.team[st.serving]
    server = serve_team.court[0]
    if serve_team.libero and server == serve_team.libero:
        st.err(cmd, f"libero {server} is serving (not allowed under the 2009-2012 rules)")
    if "server" in cmd and cmd["server"] != server:
        st.err(cmd, f"the log says {cmd['server']} serves this rally, "
                    f"but the rotation gives {server} ({serve_team.name})")
    winner = cmd["winner"]
    st.score[winner] += 1
    st.rallies += 1
    side_out = winner != st.serving
    pending = None
    if side_out:
        st.team[winner].rotate()
        st.serving = winner
        t = st.team[winner]
        if t.libero and t.libero in t.front_row():
            # in a real match the replaced player comes back at this moment
            back = t.libero_for
            t.court[t.court.index(t.libero)] = back
            t.libero_for = None
            t.libero_changed_at = st.rallies
            pending = (f"libero {t.libero} would rotate to the front row, "
                       f"so {back} comes back for him")
    if "expect" in cmd:
        got = (st.score["A"], st.score["B"])
        if got != cmd["expect"]:
            st.err(cmd, f"the log expects {cmd['expect'][0]}-{cmd['expect'][1]} "
                        f"after this rally, the rallies give {st.label()}")
    won = st.set_won()
    st.rows.append({
        "n": st.rallies, "line": cmd["line"], "server": server,
        "serve_side": serve_team.side, "winner": winner,
        "score": st.label(), "side_out": side_out,
        "A": st.team["A"].show(), "B": st.team["B"].show(),
        "note": cmd.get("note", ""), "won": won,
    })
    if pending:
        st.rows.append({"event": pending, "line": cmd["line"]})
    if won and not st.over:
        st.over = True


def do_sub(st, cmd):
    t = st.team[cmd["team"]]
    p_in, p_out = cmd["in"], cmd["out"]
    if p_out not in t.court:
        st.err(cmd, f"{p_out} is not on court for {t.name}, so he can't go off")
        return
    if t.libero in (p_in, p_out):
        st.err(cmd, "the libero is never part of a normal substitution")
        return
    if p_in in t.court:
        st.err(cmd, f"{p_in} is already on court")
        return
    before = len(st.errors)
    if t.subs >= MAX_SUBS:
        st.err(cmd, f"{t.name} already used {MAX_SUBS} substitutions in this set")
    if p_in in t.starters:
        # a starter coming back
        if p_in in t.came_back:
            st.err(cmd, f"starter {p_in} already left and came back once this set")
        elif p_in not in t.replaced_by:
            st.err(cmd, f"starter {p_in} never left, so he can't come back")
        elif t.replaced_by[p_in] != p_out:
            st.err(cmd, f"starter {p_in} can only come back for {t.replaced_by[p_in]}, "
                        f"the player who replaced him (and so to his own place)")
    else:
        # a substitute going on
        if p_in in t.done or p_in in t.used_subs:
            st.err(cmd, f"substitute {p_in} already played and left this set; "
                        f"he can't come on again")
        if p_out not in t.starters:
            st.err(cmd, f"substitute {p_out} can only be replaced by the starter he replaced")
        elif p_out in t.came_back or p_out in t.replaced_by:
            st.err(cmd, f"starter {p_out} already left once this set")
    if len(st.errors) > before:
        return          # an illegal substitution is not carried out
    if p_in in t.starters:
        t.came_back.add(p_in)
        t.done.add(p_out)
    else:
        t.replaced_by[p_out] = p_in
        t.used_subs.add(p_in)
    t.court[t.court.index(p_out)] = p_in
    t.subs += 1
    st.rows.append({"event": f"sub {t.name}: {p_in} in for {p_out} "
                             f"(substitution {t.subs} of {MAX_SUBS})", "line": cmd["line"]})


def do_libero_in(st, cmd):
    t = st.team[cmd["team"]]
    if not t.libero:
        st.err(cmd, f"{t.name} has no libero in the log")
        return
    if t.libero in t.court:
        st.err(cmd, f"libero {t.libero} is already on court")
        return
    who = cmd["out"]
    if who not in t.court:
        st.err(cmd, f"{who} is not on court")
        return
    pos = t.court.index(who) + 1
    if pos in (2, 3, 4):
        st.err(cmd, f"{who} is in the front row (position {pos}); the libero only "
                    f"replaces a back-row player")
    if pos == 1 and st.serving == t.side:
        st.err(cmd, f"{who} is about to serve; the libero can't take his place "
                    f"(no libero serving under the 2009-2012 rules)")
    if t.libero_changed_at == st.rallies and st.rallies > 0:
        st.err(cmd, "two libero replacements need a completed rally between them")
    if pos in (2, 3, 4) or (pos == 1 and st.serving == t.side):
        return          # not carried out
    t.court[pos - 1] = t.libero
    t.libero_for = who
    t.libero_changed_at = st.rallies
    st.rows.append({"event": f"libero {t.name}: {t.libero} in for {who} "
                             f"(position {pos})", "line": cmd["line"]})


def do_libero_out(st, cmd):
    t = st.team[cmd["team"]]
    if not t.libero or t.libero not in t.court:
        st.err(cmd, "the libero is not on court")
        return
    if t.libero_changed_at == st.rallies and st.rallies > 0:
        st.err(cmd, "two libero replacements need a completed rally between them")
    back = t.libero_for
    t.court[t.court.index(t.libero)] = back
    t.libero_for = None
    t.libero_changed_at = st.rallies
    st.rows.append({"event": f"libero {t.name}: {back} back in for {t.libero}",
                    "line": cmd["line"]})


def do_check(st, cmd):
    got = (st.score["A"], st.score["B"])
    if got != cmd["score"]:
        st.err(cmd, f"the log expects {cmd['score'][0]}-{cmd['score'][1]} here, "
                    f"the rallies give {st.label()}")


def do_server(st, cmd):
    if st.serving != cmd["team"]:
        st.err(cmd, f"the log says {st.head['names'][cmd['team']]} serves next, "
                    f"but {st.head['names'][st.serving]} has the serve")
        return
    server = st.team[cmd["team"]].court[0]
    if server != cmd["name"]:
        st.err(cmd, f"the log says {cmd['name']} serves next, the rotation gives {server}")


def do_rot(st, cmd):
    t = st.team[cmd["team"]]
    if t.court != cmd["court"]:
        st.err(cmd, f"the log gives {t.name}'s rotation as {' '.join(cmd['court'])}, "
                    f"the rallies give {' '.join(t.court)}")


def do_end(st, cmd):
    if st.set_won() is None:
        st.err(cmd, f"the set ends here at {st.label()}, but nobody has won it "
                    f"({st.head['target']} points with a two-point lead)")


HANDLERS = {"rally": do_rally, "sub": do_sub, "libero_in": do_libero_in,
            "libero_out": do_libero_out, "check": do_check,
            "server": do_server, "rot": do_rot, "end": do_end}


# ---------------------------------------------------------------- running

def run_plain(head, cmds):
    """No 'fill' lines: one timeline, keep going after errors."""
    st = State(head)
    for cmd in cmds:
        HANDLERS[cmd["kind"]](st, cmd)
    return st


def orders(need_a, need_b):
    """Every order of need_a A-wins and need_b B-wins."""
    if need_a == 0 and need_b == 0:
        yield []
        return
    if need_a:
        for rest in orders(need_a - 1, need_b):
            yield ["A"] + rest
    if need_b:
        for rest in orders(need_a, need_b - 1):
            yield ["B"] + rest


class Search:
    def __init__(self):
        self.solutions = []
        self.count = 0
        self.branches = 0
        self.best = None      # (index reached, state) of the deepest dead branch
        self.gave_up = False


def run_search(head, cmds):
    """With 'fill' lines: try every order of winners in each gap and keep
    the orders that give no error anywhere in the set."""
    search = Search()

    def walk(st, i):
        if search.gave_up:
            return
        while i < len(cmds):
            cmd = cmds[i]
            if cmd["kind"] == "fill":
                need_a = cmd["score"][0] - st.score["A"]
                need_b = cmd["score"][1] - st.score["B"]
                if need_a < 0 or need_b < 0:
                    st.err(cmd, f"'fill {cmd['score'][0]}-{cmd['score'][1]}' is behind "
                                f"the score {st.label()}")
                    dead(st, i)
                    return
                for order in orders(need_a, need_b):
                    search.branches += 1
                    if search.branches > MAX_BRANCHES:
                        search.gave_up = True
                        return
                    branch = copy.deepcopy(st)
                    for w in order:
                        do_rally(branch, {"kind": "rally", "winner": w, "line": cmd["line"],
                                          "note": "(filled)"})
                    if branch.errors:
                        dead(branch, i)
                        continue
                    walk(branch, i + 1)
                return
            HANDLERS[cmd["kind"]](st, cmd)
            if st.errors:
                dead(st, i)
                return
            i += 1
        search.count += 1
        if len(search.solutions) < MAX_SOLUTIONS:
            search.solutions.append(st)

    def dead(st, i):
        if search.best is None or i > search.best[0]:
            search.best = (i, st)

    walk(State(head), 0)
    return search


# ---------------------------------------------------------------- output

def print_timeline(st, head, quiet):
    if quiet:
        return
    na, nb = head["names"]["A"], head["names"]["B"]
    print(f"A = {na}, B = {nb}. Positions are 1 (server) to {len(head['lineup']['A'])}.")
    print(f"Start {head['start'][0]}-{head['start'][1]}, "
          f"{head['names'][head['first']]} serves first, set to {head['target']}.")
    print()
    for row in st.rows:
        if "event" in row:
            print(f"        line {row['line']}: {row['event']}")
            continue
        flag = "  side out" if row["side_out"] else ""
        note = f"  {row['note']}" if row["note"] else ""
        print(f"{row['n']:3d}. {row['serve_side']} {row['server']:<12} serves, "
              f"{row['winner']} wins  {row['score']:>6}{flag}{note}")
        print(f"        A {row['A']}")
        print(f"        B {row['B']}")
        if row["won"]:
            print(f"        set to {head['names'][row['won']]} at {row['score']}")


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    quiet = "--quiet" in argv
    if len(args) != 1:
        print(__doc__)
        return 2
    try:
        with open(args[0], encoding="utf-8") as f:
            head, cmds = parse(f.read().splitlines())
    except (OSError, LogProblem) as e:
        print(f"Can't read the log: {e}")
        return 2

    if not any(c["kind"] == "fill" for c in cmds):
        st = run_plain(head, cmds)
        print_timeline(st, head, quiet)
        print()
        if st.errors:
            print(f"{len(st.errors)} error(s):")
            for e in st.errors:
                print(f"  - {e}")
            return 1
        print(f"No errors. Final score {st.label()}.")
        return 0

    search = run_search(head, cmds)
    if search.gave_up:
        print(f"Gave up after {MAX_BRANCHES} branches: the gaps are too long. "
              f"Split them with more 'check' or 'server' lines.")
        return 2
    if search.count:
        shown = "" if search.count <= MAX_SOLUTIONS else f" (counted up to {MAX_SOLUTIONS})"
        print(f"{search.count} order(s) of the unknown rallies fit every check{shown}. "
              f"The first one:")
        print()
        print_timeline(search.solutions[0], head, quiet)
        return 0
    i, st = search.best
    print("No order of the unknown rallies fits every check in the log.")
    print(f"The branch that got furthest stopped at line {cmds[i]['line']}. Its timeline:")
    print()
    print_timeline(st, head, quiet)
    print()
    print(f"{len(st.errors)} error(s) on that branch:")
    for e in st.errors:
        print(f"  - {e}")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
