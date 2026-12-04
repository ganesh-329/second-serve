# Checker review: chapter 6 "Jackets" (attempt 2)

Dec 4, 2026. Report only. Inputs: original via `chapter.py extract 6`, `planning/editorial/revised/ch06.md`, `planning/editorial/changelog/ch06.md`, the attempt 1 review. Rubric: `editorial-review` skill under `EDITORIAL_REVISION_PROMPT.md`, `loop-constraints.md`, `RUN.md`, `NEW_CHAT_PROMPT.md`. Expected treatment: Phase 1 "moderate, no split".

## Verdict: APPROVE

### Evidence
- Mechanical: `lint.py` on the revised file flags only the 9 `---` scene breaks as dashes (false positive, same as the original); prose 3,450. `chapter.py stats 6 6`: 3,600 for the arc text. Delta -4.17%. `chapter.py facts 6 revised/ch06.md`: 34 of 34 quoted or italic facts, 15 of 15 scores; no misses.
- Diff against the original (CRLF normalised): 15 hunks, every one a cut or a trim inside an existing sentence. No scene added, cut, moved or merged. No spoken line changed. Notebook entries byte-identical (E2). Scores, servers and the match-point sequence untouched.
- Continuity block: identical to the original after blank-line and CRLF normalisation. No line removed or changed.
- Prior findings:
  1. [continuity] "twice as hard and nothing twice as smart": FIXED. Now "Satoshi's knee had gone at 20. He'd trained through 3 months of a sore knee and told nobody, and did everything twice as hard and nothing twice as smart." The ch 22 callback (arc2.md) and the bible's wound line ("twice as hard, and twice as smart") have their setup on the page. The explicit moral ("a 20-year-old ace who thought he couldn't break") stays cut, as asked. Added to the must-survive list.
  2. [overexplaining] "looking at the floor,": FIXED (dropped).
  3. [prose] "He sat back and looked at it.": FIXED ("He sat back."). The 2 "looked at" on number 4 stay.
- Nothing else changed since attempt 1: every other hunk is one the attempt 1 review listed under "What to keep" or the change log's "Small fixes" ("yelped", "Sugawara spoke next.", the recap's "and his legs moving before the ball was hit"). I judged those last 2 again: "Sugawara spoke next." removes a clumsy echo of "Hinata spoke 1st."; the legs-moving recap clause repeated the 16-19 dig the reader saw a few scenes earlier, and plan item 2 still cites 16-19. Both fine.
- Next chapter: ch 7 opens at Sakanoshita (the meat buns) after practice; nothing in it depends on a cut line. Alarm moved to Monday is consistent.
- Golden Week ("2 weeks" in prose, "3 weeks" in Continuity, Phase 1 D1) is still flagged to Ganesh and left unchanged. Correct.

### Findings (most severe first)
1. [prose] (optional, non-blocking) "He'd trained through 3 months of a sore knee and told nobody, and did everything twice as hard..." | Slight tense drift (past perfect, then simple past "did"), a by-product of the restored clause. Common in speech and easy to read. | If the maker touches it again: "and done everything". Not required.
2. [style] (judged, no action) "everything twice as hard and nothing twice as smart" | Checked against the negative-parallelism ban: it states what he did (all effort, no judgement) rather than a "not X, Y" correction, it is the original's wording, and ch 22 depends on it. Keep.

### What to keep (so the maker does not touch it)
- Every cut in the diff, as listed in the attempt 1 review and the change log.
- The knee sentence's placement between "He stopped at number 4 and looked at it." and "Sho underlined number 4. Twice.": the parallel shows itself.
- "The true answer had a dead man in it..." (it now carries the missing half alone), Daichi's "a bit longer" look, the 10x10 scene, Takeda's bows, Dad's "Mm"s and the shoe shop, Mio's scenes, the closing streetlight.

### Publishing split (APPROVE)

| Ch | Title | Split after (first 8 words of the last paragraph of Part 1) | Part 1 words | Part 2 words | Why here |
|---|---|---|---|---|---|
| 6 | Jackets | Hinata already had his on and was running | 1,773 | 1,687 | `---` scene break at 51%. Part 1 runs from the loss to the team getting its jackets (Satoshi's old jacket, "It fit."); Part 2 opens cleanly on "The gym door banged open." with Takeda's Seijoh news. The other breaks in range end on "He put the ball in the cart." (46%) or fall at 42% mid-aftermath. |
