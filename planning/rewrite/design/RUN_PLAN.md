# RUN_PLAN: how prompt 05 runs the rewrite

Prompt 04, step 4, updated after Ganesh's approval (Dec 17). Chapter numbers are the **new** numbers from CHAPTER_MAP_V2.md: 54 chapters, with NEW ch 16 "Both feet" and NEW ch 38 "Light work".

## The order: book order, with each match planned whole first

Every plant in the map comes before its payoff in book order, so each arc is written front to back. Nothing needs to be written out of order. The one rule on top: **a match that runs across several chapters gets one match card, with both teams' rotations and the whole score path run through `rotation.py`, before the first of its chapters is drafted.** Prompt 03 found that most match holes came from chapters written one at a time against a match nobody had run end to end (AUDIT root R1, 26 findings).

### Arc 1 (ch 1 to 20)
1. Ch 1 to 6, in order. Ch 6 carries the Satoshi search scene and plants *Wall: 118/200.*
2. Ch 7: KEEP, knock-on check only.
3. Match card: Seijoh practice match (ch 8 to 10). Then ch 8, 9, 10. Fixes H-006, H-007, H-010 together.
4. Ch 11, 12, 13. Ch 11 plays Mom's meal as a scene; ch 12 plants Yachi; ch 13 plants the clipboard and "Ask me again Wednesday".
5. Match card: Neighborhood Association (ch 14 to 15). Then ch 14, 15. H-018 spans the cut between them, so the two are drafted back to back and checked as one.
6. Ch 16 (NEW, "Both feet"): pays the Wednesday, Yamaguchi's own visit to Shimada, the covered plate and Dad's humming. Drafted right after ch 15, because its counter scene answers ch 15's door.
7. Ch 17, 18 (Satoshi's two short scenes; *Wall: 171/200*).
8. Match card: Nekoma, the match and the rematches (ch 19 to 20). Then ch 19, 20.
9. At the end of the arc (05, step 2.8): renumber old 16 to 19 to 17 to 20 in arc1.md, the Continuity blocks, the bible and the tools, in one commit. The same commit moves every later chapter heading in arc2.md and arc3.md up by one, so the book never has two chapters with one number; the Arc 2 and Arc 3 runs then work in new numbers from the start.

### Arc 2 (ch 21 to 37)
1. Ch 21, 22, 23. Ch 21 starts "Fifty a day"; ch 22 is the Yamaguchi POV; ch 23 grows the most in the book and seeds Mom's exam.
2. Match cards: Tokonami (ch 24) and Date Tech (ch 24 to 26), both teams' rotations (H-032, H-033, H-034). Then ch 24, 25, 26.
3. Match card: Seijoh, all three sets (ch 27 to 32). This is the book's longest match and carries four Major findings (H-047, H-054, and the knock-ons of H-027 and H-048). Then ch 27, 28, 29, 30, 31, 32. Ch 31 (Mio) retells ch 30, so it is drafted right after it.
4. Ch 33, 34, 35. Ch 34 and 35 carry H-055 together.
5. Ch 36, 37. Ch 37 sets the exam deadline that Arc 3's ch 38 opens on.
6. End of arc: renumber Arc 2 (old 20 to 36 to 21 to 37).

### Arc 3 (ch 38 to 54)
1. Ch 38 (NEW, "Light work"), then ch 39, 40. Ch 38 takes old ch 37's first scene and the two lost weeks (H-059); ch 39 starts at the practice test; ch 40 has Mom's exam morning.
2. Match card: trip 1 at Nekoma High, all games (ch 41 to 43), including the Shinzen win (H-068). Then ch 41, 42, 43. Ch 42 (Kenma) and ch 43 share the tape; drafted back to back.
3. Ch 44, 45, 46, 47, 48, 49.
4. Match cards: camp days 7 and 8 (ch 50 to 53), every game. Then ch 50, 51, 52, 53.
5. Ch 54 last. It pays the tab (ch 12 to 13), the bet (ch 1), the ladder (ch 6 onward), Dad's song (ch 16, 43) and the Satoshi line (H-102).
6. End of arc: renumber Arc 3 (old 37 to 52 to 39 to 54), and list every Arc 4 plan and rule file reference for prompt 06 in KNOCK_ON.md.

## What can run in parallel

**Recommendation: nothing is drafted in parallel.** Prompt 05 says one chapter, fully checked, then the next; CLAUDE.md says only one thread edits a chapter at a time; and each arc is one file, so two drafts at once collide on `arcN.md`. Parallel work buys little here, because most chapters are LIGHT.

What can safely run beside the drafting:
- **The independent checker** (prompt 05, 2.5) on the chapter just drafted, while the next card is read.
- **Chapter cards** for a whole arc at once (prompt 05, step 1), since they only read.
- **Match cards** for different matches.

If Ganesh ever wants speed over this, the groups that share no match, no file edit and no plant are: in Arc 1, ch 3 to 5 against ch 11 to 13; in Arc 2, ch 21 to 23 against ch 33 to 35; in Arc 3, ch 44 to 46 against ch 48 to 49. Each would be drafted to a separate file and put into the arc file one at a time.

## The checks each chapter gets

Prompt 05's 2.4 to 2.9 stand as written for every chapter. The design adds these, each a line in the chapter card and a question for the checker:

1. **Bigger.** The chapter's "Bigger" cell in CHAPTER_MAP_V2.md is the target. The checker quotes the line that makes that person bigger. If Nagi ends up bigger instead, say so in the chapter note.
2. **Noticers.** A running list, `planning/rewrite/cards/NOTICERS.md`: every time someone clocks Nagi's growth, the chapter and the line. The checker reads the last three chapters' entries before passing a new one (GENIUS_GAP.md's ration; H-084). Tsukishima never goes on this list.
3. **The ladder.** Any number on the page (wall counts, Ukai's tally, heights) matches GENIUS_GAP.md's ladder and the chapter before. Numbers are read over a shoulder, never shown as a card.
4. **Ukai's reasons.** Every decision about Nagi in the chapter has the reason UKAI.md gives it, in one line, said to the person it concerns or to Takeda-sensei.
5. **Satoshi.** Every memory is set off by something in the present, and no person from his life is named (SATOSHI.md). A memory gets a real short scene where it earns one (Ganesh, Dec 17: the four-sentence cap is gone), and the present gets the last word. "Eight years" is said at most once per chapter.
6. **The owner's last line.** Every canon moment the chapter touches ends on its owner (SPINE table in CHAPTER_MAP_V2.md).
7. **The H-IDs.** Each H-ID the map gives the chapter is fixed as the map's one line says, or the chapter note says why a better beat replaced it.
8. **Notes-only fixes** (H-034, H-035, H-040, H-095) go into the Continuity block at step 2.7.

## Process changes for prompt 05 (flagged)

1. **Match cards (new).** Prompt 05's step 1 writes one card per chapter. Add one card per match that spans chapters, `planning/rewrite/cards/match_<opponent>.md`, written before the match's first chapter: both teams' lineups, every rotation, the full score path run through `rotation.py`, and which chapter each rally falls in. Chapter cards point to it. This is the fix for root R1.
2. **The noticers list (new).** `planning/rewrite/cards/NOTICERS.md`, as above. It's a small file, and it's the only reliable way to keep praise rationed across chapters written days apart.
3. **Satoshi's beats are approved** (Ganesh, Dec 17), with real short scenes in ch 6, 17, 18, 36 and 37 and a line in ch 48 (new numbers).
4. **Two new chapters and the renumbering** (Ganesh, Dec 17). Each arc's run ends with one renumbering commit (05, step 2.8). Prompt 06 renumbers CLAUDE.md, the CORE file, the rule files and every Arc 4 plan file (Arc 4 starts at 55). The Arc 3 run lists those references in KNOCK_ON.md.
5. **Webnovel: more files, renumbered** (Ganesh, Dec 17). No stretched files: prompt 06 splits every changed chapter by the Dec 11 rules and gives each new book chapter its own new files, about 112 in all. Prompt 05 is unaffected: rewrite/v2-webnovel stays untouched until prompt 06.
