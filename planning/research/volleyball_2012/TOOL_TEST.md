# rotation.py: test run, Dec 17, 2026

Result first: the tool works, and the book's 3 on 3 set 1 (ch 4 and ch 5) has **one error**. Between 6-7 and 10-10 in ch 4, the scores the text names and Kageyama's ace at 10-10 can't all be true. Everything else in the set, from 0-0 to 6-7 and from 10-11 to 23-25, fits the rotation exactly. Nothing in the book was changed; the fix belongs to prompt 03.

## 1. The book test: ch 4 and ch 5, the 3 on 3, set 1

Log: `logs/ch04_05_3on3_set1.log`. Every score and every server that the chapter text names is a check in the log: 76 checks on the 39 rallies the text tells. Where the text skips rallies (nine more), a `fill` line lets the tool try every order. The serving order comes from the text and the ch 4 Continuity block: Nagi's side Tsukishima, Yamaguchi, Nagi; Hinata's side Kageyama, Hinata, Tanaka. Nagi's side serves first.

Run:

```
python3 -I planning/research/volleyball_2012/rotation.py planning/research/volleyball_2012/logs/ch04_05_3on3_set1.log
```

Output (the end):

```
No order of the unknown rallies fits every check in the log.
The branch that got furthest stopped at line 29.
...
 19. B Hinata       serves, A wins    10-9  side out  third block, "at 9-9"
 20. A Nagi          serves, B wins   10-10  side out  Tanaka ties it
 21. B Tanaka       serves, B wins   10-11  Kageyama's ace

1 error(s) on that branch:
  - line 29 (at 10-10): the log says Kageyama serves this rally, but the rotation gives Tanaka (Hinata's side)
```

### The mismatch, in plain words

The text (arc1.md, ch 4) says:

