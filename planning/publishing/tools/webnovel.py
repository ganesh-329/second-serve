#!/usr/bin/env python3
"""Report where the Webnovel files and the book differ. It never changes a Webnovel file.

The book (arc1.md, arc2.md, arc3.md on the main branch) is where edits are made first. Claude Code then
copies each edit into the matching Webnovel file (webnovel/NNN_Title.md on duet/webnovel) by hand. This
script tells it exactly where, so it doesn't have to reread the chapters.

  python3 -I planning/publishing/tools/webnovel.py check WN_DIR   list every difference, file by file (exit 1 if any)
  python3 -I planning/publishing/tools/webnovel.py map WN_DIR     rewrite webnovel_map.tsv from the Webnovel files (after a cut moves)

Run from the repo root of the main branch. WN_DIR is the webnovel/ folder of a duet/webnovel checkout.
webnovel_map.tsv (next to this script) lists each Webnovel file, its book chapter, and the opening words
of its first and last paragraphs. The cuts between Webnovel chapters matter (each ends on a hook), so
check says plainly when an edit touches the first or last paragraph of a Webnovel chapter: that cut and
its hook need a look before the edit is copied.
"""
import os, re, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))
MAP = os.path.join(HERE, "webnovel_map.tsv")
ARCS = ["arc1.md", "arc2.md", "arc3.md"]
ANCHOR_LEN = 60


def paras(text):
    return [p.strip() for p in re.split(r"\n\s*\n", text.replace("\r", "")) if p.strip()]


def book_chapters():
    """{chapter number: [paragraphs of story text]} with headings, Continuity and arc-end lines removed."""
    out = {}
    for f in ARCS:
        t = open(f, encoding="utf-8").read().replace("\r", "")
        for block in re.split(r"\n(?=## Chapter )", t)[1:]:
            m = re.match(r"## Chapter (\d+):", block)
            body = block.split("**Continuity")[0]
            ps = paras(body)[1:]
            ps = [p for p in ps if not re.fullmatch(r"\*End of Arc \d+\.\*", p)]
            while ps and ps[-1] == "---":
                ps.pop()
            out[int(m.group(1))] = ps
    return out


def wn_files(wn_dir):
    return [f for f in sorted(glob.glob(os.path.join(wn_dir, "[0-9][0-9][0-9]_*.md")))
            if not os.path.basename(f).startswith("000")]


def wn_parts(path):
    ps = paras(open(path, encoding="utf-8").read())
    return ps[0][2:].strip(), ps[1:]


def cmd_map(wn_dir):
    book = book_chapters()
    rows, ch, pos = [], 1, 0
    for f in wn_files(wn_dir):
        title, ps = wn_parts(f)
        first = ps[0]
        while True:
            try:
                i = book[ch].index(first, pos)
                break
            except (ValueError, KeyError):
                ch, pos = ch + 1, 0
                if ch > max(book):
                    sys.exit(f"map: can't find the start of {os.path.basename(f)} in the book")
        rows.append((os.path.basename(f), str(ch), title, first[:ANCHOR_LEN], ps[-1][:ANCHOR_LEN]))
        pos = i + 1
    with open(MAP, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("file\tchapter\ttitle\tanchor\tending\n")
        for r in rows:
            fh.write("\t".join(x.replace("\t", " ") for x in r) + "\n")
    print(f"wrote {len(rows)} rows to {MAP}")


def load_map():
    rows = []
    for line in open(MAP, encoding="utf-8").read().splitlines()[1:]:
        f, ch, title, anchor, ending = line.split("\t")
        rows.append((f, int(ch), title, anchor, ending))
    return rows


CUT_NOTES = []


def render():
    """{file name: full text} built from the book and the map."""
    book, rows, out, errors = book_chapters(), load_map(), {}, []
    by_ch = {}
    for r in rows:
        by_ch.setdefault(r[1], []).append(r)
    for ch, parts in by_ch.items():
        ps = book.get(ch)
        if ps is None:
            errors.append(f"chapter {ch} not found in the book")
            continue
        starts = []
        for f, _, title, anchor, _ in parts:
            hits = [i for i, p in enumerate(ps) if p.startswith(anchor)]
            if len(hits) != 1:
                errors.append(f"{f}: its first paragraph changed in the book (opening {anchor!r} found {len(hits)} times in chapter {ch}). "
                              f"The cut before it needs a look: find where this Webnovel chapter should start, then run map after copying the edit.")
                starts.append(None)
            else:
                starts.append(hits[0])
        if None in starts:
            continue
        if starts[0] != 0 or starts != sorted(starts):
            errors.append(f"chapter {ch}: Webnovel starts are out of order or don't begin at the top")
            continue
        for k, (f, _, title, _, ending) in enumerate(parts):
            end = starts[k + 1] if k + 1 < len(parts) else len(ps)
            chunk = ps[starts[k]:end]
            while chunk and chunk[0] == "---":
                chunk = chunk[1:]
            while chunk and chunk[-1] == "---":
                chunk = chunk[:-1]
            if not chunk or not chunk[-1].startswith(ending):
                CUT_NOTES.append(f"{f}: the last paragraph (the hook) changed in the book. "
                                 f"It used to start {ending!r}; the book now ends this stretch with "
                                 f"{(chunk[-1][:ANCHOR_LEN] if chunk else '')!r}. Read the cut and decide where this chapter should end.")
            out[f] = "# " + title + "\n\n" + "\n\n".join(chunk) + "\n"
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    return out


def cmd_check(wn_dir):
    import difflib
    built = render()
    bad = 0
    changed = []
    for f, text in built.items():
        p = os.path.join(wn_dir, f)
        if not os.path.exists(p):
            print(f"== {f}: missing from {wn_dir}")
            bad += 1
            continue
        have = open(p, encoding="utf-8").read()
        if have == text:
            continue
        bad += 1
        changed.append(f)
        print(f"== {f}")
        hp, bp = paras(have), paras(text)
        sm = difflib.SequenceMatcher(a=hp, b=bp, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                continue
            where = f"after: {hp[i1 - 1][:70]!r}" if i1 > 0 else "at the top"
            print(f"  {op} ({where})")
            for x in hp[i1:i2]:
                print(f"    Webnovel now: {x}")
            for x in bp[j1:j2]:
                print(f"    Book says:    {x}")
    for note in CUT_NOTES:
        print("CUT:", note)
    print(f"{bad} Webnovel files differ from the book")
    for f in changed:
        n = len(built[f].split())
        if n < 1200 or n > 2600:
            print(f"length note: {f} would be {n} words (target 1,500 to 2,500)")
    sys.exit(1 if bad or CUT_NOTES else 0)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("map", "check"):
        sys.exit(__doc__)
    {"map": cmd_map, "check": cmd_check}[sys.argv[1]](sys.argv[2])
