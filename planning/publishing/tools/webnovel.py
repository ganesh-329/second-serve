#!/usr/bin/env python3
"""Keep the Webnovel files in step with the book.

The book (arc1.md, arc2.md, arc3.md on the main branch) is the only text anyone edits.
The Webnovel files (webnovel/NNN_Title.md on duet/webnovel) are built from it, so an
edit made in the book lands in the Webnovel files too and can't be missed.

  python3 -I planning/publishing/tools/webnovel.py map WN_DIR       write webnovel_map.tsv from existing Webnovel files (one-off)
  python3 -I planning/publishing/tools/webnovel.py build WN_DIR     rebuild every Webnovel file from the book
  python3 -I planning/publishing/tools/webnovel.py check WN_DIR     report any Webnovel file that differs from the book (exit 1)

Run from the repo root of the main branch. WN_DIR is the webnovel/ folder of a duet/webnovel checkout.
webnovel_map.tsv (next to this script) lists each Webnovel file, its book chapter and the opening words
of its first and last paragraphs. The cuts between Webnovel chapters matter (each one ends on a hook), so
build never moves a cut and stops whenever an edit touches the first or last paragraph of a Webnovel
chapter: someone checks that cut and its hook, updates the row, then builds again.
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
                errors.append(f"{f}: anchor found {len(hits)} times in chapter {ch}: {anchor!r}")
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
                errors.append(f"{f}: its last paragraph changed, so the cut and its hook need a look. "
                              f"Expected it to start {ending!r}, found {(chunk[-1][:ANCHOR_LEN] if chunk else '')!r}. "
                              f"Check where this Webnovel chapter ends, then update its 'ending' (and the next file's 'anchor' if the cut moves) in webnovel_map.tsv.")
                continue
            out[f] = "# " + title + "\n\n" + "\n\n".join(chunk) + "\n"
    if errors:
        sys.exit("\n".join(errors))
    return out


def cmd_build(wn_dir):
    changed = 0
    for f, text in render().items():
        p = os.path.join(wn_dir, f)
        old = open(p, encoding="utf-8").read() if os.path.exists(p) else None
        if old != text:
            with open(p, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
            changed += 1
            print("updated", f)
        n = len(text.split())
        if n < 1200 or n > 2600:
            print(f"length warning: {f} is {n} words (target 1,500 to 2,500); check the split and its ending hook")
    print(f"{changed} Webnovel files changed")


def cmd_check(wn_dir):
    bad = []
    for f, text in render().items():
        p = os.path.join(wn_dir, f)
        if not os.path.exists(p) or open(p, encoding="utf-8").read() != text:
            bad.append(f)
    for f in bad:
        print("out of step:", f)
    for f, text in render().items():
        n = len(text.split())
        if n < 1200 or n > 2600:
            print(f"length warning: {f} is {n} words (target 1,500 to 2,500); check the split and its ending hook")
    print(f"{len(bad)} Webnovel files differ from the book")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("map", "build", "check"):
        sys.exit(__doc__)
    {"map": cmd_map, "build": cmd_build, "check": cmd_check}[sys.argv[1]](sys.argv[2])
