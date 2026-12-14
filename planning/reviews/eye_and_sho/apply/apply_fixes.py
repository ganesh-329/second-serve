#!/usr/bin/env python3
"""Apply the eye and Sho review (fixes.json, next to this script) to the book and to the Webnovel files.

  python3 -I planning/reviews/eye_and_sho/apply/apply_fixes.py --book BOOK --wn WN --part PART [--skip IDS] [--dry-run]
  python3 -I planning/reviews/eye_and_sho/apply/apply_fixes.py --book BOOK --wn WN --verify

BOOK  a checkout of claude/ecstatic-sagan-930qnw (has arc1.md)
WN    a checkout of duet/webnovel (has webnovel/)
PART  arc1, arc2, arc3, bible or all. arc1/arc2/arc3 = that arc's chapter fixes and Continuity quotes
      (arc3 also renames Webnovel 083 and 095 and fixes the ch 44 title in handofff.md and CHAPTER_MAP.md);
      bible = the eye and decision lines in "story bible.md".
--skip  comma-separated fix IDs to leave out (for example D013-05,D004-03). A Continuity fix tied to a
        skipped ID (its "with" field) is skipped with it.

How each fix is matched:
- kind "book": Old must appear exactly once in that chapter's prose (from "## Chapter N:" up to its
  "**Continuity" block). Continuity blocks often quote the same line, so the whole file is never searched.
- kind "continuity": Old must appear exactly once in that chapter's Continuity block.
- kind "file": Old must appear exactly once in the whole file.
- The Webnovel copy: Old must appear exactly once in the Webnovel file the fix names (some short lines
  appear in several Webnovel files, so webnovel/ as a whole is never searched).
Old and New are stored with LF line endings. The arc files and the bible use CRLF; this script reads each
file's own line ending and writes it back the same way.

It is safe to run again: a fix whose New text is already in place reports "already" and is not applied
twice. Nothing is committed, pushed, staged or deleted. Exit code 1 if any fix failed.
"""
import argparse, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FIXES = json.load(open(os.path.join(HERE, "fixes.json"), encoding="utf-8"))["fixes"]
BOOK_BRANCH, WN_BRANCH = "claude/ecstatic-sagan-930qnw", "duet/webnovel"
RENAMES = {f["wn_rename"][0]: f["wn_rename"][1] for f in FIXES if f.get("wn_rename")}


def wn_path(wn, name):
    """The Webnovel file a fix names, or its new name once the rename has been done."""
    p = os.path.join(wn, "webnovel", name)
    if not os.path.exists(p) and name in RENAMES:
        return os.path.join(wn, "webnovel", RENAMES[name])
    return p


