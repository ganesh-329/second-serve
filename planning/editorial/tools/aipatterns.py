#!/usr/bin/env python3
"""AI-pattern scanner for Second Serve (Ganesh, Dec 10). Rules: planning/editorial/AI_PATTERNS.md.

  aipatterns.py [FIRST LAST]              counts per chapter and per pattern (default 1 to 46, interludes included)
  aipatterns.py show PATTERN [FIRST LAST] [LIMIT]   prints the matching lines (PATTERN is a column name or "all")
  aipatterns.py file PATH                 scans one draft file (prose up to its Continuity block), and lists the
                                          draft's phrases that the rest of the book already repeats
  aipatterns.py repeats [FIRST LAST] [MIN] narration phrases (4 to 6 words) repeated MIN+ times (default 6) across
                                          4+ chapters: stock gestures and beats that make the book tedious

Every hit is a place to look, never an automatic fix. The rule judges the slot, not the word: a line that
carries real meaning or a character's voice stays, or is rewritten naturally with its meaning kept. Synonym
swaps never fix a hit. Run with: python3 -I planning/editorial/tools/aipatterns.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import chapter as ch  # noqa: E402

# Norm words: a sentence that sets up an expectation, rule or cost that the next line then flips.
NORM = (r"(?:supposed to|should(?:n't)?|wasn't meant|weren't meant|meant to|had no (?:reason|business)|"
        r"no reason|nobody|no one|didn't have to|did not have to|knew better|wasn't allowed|weren't allowed|"
        r"not allowed|wasn't his|it cost|cost him|too (?:\w+)|couldn't|can't|wouldn't|never)")
FLIP_LINE = (r"(?:[A-Z][\w' -]{0,40}\b(?:anyway|regardless|all the same|either way)\.|"
             r"(?:It|He|She|They|Sho|That) (?:did|didn't|was|wasn't|worked|went|could|couldn't|had)\.|"
             r"(?:It|He|She|They|Sho) (?:did|went|was doing it|said it|did it) anyway\.)")

PATTERNS = {
    # 1. Ganesh's first rule: a line that states a norm, then a short line that flips it for effect.
    "flip": r"[^.!?\n]*\b" + NORM + r"\b[^.!?\n]*[.!?]\s+" + FLIP_LINE
            + r"|^(?:But|Still|Yet) [^.!?\n]{1,30}\.$",
    # Any narration sentence that ends on "anyway." (the flip's usual last word).
    "anyway_beat": r"(?:^|(?<=[.!?\"]\s))[A-Z][^.!?\n]{0,80}\banyway\.(?=\s|$)",
    # 2. One-word or two-word pivot sentences.
    "pivot": r"(?:^|(?<=[.!?]\s))(?:But|Except|Almost|Still|Mostly|Nearly|Until|Or not|Except it wasn't|Not quite|Not yet|Then again|And yet|Then)\.(?=\s|$)",
    # 3. Colon reveal: fragment, colon, punchline.
    "colon_reveal": r"(?:^|(?<=[.!?]\s))(?:The|His|Her|Their|One|Only) (?:catch|problem|answer|result|trouble|reason|difference|point|rest|truth|plan|thing|verdict|bad news|good news|worst part|best part|price|cost|lesson)\b[^.:\n]{0,20}:",
    # 4. Announcement or discovery frames.
    "announce": r"\b(?:[Hh]ere's the thing|[Hh]ere was the thing|[Tt]he thing was|[Tt]he (?:real|only) question was|[Tt]he truth was|[Ii]t turned out|(?:^|(?<=[.!?*]\s)|(?<=\*))Turns out|[Tt]he short answer|[Tt]he funny thing|[Ww]hat mattered was|[Tt]hat was the point|[Ww]hich was the point|[Tt]hat was the problem|[Ww]hich was the problem|[Tt]hat was the thing|[Tt]he good news|[Tt]he bad news|[Oo]n paper,)\b",
    # 5. Significance narration: telling the reader something matters.
    "significance": r"\b(?:[Tt]hat|[Tt]his|[Ii]t) (?:mattered|meant something|was important|counted for something)\b|\bwhich mattered\b|\bmattered more than\b",
    # 6. Flags that tell the reader something is interesting.
    "flag": r"\b(?:[Ss]urprisingly|[Ii]ronically|[Cc]ounterintuitively|[Ss]trangely(?: enough)?|[Oo]ddly(?: enough)?|[Ff]unnily enough|[Ss]omehow)\b",
    # 7. Hedges and softeners.
    "hedge": r"\b(?:seemed to|appeared to|seemed almost|almost seemed|a little bit|somewhat|(?<!the )(?<!a )(?<!what )(?<!that )(?<!this )(?<!any )(?<!some )(?:sort|kind) of(?! \w+ (?:that|who|which)\b)|in a way|more or less|rather)\b",
    # 8. Weasel quantities and fake intensifiers.
    "vague_qty": r"\b(?:a number of|a variety of|a range of|several|various|specifically|particularly|precisely)\b",
    # 9. Adjective doublets: "quiet and steady".
    "doublet": r"\b(?:quiet|calm|steady|soft|slow|careful|clean|simple|small|warm|cold|sharp|loud|low|flat|easy|tight|light|heavy|short|plain|even|patient|sure|certain)(?:,| and) (?:quiet|calm|steady|soft|slow|careful|clean|simple|small|warm|cold|sharp|loud|low|flat|easy|tight|light|heavy|short|plain|even|patient|sure|certain)\b",
    # 10. Anaphora bursts: "No warm-up. No coach. No excuses."
    "anaphora": r"(?:^|(?<=[.!?]\s))((?:No|Not|Every|Same|One|Too|Just|Never|All)) [^.!?\n]{1,30}[.!?]\s+\1 [^.!?\n]{1,30}[.!?](?:\s+\1 [^.!?\n]{1,30}[.!?])?",
    # 11. Present-participle openers that delay the subject.
    "ing_opener": r"(?:^|(?<=[.!?]\s))(?!(?:Nothing|Something|Everything|Anything|Morning|Evening|During|King|Spring|Ring|Thing|Being)\b)[A-Z][a-z]{2,}ing\b[^,.!?\n]{0,40},\s+(?:he|she|they|Sho|[A-Z][a-z]+)\b",
    # 12. Instructing the reader's imagination.
    "think_of": r"\b(?:Think of it|Think of|Picture it|Imagine it)\b",
    # 13. Objects with wants and feelings.
    "object_wants": r"\b(?:ball|gym|net|floor|court|air|room|silence|quiet|body|knees|legs|arms|shoulder|wall|clock|house|street|bus)\b (?:wanted|didn't care|knew|refused|decided|waited|held its breath|forgot|remembered|agreed|argued|complained|begged)\b",
    # 14. Enumerating previews: "There were three things wrong with it."
    "preview": r"\b(?:There (?:were|are) (?:two|three|four|five) (?:things|reasons|ways|problems|kinds|parts)|(?:Two|Three|Four) things)\b",
    # 15. Strawman setup: a belief stated only to be knocked down.
    "strawman": r"\b(?:Everyone (?:said|thought|knew|assumed)|Most people (?:would|think|thought|say)|People (?:always )?(?:said|thought|assume[d]?))\b",
    # Existing banned tics and words (NEW_CHAT_PROMPT.md "Style rules"), kept in the same count.
    "old_tic": r"\bfor a (?:moment|second|while|long time|beat)\b|\bsaid nothing\b|\bdidn't say anything\b|\bdidn't look at\b|\bwithout looking\b|\bwithout turning\b|\bvery quietly\b|\bfiled\b|[Ss]omething in his chest|\bThat was all\b",
    "negpar": r"\b(?:It|He|She|That|This)\s+(?:wasn't|isn't|didn't|hadn't|couldn't)\b[^.\n]{0,70}\.\s+(?:It|He|She|That|They|Just)\b(?! (?:was|did)n't)|\bNot [a-z]+(?:,| \w+,)?[^.\n]{0,30}\.\s+[A-Z]|\bnot\b[^.\n]{0,30},\s+but\b",
    "banned_word": r"\b(?:delve|crucial|seamless|robust|vibrant|testament|highlight|leverage|showcase|enhance|tapestry|intricate|pivotal|realm|nuanced|meticulous|underscore|foster|embark|resonate)\w*",
}
# The turn (Rule 1): a negative half, then a half that answers it (or the reverse), in one sentence or two.
TURN_NEG = (r"(?:n't\b|\bno\b|\bnever\b|\bnothing\b|\bnobody\b|\bno one\b|\bno idea\b|\bwas fine\b|\bsupposed to\b|"
            r"\bshould\b|\btoo \w+\b|\bonly\b|\bjust a\b|\bstopped being\b)")
TURN_HINGE = (r"\b(?:anyway|all the same|even so|regardless|at least|either way|long after|like everybody else|"
              r"like everyone else|kept (?:\w+ing|it|them|on)|did it|said it|"
              r"still (?:\w+ed|\w+s|had|was|got|went|did|made|knew|came|held|felt|could))\b")
SENT = r"[^.!?\n]+[.!?]"


def turns(body, masked):
    out = []
    for para, mpara in zip(re.split(r"\n\s*\n", body), re.split(r"\n\s*\n", masked)):
        sents = [(x.start(), x.end()) for x in re.finditer(SENT, mpara)]
        for i, (s, e) in enumerate(sents):
            ms = mpara[s:e]
            neg = re.search(TURN_NEG, ms)
            if neg and re.search(TURN_HINGE, ms[neg.end():]):
                out.append(para[s:e].strip())
            elif (i and len(ms.split()) <= 16 and re.search(TURN_HINGE, ms)
                  and re.search(TURN_NEG, mpara[sents[i - 1][0]:sents[i - 1][1]])):
                out.append((para[sents[i - 1][0]:sents[i - 1][1]] + " |" + para[s:e]).strip())
    return out


COLS = ["turn"] + list(PATTERNS)
# These run on narration only: dialogue is masked first, because people talk this way and a character's
# voice is judged by the reviewer, not by a regex.
NARRATION_ONLY = {"flip", "anyway_beat", "pivot", "colon_reveal", "announce", "significance", "flag", "hedge",
                  "vague_qty", "ing_opener", "think_of", "object_wants", "preview", "strawman"}


def mask_dialogue(body):
    """Blanks every "..." span (same length, newlines kept) so narration-only patterns skip dialogue."""
    return re.sub(r'"[^"]*"', lambda m: re.sub(r"[^\n]", "\x00", m.group(0)), body)


def units():
    out = []
    for n in range(1, 47):
        out.append((str(n), n))
    return out


def interludes(first=1, last=46):
    """Unnumbered interludes whose preceding chapter lies in FIRST to LAST-1 (an interlude sits between two chapters)."""
    res = []
    for name in ("arc1.md", "arc2.md", "arc3.md"):
        text = (ch.ROOT / name).read_text(encoding="utf-8").replace("\r\n", "\n")
        for m in re.finditer(r"^## Interlude: ([^\n]+)\n(.*?)(?=^\*\*Continuity)", text, flags=re.M | re.S):
            before = re.findall(r"^## Chapter (\d+):", text[:m.start()], flags=re.M)
            after = int(before[-1]) if before else 0
            if first <= after < last:
                label = "I-" + re.sub(r".*\((\w+)\).*", r"\1", m.group(1))[:6]
                res.append((label, m.group(2)))
    return res


def prose(n):
    text = ch.read_arc(n)
    p, _ = ch.split_chapter(text, n)
    body = p.split("\n", 1)[1]
    return re.sub(r"^---\s*$", "", body, flags=re.M)


def scan(body):
    hits = {k: [] for k in COLS}
    masked = mask_dialogue(body)
    hits["turn"] = [t[-240:] for t in turns(body, masked)]
    for k, pat in PATTERNS.items():
        for m in re.finditer(pat, masked if k in NARRATION_ONLY else body, flags=re.M):
            s = body.rfind("\n", 0, m.start()) + 1
            e = body.find("\n", m.end())
            e = len(body) if e == -1 else e
            line = body[s:e].strip()
            a = max(0, m.start() - s - 90)
            hits[k].append(line[a:m.end() - s + 60])
    return hits


def bodies(first=1, last=46):
    out = [(str(n), prose(n)) for n in range(first, last + 1)]
    out += interludes(first, last)
    return out


def cmd_table(args):
    first, last = (int(args[0]), int(args[1])) if len(args) >= 2 else (1, 46)
    short = {k: k[:7] for k in COLS}
    print("ch     words " + " ".join(f"{short[k]:>7}" for k in COLS))
    tot = {k: 0 for k in COLS}
    tw = 0
    for label, body in bodies(first, last):
        h = scan(body)
        w = len(re.findall(r"\b[\w'-]+\b", body))
        tw += w
        for k in COLS:
            tot[k] += len(h[k])
        print(f"{label:<6}{w:>6} " + " ".join(f"{len(h[k]):>7}" for k in COLS))
    print(f"{'ALL':<6}{tw:>6} " + " ".join(f"{tot[k]:>7}" for k in COLS))


def cmd_show(args):
    name = args[0]
    first, last = (int(args[1]), int(args[2])) if len(args) >= 3 else (1, 46)
    limit = int(args[3]) if len(args) >= 4 else 40
    shown = 0
    for label, body in bodies(first, last):
        h = scan(body)
        for k in (COLS if name == "all" else [name]):
            for line in h[k]:
                print(f"ch {label} [{k}] ...{line}...")
                shown += 1
                if shown >= limit:
                    return


# Court geography and plain match words repeat by necessity; they are not reported.
REPEAT_SKIP = re.compile(r"\b(?:side of the net|other side|far side|front row|back row|end line|the bench|of the court|"
                         r"the net|the ball|the floor|the left|the right|the antenna|the serve|the set)\b")
STOPW = set("the a an and of to in on at it he his him was had for with that as but is be by from she her they".split())


def ngrams(body):
    m = re.sub(r"\x00+", " | ", mask_dialogue(body))
    for sent in re.split(r"[.!?;:,|\n*>]+", m):
        w = re.findall(r"[A-Za-z']+", sent.lower())
        for n in (4, 5, 6):
            for i in range(len(w) - n + 1):
                g = w[i:i + n]
                if sum(x not in STOPW for x in g) >= 2:
                    yield " ".join(g)


def repeat_table(first=1, last=46, minc=6):
    import collections
    cnt, chs = collections.Counter(), collections.defaultdict(set)
    for label, body in bodies(first, last):
        for g in ngrams(body):
            cnt[g] += 1
            chs[g].add(label)
    rows = sorted(((c, len(chs[g]), g) for g, c in cnt.items()
                   if c >= minc and len(chs[g]) >= 4 and not REPEAT_SKIP.search(g)), reverse=True)
    out = []
    for c, nc, g in rows:
        if any(g in h for _, _, h in out):
            continue
        out.append((c, nc, g))
    return out


def cmd_repeats(args):
    first, last = (int(args[0]), int(args[1])) if len(args) >= 2 else (1, 46)
    minc = int(args[2]) if len(args) >= 3 else 6
    print("count chapters phrase")
    for c, nc, g in repeat_table(first, last, minc):
        print(f"{c:>5} {nc:>8} {g}")


def cmd_file(args):
    text = Path(args[0]).read_text(encoding="utf-8").replace("\r\n", "\n")
    body = text.split("**Continuity")[0]
    for k, lines in scan(body).items():
        for line in lines:
            print(f"[{k}] ...{line}...")
    book = {g: c for c, nc, g in repeat_table()}
    seen = set()
    for g in ngrams(body):
        if g in book and g not in seen:
            seen.add(g)
            print(f"[repeat] '{g}' is already used {book[g]} times in ch 1 to 46: use it only if nothing plainer fits")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "show":
        cmd_show(a[1:])
    elif a and a[0] == "repeats":
        cmd_repeats(a[1:])
    elif a and a[0] == "file":
        cmd_file(a[1:])
    else:
        cmd_table(a)
