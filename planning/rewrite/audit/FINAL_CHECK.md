# Final check, prompt 06 Step 1 (Dec 17)

Whole book, ch 1 to 54, after the three arc rewrites and the Step 0 POV pass.

## Tools
- `chapter.py check 1 54`: round trip OK for chapters 1 to 54. CRLF OK on arc1.md, arc2.md, arc3.md.
- `lint.py` on all 54 chapters: 437 dash hits, all `---` scene breaks; 27 negative-parallel hits, all plain negatives or natural dialogue (for example Ukai's "Tanaka's resting, not benched."), kept; 8 tic hits, all fine.
- `aipatterns.py`: 119 hits over 201,824 words. Low; no bulk sweep (CLAUDE.md).
- `aipatterns.py repeats`: the top repeats are volleyball beats ("went back to the", 35 times over 26 chapters). Noted, not swept.

## Audit findings (H-001 to H-108)
Every finding is fixed in the book (ARC_1_RECHECK.md, ARC_2_RECHECK.md, ARC_3_RECHECK.md), with three exceptions that are settled:
- H-014: fixed in ch 54 ("Tab.").
- H-024: closed by Ganesh (13-player roster legal everywhere, a9e4541).
- H-102 (plan part) and H-104: Arc 4 plan files, fixed in Step 2.

## New cross-arc findings (fresh-eyes readers over all three arcs) and their fixes
| # | Where | Problem | Fix |
|---|---|---|---|
| F1 | ch 37 (form, Takeda-sensei's talk) | The first Tokyo trip said "Fukurodani Academy"; the book's trip is at Nekoma High (H-065) | "practice matches at Nekoma High", "the weekend at Nekoma" |
| F2 | ch 46 | Shinzen's gym "like Fukurodani's"; the team never played at Fukurodani | "like Nekoma's" |
| F3 | ch 24 | "Sendai got its sunrise": the family lives outside Sendai | "Miyagi got its sunrise" (prose and continuity note) |
| F4 | ch 52 | "the way he'd done in May, in June, in Tokyo": he never went in for Asahi in May | "in June and in Tokyo" |
| F5 | ch 53 | Satoshi's memory set "in a gym in Sendai, the spring before the knee went": Ganesh cut "Sendai" from the ch 52/53 Satoshi lines, and the knee went two months after Sendai | "in a university gym the year before the knee went, with his hand up for a ball nobody else wanted" |
| N1 | ch 6 | The konbini "near the top" of the hill; later chapters put it halfway up | "halfway up their hill" (continuity note too) |
| N2 | ch 45 | Mio and Dad "turned the corner by the shrine": the shrine is up the hill, not at the bus | "turned the corner at the end of the street" |
| K1 | ch 19 | Nagi later names Nekoma players (Yaku, Inuoka, Kai, Fukunaga) with no way to know them | Takeda-sensei passes Nekoma's team sheet along the bench; Nagi reads it twice |
| K2 | ch 48 | Second set on the wing against Nekoma had no sub reason on the page | "in Tanaka's spot again, so that Tanaka's legs could rest for one game" (ch 47's reason: every set for four days, off the hill shaking); also the typo "pass,," |

## Threads left open on purpose (Arc 4 pays them)
- Tanaka's "owe me a serve" (ch 24).
- "Hit one of those off a captain" (ch 20).

## KNOCK_ON.md
- Closed: 1, 2, 5, 8, 10 to 18, 20 to 22.
- 3: paid in ch 48 (ARC_3_RECHECK). 4: no later wall count contradicts 171. 6: no line change was needed (Mom's promise reads in ch 34). 19: ch 40's "nearly a month ago" matches June 9 to July 6.
- 7: Arc 4 plan line, Step 2. 9: Webnovel 019 retitle, Step 3.

## Left for Step 2
- Bible line about trip 1 still says "Fukurodani Academy"; change to Nekoma High (H-065).
