#!/usr/bin/env python3
"""Chapter tools for arc1.md (ch 1 to 20), arc2.md (21 to 37) and arc3.md (38 to 54).
Numbers are the V2 numbers (Dec 17 rewrite; planning/revision/CHAPTER_MAP.md). Ch 38 "Light work" is
planned but not written yet: loops skip it with a note, and asking for it by number fails loudly.

  chapter.py stats [FIRST LAST]       prose words per chapter (default 1 to 13) and the total
  chapter.py extract N OUTDIR         writes OUTDIR/chNN_prose.md and OUTDIR/chNN_cont.md (LF)
  chapter.py replace N PROSE CONT     rewrites chapter N of its arc file in place, CRLF kept
  chapter.py check [FIRST LAST]       verifies extract then replace is a no-op (default 1 to 13)
  chapter.py facts N PROSE            lists quoted lines, *italic* thoughts and scores named in chapter N's
                                      current Continuity block that are missing from PROSE (a prompt for
                                      human or checker judgement, since Continuity bullets paraphrase)

"Prose" is the chapter from its "## Chapter N:" heading up to its "**Continuity (ch N)**" block.
Word counts exclude the heading line and the "---" scene breaks.
Run with: python3 -I planning/editorial/tools/chapter.py ...
"""
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ARCS = ((1, 20, "arc1.md"), (21, 37, "arc2.md"), (38, 54, "arc3.md"))
# Planned chapters whose heading is not in the arc file yet. Remove a number when its chapter goes in.
NOT_WRITTEN = {38: "Light work"}


def numbers(first, last):
    """The written chapters from first to last; says so on stderr when it skips a planned one."""
    out = []
    for n in range(first, last + 1):
        if n in NOT_WRITTEN:
            print(f"(ch {n} \"{NOT_WRITTEN[n]}\" is not written yet: skipped)", file=sys.stderr)
            continue
        out.append(n)
    return out


def arc_for(n):
    for first, last, name in ARCS:
        if first <= n <= last:
            return ROOT / name
    raise SystemExit(f"chapter {n}: no arc file covers it (1 to 54)")


def read_arc(n):
    if n in NOT_WRITTEN:
        raise SystemExit(f"chapter {n} (\"{NOT_WRITTEN[n]}\") is planned but not written yet")
    return arc_for(n).read_text(encoding="utf-8", newline="")


def trail(text, n):
    """The line endings the file already has after the chapter's Continuity block (usually CRLF CRLF;
    ch 25 has a single CRLF; the last chapter of an arc has whatever the file ends with). Kept as is."""
    start, end = bounds(text, n)
    chunk = text[start:end]
    return chunk[len(chunk.rstrip("\r\n")):]


def bounds(text, n):
    start = text.index(f"## Chapter {n}:")
    nxt = text.find(f"## Chapter {n + 1}:")
    end = len(text) if nxt == -1 else nxt
    # An unnumbered interlude between chapters (none since Dec 11) would end the chapter before it.
    inter = text.find("## Interlude:", start)
    if inter != -1 and inter < end:
        end = inter
    return start, end


def split_chapter(text, n):
    start, end = bounds(text, n)
    chunk = text[start:end].replace("\r\n", "\n")
    m = re.search(r"\*\*Continuity \(ch %d\b" % n, chunk)
    if not m:
        raise SystemExit(f"chapter {n}: no Continuity block found")
    return chunk[: m.start()].rstrip("\n"), chunk[m.start():].strip("\n")


def words(prose):
    body = prose.split("\n", 1)[1] if "\n" in prose else prose
    body = re.sub(r"^---\s*$", "", body, flags=re.M)
    return len(re.findall(r"\b[\w'-]+\b", body))


def cmd_stats(args):
    first, last = (int(args[0]), int(args[1])) if len(args) == 2 else (1, 13)
    total = 0
    for n in numbers(first, last):
        prose, _ = split_chapter(read_arc(n), n)
        title = prose.split("\n", 1)[0].replace("## ", "")
        w = words(prose)
        total += w
        print(f"{title:<42} {w:>6}")
    print(f"{'TOTAL':<42} {total:>6}")


def cmd_extract(args):
    n, out = int(args[0]), Path(args[1])
    out.mkdir(parents=True, exist_ok=True)
    prose, cont = split_chapter(read_arc(n), n)
    (out / f"ch{n:02d}_prose.md").write_text(prose + "\n", encoding="utf-8", newline="")
    (out / f"ch{n:02d}_cont.md").write_text(cont + "\n", encoding="utf-8", newline="")
    print(f"wrote {out}/ch{n:02d}_prose.md ({words(prose)} words) and ch{n:02d}_cont.md")