> He did it again at 6-7, the same way ... (Tsukishima's second block)
> At 7-8, while Yamaguchi chased a stray ball into the corner ... (the King story)
> Tsukishima blocked Hinata a third time at 9-9 ... Tanaka tied it at 10-10, and Kageyama served an ace into the corner. ... 11-11.
> Two rallies later, at 13-12, it was Nagi's serve.

Why these can't all hold:

1. "Tanaka tied it at 10-10" comes right after Nagi's side went 10-9 up, so it is a side out, and Hinata's side rotates. Kageyama then serves the ace. So just before 10-10, Hinata's side must have had Tanaka as its server, which means it won the serve back twice between 7-8 and 10-9 (Kageyama, then Hinata, then Tanaka).
2. But between 7-8 and 10-9 Hinata's side scores only one point (8 to 9). Each time a side wins the serve back, it scores a point. One point can't be two side outs.
3. Taking the server names off the 10-10 to 12-11 rallies doesn't help either: then "at 13-12, it was Nagi's serve" breaks. The scores 7-8, 9-9 and 10-10 alone leave Nagi's side the wrong number of side outs.

The handoff's old note on this set ("Nagi must serve once between 3-6 and 10-9") pointed at the same stretch. The tool narrows it: the server names are fine; the score landmarks are not.

### What would fit (for prompt 03, not applied)

I tried dropping each landmark in the stretch, alone and in pairs, and ran the tool on each version. Exactly one pair works: **drop the score at the King story (7-8) and at the third block (9-9)**, keep everything else. Then exactly one order of rallies fits the rest of the set:

```
 11. B Tanaka       serves, A wins     4-7  side out
 12-17. Tsukishima serves six in a row: 5-7, 6-7, 7-7 (the second block), 8-7, 9-7, 10-7
 18. A Tsukishima   serves, B wins    10-8  side out
 19. B Kageyama     serves, B wins    10-9
 20. B Kageyama     serves, B wins   10-10  Tanaka ties it
 21. B Kageyama     serves, B wins   10-11  Kageyama's ace
 22. B Kageyama     serves, A wins   11-11  side out, Tsukishima tips
 23. A Yamaguchi    serves, A wins   12-11  Nagi tools Tanaka
 24. A Yamaguchi    serves, B wins   12-12  side out
 25. B Hinata       serves, A wins   13-12  side out, Nagi's serve next
```

So one possible fix: move the King story to a score on Tsukishima's run (7-7, 8-7 or 9-7), and put the third block on that run too (for example 9-7 or 10-7 instead of "at 9-9"), with Hinata's side coming back from 10-7 to 10-10 on Kageyama's serve before the ace. Other fixes exist if prompt 03 prefers to change a server instead (dropping all the score landmarks from 6-7 to 10-10 leaves three orders that fit). Which beat moves is a story choice, so it's prompt 03's.

### Ganesh's idea: change only the summary paragraph (tested Dec 17)

Ganesh (Dec 17): the King story at 7-8 is a scene, while the 9-9 and 10-10 lines are a one-paragraph summary after it, so the cleanest fix may be to change the numbers in that summary and leave the King scene alone. Prompt 03 should weigh both options and pick the one that disturbs the story least.

Tested with the checker, book unchanged:

- **Summary numbers only, King left at 7-8: does not fit.** I tried the third block at every score from 7-8 to 10-10, dropped the 9-9 and 10-10 numbers altogether, and gave the ace to Hinata or Tanaka instead of Kageyama. None fits. The reason is the King's own score: once Hinata's side leads 7-8 after the 7-7 block, it can win only two more rallies before 10-10, and Kageyama cannot be serving at 10-10 on any order of rallies.
- **Smallest fix that fits: two numbers, no scene moves.** Change the King scene's "At 7-8" to "At 7-7" (or 8-7), and the summary's "a third time at 9-9" to "at 9-7" (or 8-7). "Tanaka tied it at 10-10", the ace, 11-11 and everything after stay. The set then runs as the table above: Tsukishima serves Nagi's side to 10-7, Hinata's side comes back with three straight, the last two on Kageyama's serve, and Tanaka ties it. Checked: King 7-7 with the third block at 7-7, 8-7 or 9-7 all fit; King 8-7 fits with the block at 8-7 or 9-7.
- What changes for the reader: the King talk happens with Hinata's side level or behind, and the summary becomes a comeback for Hinata's side, which may suit Tanaka tying it. Prompt 03 decides.

### Everything else in the set fits

- 0-0 to 6-7: every named server and score fits (Tsukishima, Kageyama to 0-5, Yamaguchi at 1-5 and 2-5, Hinata at 2-6, Nagi's net serve at 3-6).
- 10-11 to 23-25: run on its own from 11-11 with the rotation the text gives there, no errors. Every ch 5 server matches the ch 5 Continuity block, and the set ends at 23-25, the canon score.
- The ch 5 Continuity block says Hinata's side serves first in set 2. That fits the rule that the side which served first in one set receives first in the next [memory; not re-read in the 2009-2012 text].

## 2. Self-tests (made-up logs, to make sure the tool fails loudly)

Each was run with `python3 -I`; all gave the expected answer.

| Test | Expected | Got |
| --- | --- | --- |
| Six a side, libero, pinch server and the starter coming back (`logs/example_six.log`) | no errors, 3-2 | no errors, 3-2; libero auto-replaced when he would rotate to the front row |
| Same log with a wrong server named at 2-2 | one server error | "the log says Asahi serves this rally, but the rotation gives Iwaizumi (Seijoh)" |
| Libero put in for the player about to serve | error, not carried out | error, and the libero stays off |
| Starter coming back for the wrong player | error, not carried out | "starter a2 can only come back for s1" |
| Substitute who left coming back; starter leaving twice | two errors | both reported |
| Seventh substitution | error | "already used 6 substitutions" |
| Rally after 25-20; rally after 15-12 with `target 15` | error each | "a rally after the set was already over" |
| `end` at 25-24 | error | "nobody has won it"; 26-24 passes |
| `expect` score wrong | error | reported with both scores |
| Unknown line (`C`), a `;` inside a note | the log is refused, exit 2 | refused with the line number |
| `fill` to a score behind the current score | error | reported |
| `fill` where one order fits / none fits | count and first fit / furthest branch and its error | both correct |

## 3. Limits worth knowing

- It doesn't check overlap at the moment of the serve; the book never gives positions that precisely.
- Names are one word each, and a note can't contain `;` or `#`.
- A long `fill` gap can explode (every order of, say, twenty rallies). The tool gives up after 500,000 branches and says to add more `check` lines.
- It checks one set per log.

## 4. Rerun after the B19 fix (Dec 17, prompt 02)

Ganesh chose the two-number fix (prompt 02, B19), and it is now in the book: the King story's "At 7-8" is "At 7-7", and the summary's "a third time at 9-9" is "at 9-7". The summary also says Hinata's side "took the next three, the last of them Tanaka's, to tie it at 10-10", so a reader isn't left to work out how 10-7 became 10-10. The log now checks 10-7, 10-8 and 10-9 as Hinata's side's points. Prompt 03 marks this item Already fixed.

Run on the whole of set 1 (ch 4 and ch 5), same command as above. Result: exit 0, **1 order of the unknown rallies fits every check, no errors**, set to Hinata's side at 23-25. The changed stretch:

```
  9. B Hinata       serves, A wins     3-6  side out  Tsukishima's first block on Hinata
 10. A Nagi         serves, B wins     3-7  side out  Nagi's first serve, into the net
 11. B Tanaka       serves, A wins     4-7  side out  (filled)
 12. A Tsukishima   serves, A wins     5-7  (filled)
 13. A Tsukishima   serves, A wins     6-7  (filled)
 14. A Tsukishima   serves, A wins     7-7  second block, "again at 6-7"
 15. A Tsukishima   serves, A wins     8-7  (filled)
 16. A Tsukishima   serves, A wins     9-7  (filled)
 17. A Tsukishima   serves, A wins    10-7  third block, "at 9-7" (Dec 17, B19: was 9-9)
 18. A Tsukishima   serves, B wins    10-8  side out  Hinata's side takes the next three
 19. B Kageyama     serves, B wins    10-9
 20. B Kageyama     serves, B wins   10-10  the last of them Tanaka's, ties it
 21. B Kageyama     serves, B wins   10-11  Kageyama's ace
 22. B Kageyama     serves, A wins   11-11  side out  Tsukishima tips
 23. A Yamaguchi    serves, A wins   12-11  Nagi tools Tanaka
```
