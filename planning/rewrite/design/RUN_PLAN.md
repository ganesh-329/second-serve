# RUN_PLAN: how prompt 05 runs the rewrite

Prompt 04, step 4. Chapter numbers are the same before and after (CHAPTER_MAP_V2.md), unless Ganesh picks the NEW ch 37 (see the last section).

## The order: book order, with each match planned whole first

Every plant in the map comes before its payoff in book order, so each arc is written front to back. Nothing needs to be written out of order. The one rule on top: **a match that runs across several chapters gets one match card, with both teams' rotations and the whole score path run through `rotation.py`, before the first of its chapters is drafted.** Prompt 03 found that most match holes came from chapters written one at a time against a match nobody had run end to end (AUDIT root R1, 26 findings).

### Arc 1 (ch 1 to 19)
1. Ch 1 to 6, in order. Ch 6 needs Ganesh's answer on SATOSHI.md (the search beat) and plants *Wall: 118/200.*
2. Ch 7: KEEP, knock-on check only.
3. Match card: Seijoh practice match (ch 8 to 10). Then ch 8, 9, 10. Fixes H-006, H-007, H-010 together.
4. Ch 11, 12, 13. Ch 12 plants Yachi; ch 13 plants the clipboard, the covered plate and Dad's song.
5. Match card: Neighborhood Association (ch 14 to 15). Then ch 14, 15. H-018 spans the cut between them, so the two are drafted back to back and checked as one.
6. Ch 16, 17 (Satoshi memories; *Wall: 171/200*).
7. Match card: Nekoma, the match and the rematches (ch 18 to 19). Then ch 18, 19.

### Arc 2 (ch 20 to 36)
1. Ch 20, 21, 22. Ch 20 starts "Fifty a day"; ch 22 grows the most in the book.
2. Match cards: Tokonami (ch 23) and Date Tech (ch 23 to 25), both teams' rotations (H-032, H-033, H-034). Then ch 23, 24, 25.
3. Match card: Seijoh, all three sets (ch 26 to 31). This is the book's longest match and carries four Major findings (H-047, H-054, and the knock-ons of H-027 and H-048). Then ch 26, 27, 28, 29, 30, 31. Ch 30 (Mio) retells ch 29, so it is drafted right after it.
4. Ch 32, 33, 34. Ch 33 and 34 carry H-055 together.
5. Ch 35, 36. Ch 36 sets the exam deadline that Arc 3's ch 37 opens on.

### Arc 3 (ch 37 to 52)
1. Ch 37, 38. Ch 37 carries the two lost weeks (H-059) and Hinata's birthday.
2. Match card: trip 1 at Nekoma High, all games (ch 39 to 41), including the Shinzen win (H-068). Then ch 39, 40, 41. Ch 40 (Kenma) and ch 41 share the tape; drafted back to back.
3. Ch 42, 43, 44, 45, 46, 47.
4. Match cards: camp days 7 and 8 (ch 48 to 51), every game. Then ch 48, 49, 50, 51.
5. Ch 52 last. It pays the tab (ch 12 to 13), the bet (ch 1), the ladder (ch 6 onward) and the Satoshi line (H-102).

## What can run in parallel

**Recommendation: nothing is drafted in parallel.** Prompt 05 says one chapter, fully checked, then the next; CLAUDE.md says only one thread edits a chapter at a time; and each arc is one file, so two drafts at once collide on `arcN.md`. Parallel work buys little here, because most chapters are LIGHT.

What can safely run beside the drafting:
- **The independent checker** (prompt 05, 2.5) on the chapter just drafted, while the next card is read.
- **Chapter cards** for a whole arc at once (prompt 05, step 1), since they only read.
- **Match cards** for different matches.

If Ganesh ever wants speed over this, the groups that share no match, no file edit and no plant are: in Arc 1, ch 3 to 5 against ch 11 to 13; in Arc 2, ch 20 to 22 against ch 32 to 34; in Arc 3, ch 42 to 44 against ch 46 to 47. Each would be drafted to a separate file and put into the arc file one at a time.

## The checks each chapter gets

Prompt 05's 2.4 to 2.9 stand as written for every chapter. The design adds these, each a line in the chapter card and a question for the checker:

1. **Bigger.** The chapter's "Bigger" cell in CHAPTER_MAP_V2.md is the target. The checker quotes the line that makes that person bigger. If Nagi ends up bigger instead, say so in the chapter note.
2. **Noticers.** A running list, `planning/rewrite/cards/NOTICERS.md`: every time someone clocks Nagi's growth, the chapter and the line. The checker reads the last three chapters' entries before passing a new one (GENIUS_GAP.md's ration; H-084). Tsukishima never goes on this list.
3. **The ladder.** Any number on the page (wall counts, Ukai's tally, heights) matches GENIUS_GAP.md's ladder and the chapter before. Numbers are read over a shoulder, never shown as a card.
4. **Ukai's reasons.** Every decision about Nagi in the chapter has the reason UKAI.md gives it, in one line, said to the person it concerns or to Takeda-sensei.
5. **Satoshi.** At most one memory per chapter, triggered by something in the present, and no named person from his life (SATOSHI.md). "Eight years" is said at most once per chapter.
6. **The owner's last line.** Every canon moment the chapter touches ends on its owner (SPINE table in CHAPTER_MAP_V2.md).
7. **The H-IDs.** Each H-ID the map gives the chapter is fixed as the map's one line says, or the chapter note says why a better beat replaced it.
8. **Notes-only fixes** (H-034, H-035, H-040, H-095) go into the Continuity block at step 2.7.

## Process changes for prompt 05 (flagged)

1. **Match cards (new).** Prompt 05's step 1 writes one card per chapter. Add one card per match that spans chapters, `planning/rewrite/cards/match_<opponent>.md`, written before the match's first chapter: both teams' lineups, every rotation, the full score path run through `rotation.py`, and which chapter each rally falls in. Chapter cards point to it. This is the fix for root R1.
2. **The noticers list (new).** `planning/rewrite/cards/NOTICERS.md`, as above. It's a small file, and it's the only reliable way to keep praise rationed across chapters written days apart.
3. **Satoshi's beats wait on Ganesh.** Ch 6, 16, 17, 35, 36 and 46 can't be carded until he answers on SATOSHI.md. If he changes the proposal, those cards follow his answer, and nothing else in the run needs to move.
4. **If Ganesh picks the NEW ch 37** instead of folding the two weeks into ch 37: Arc 3 runs as 37 (NEW) then old 37 to 52 as 38 to 53, and prompt 05's 2.8 renumbering commit at the end of Arc 3 also has to cover CLAUDE.md, the CORE file and every Arc 4 plan file (Arc 4 then starts at 54). Add that to the Arc 3 run's step 3.
5. **Webnovel: waits on Ganesh.** His Dec 12 rule is that new scenes fit into the existing Webnovel chapters, with no new ones. The map's growth would take 99 files to about 107. FOR_GANESH.md asks him to choose: keep 99 files (eight chapters' files run long, up to about 3,400 words) or allow new files. Prompt 05 is unaffected either way: rewrite/v2-webnovel stays untouched until prompt 06, which makes the cuts by his answer.