def branch(path):
    r = subprocess.run(["git", "-C", path, "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True)
    return r.stdout.strip()


def read(path):
    raw = open(path, encoding="utf-8", newline="").read()
    crlf = "\r\n" in raw
    if crlf and re.search(r"(?<!\r)\n", raw):
        sys.exit(f"STOP: {path} mixes CRLF and LF line endings. Nothing was changed in it.")
    return raw.replace("\r\n", "\n"), crlf


def write(path, text, crlf):
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text.replace("\n", "\r\n") if crlf else text)


def chapter_region(text, ch, which):
    m = re.search(rf"^## Chapter {ch}:", text, re.M)
    if not m:
        return None
    n = re.search(r"^## Chapter \d+:", text[m.end():], re.M)
    end = m.end() + n.start() if n else len(text)
    c = text.find(f"**Continuity (ch {ch}", m.start(), end)
    if c < 0:
        return None
    return (m.start(), c) if which == "book" else (c, end)


def apply_one(text, region, old, new):
    """Returns (status, new_text)."""
    s, e = region
    part = text[s:e]
    k = part.count(old)
    if old in new:  # an addition: New is Old plus new text
        if new in part:
            return "already", text
    elif k == 0 and (new == "" or new in part):
        return "already", text
    if k == 1:
        return "applied", text[:s] + part.replace(old, new) + text[e:]
    return f"FAILED (Old found {k} times)", text


def run(args):
    book, wn = os.path.abspath(args.book), os.path.abspath(args.wn)
    if not os.path.exists(os.path.join(book, "arc1.md")) or not os.path.isdir(os.path.join(wn, "webnovel")):
        sys.exit("STOP: --book must hold arc1.md and --wn must hold webnovel/.")
    if branch(book) != BOOK_BRANCH or branch(wn) != WN_BRANCH:
        sys.exit(f"STOP: --book is on {branch(book)!r} (want {BOOK_BRANCH}); --wn is on {branch(wn)!r} (want {WN_BRANCH}).")
    skip = skip_set(args.skip)
    parts = {"arc1": [1], "arc2": [2], "arc3": [3], "bible": ["bible"], "all": [1, 2, 3, "bible"]}[args.part]
    todo = [f for f in FIXES if f["arc"] in parts]
    todo.sort(key=lambda f: bool(f.get("wn_rename")))  # renames last, after the edits inside the file
    cache, rows, failed, one_side, renamed_away = {}, [], 0, [], {}

    def get(path):
        if path not in cache:
            cache[path] = list(read(path))
        return cache[path]

    for f in todo:
        if f["id"] in skip:
            rows.append((f["id"], "skipped", "skipped"))
            continue
        path = os.path.join(book, f["file"])
        text, _ = get(path)
        if f["kind"] == "file":
            region = (0, len(text))
        else:
            region = chapter_region(text, f["ch"], f["kind"])
            if region is None:
                rows.append((f["id"], "FAILED (chapter not found)", "-")); failed += 1; continue
        st, text2 = apply_one(text, region, f["Old"], f["New"])
        cache[path][0] = text2
        wst = "-"
        if f.get("wn"):
            wpath = wn_path(wn, f["wn"])
            if wpath in renamed_away:
                wpath = renamed_away[wpath]
            if not os.path.exists(wpath):
                wst = f"FAILED ({f['wn']} not found)"
            else:
                wtext, _ = get(wpath)
                wst, wtext2 = apply_one(wtext, (0, len(wtext)), f["Old"], f["New"])
                cache[wpath][0] = wtext2
        if f.get("wn_rename"):
            a, b, h1, h2 = f["wn_rename"]
            pa, pb = os.path.join(wn, "webnovel", a), os.path.join(wn, "webnovel", b)
            if os.path.exists(pb) and not os.path.exists(pa):
                wst = "already"
            elif os.path.exists(pa) and not os.path.exists(pb):
                if pa in cache:  # edits made to it in this run, not yet written
                    t, crlf = cache.pop(pa)
                else:
                    t, crlf = read(pa)
                if not t.startswith(h1 + "\n"):
                    wst = f"FAILED ({a} doesn't start with {h1!r})"
                else:
                    wst = f"applied (renamed {a} to {b})"
                    if args.dry_run:
                        cache[pa] = [t, crlf]
                    else:
                        write(pb, h2 + t[len(h1):], crlf)
                        os.remove(pa)
                        renamed_away[pa] = pb
            else:
                wst = f"FAILED (expected {a} and no {b})"
        for s in (st, wst):
            if s.startswith("FAILED"):
                failed += 1
        if (st.startswith("applied") and wst.startswith("FAILED")) or (st.startswith("FAILED") and wst.startswith("applied")):
            one_side.append(f["id"])
        rows.append((f["id"], st, wst))

    if not args.dry_run:
        for path, (text, crlf) in cache.items():
            if os.path.exists(path):
                write(path, text, crlf)

    print(f"{'DRY RUN, nothing written. ' if args.dry_run else ''}Part {args.part}: {len(todo)} fixes")
    print(f"{'ID':<9} {'book / other file':<34} Webnovel")
    for r in rows:
        print(f"{r[0]:<9} {r[1]:<34} {r[2]}")
    drafts = [f["id"] for f in todo if f.get("draft") and f["id"] not in skip]
    opts = [f"{f['id']} ({f['optional']})" for f in todo if f.get("optional") and f["id"] not in skip]
    if drafts:
        print("Drafts Ganesh reads before he commits:", ", ".join(drafts))
    if opts:
        print("Optional, his call:", "; ".join(opts))
    if one_side:
        print("LANDED IN ONLY ONE PLACE:", ", ".join(one_side))
    print(f"{failed} failed")
    sys.exit(1 if failed else 0)



def skip_set(arg):
    """The IDs given, plus every Continuity fix tied to one of them ("with"), so a skipped
    chapter fix never leaves its Continuity quote changed on its own."""
    skip = set(x.strip() for x in (arg or "").split(",") if x.strip())
    unknown = skip - {f["id"] for f in FIXES}
    if unknown:
        sys.exit("STOP: unknown --skip IDs: " + ", ".join(sorted(unknown)))
    return skip | {f["id"] for f in FIXES if f.get("with") in skip}


def verify(args):
    book, wn = os.path.abspath(args.book), os.path.abspath(args.wn)
    skip = skip_set(args.skip)
    bad = 0
    for f in FIXES:
        if f["id"] in skip:
            continue
        text, _ = read(os.path.join(book, f["file"]))
        region = (0, len(text)) if f["kind"] == "file" else chapter_region(text, f["ch"], f["kind"])
        part = text[region[0]:region[1]] if region else ""
        probs = []
        if f["New"] and part.count(f["New"]) != 1:
            probs.append(f"book: New found {part.count(f['New'])} times")
        if f["Old"] not in f["New"] and f["Old"] in part:
            probs.append("book: Old still there")
        if f.get("wn"):
            w, _ = read(wn_path(wn, f["wn"]))
            if f["New"] and w.count(f["New"]) != 1:
                probs.append(f"Webnovel {f['wn']}: New found {w.count(f['New'])} times")
            if f["Old"] not in f["New"] and f["Old"] in w:
                probs.append(f"Webnovel {f['wn']}: Old still there")
        if f.get("wn_rename"):
            a, b, _, h2 = f["wn_rename"]
            pb = os.path.join(wn, "webnovel", b)
            if os.path.exists(os.path.join(wn, "webnovel", a)) or not os.path.exists(pb) or not read(pb)[0].startswith(h2 + "\n"):
                probs.append(f"Webnovel rename {a} -> {b} not done")
        if probs:
            bad += 1
            print(f["id"], "; ".join(probs))
    print(f"verify: {len(FIXES) - len(skip)} fixes checked ({len(skip)} skipped), {bad} with problems")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--book", required=True)
    ap.add_argument("--wn", required=True)
    ap.add_argument("--part", choices=["arc1", "arc2", "arc3", "bible", "all"])
    ap.add_argument("--skip")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--verify", action="store_true")
    a = ap.parse_args()
    if a.verify:
        verify(a)
    elif not a.part:
        ap.error("--part is needed unless --verify")
    else:
        run(a)