def build(prose_text, cont_text, end="\r\n\r\n"):
    body = (prose_text.rstrip("\n") + "\n\n" + cont_text.strip("\n")).replace("\r\n", "\n").replace("\n", "\r\n")
    return body + end


def cmd_replace(args):
    n = int(args[0])
    prose = Path(args[1]).read_text(encoding="utf-8")
    cont = Path(args[2]).read_text(encoding="utf-8")
    if not prose.lstrip().startswith(f"## Chapter {n}:"):
        raise SystemExit(f"prose file must start with '## Chapter {n}:'")
    if not re.match(r"\*\*Continuity \(ch %d\b" % n, cont.lstrip()):
        raise SystemExit(f"continuity file must start with '**Continuity (ch {n}...'")
    text = read_arc(n)
    start, end = bounds(text, n)
    built = build(prose, cont, trail(text, n))
    new = text[:start] + built + text[end:]
    arc_for(n).write_text(new, encoding="utf-8", newline="")
    print(f"replaced chapter {n} in {arc_for(n).name}: {end - start} -> {len(built)} chars")


SKIP_BULLET = re.compile(r"^\s*-\s*\**(for ch|next|review fixes)", re.I)


def tokens(t):
    t = t.replace("\u201c", '"').replace("\u201d", '"').replace("\u2019", "'").replace("\u2018", "'")
    return re.findall(r"[a-z0-9']+", t.lower())


def present(fact_tokens, prose_tokens, prose_bigrams):
    """Exact run for short facts; for longer ones, 75% of word pairs must appear in the prose.
    The looser test survives a dialogue tag cutting a quoted line in two."""
    k = len(fact_tokens)
    if k == 0:
        return True
    if k <= 3:
        return any(prose_tokens[i:i + k] == fact_tokens for i in range(len(prose_tokens) - k + 1))
    pairs = list(zip(fact_tokens, fact_tokens[1:]))
    return sum(1 for pr in pairs if pr in prose_bigrams) / len(pairs) >= 0.75


def cmd_facts(args):
    n = int(args[0])
    prose_tokens = tokens(Path(args[1]).read_text(encoding="utf-8"))
    prose_bigrams = set(zip(prose_tokens, prose_tokens[1:]))
    cont = split_chapter(read_arc(n), n)[1].replace("\u201c", '"').replace("\u201d", '"')
    wanted = []
    for line in cont.split("\n"):
        if SKIP_BULLET.match(line):
            continue
        line = line.replace("**", "")
        for q in re.findall(r'"([^"\n]*)"', line):          # pair quotes first, filter by length after
            wanted += [f for f in re.split(r"\.\.\.|\u2026", q)]
        wanted += re.findall(r"\*([^*\n]+?)\*", line)
    facts = []
    for w in wanted:
        tk = tokens(w)
        if len(tk) >= 3 and tk not in [f[1] for f in facts]:
            facts.append((w.strip(), tk))
    scores = sorted(set(re.findall(r"\b\d{1,2}-\d{1,2}\b", "\n".join(l for l in cont.split("\n") if not SKIP_BULLET.match(l)))))
    prose_text = " ".join(prose_tokens)
    miss = [w for w, tk in facts if not present(tk, prose_tokens, prose_bigrams)]
    miss_scores = [x for x in scores if x.replace("-", " ") not in prose_text and x not in Path(args[1]).read_text(encoding="utf-8")]
    print(f"chapter {n}: {len(facts) - len(miss)} of {len(facts)} quoted or italic facts present; "
          f"{len(scores) - len(miss_scores)} of {len(scores)} scores present")
    for w in miss:
        print("  missing line:  ", w)
    for x in miss_scores:
        print("  missing score: ", x)


def cmd_check(args):
    first, last = (int(args[0]), int(args[1])) if len(args) == 2 else (1, 13)
    bad = 0
    for n in numbers(first, last):
        text = read_arc(n)
        prose, cont = split_chapter(text, n)
        start, end = bounds(text, n)
        if build(prose, cont, trail(text, n)) != text[start:end]:
            print(f"chapter {n}: round trip differs")
            bad += 1
    print(f"round trip OK for chapters {first} to {last}" if not bad else f"{bad} chapter(s) differ")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    cmds = {"stats": cmd_stats, "extract": cmd_extract, "replace": cmd_replace, "check": cmd_check, "facts": cmd_facts}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        raise SystemExit(__doc__)
    cmds[sys.argv[1]](sys.argv[2:])
