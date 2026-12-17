# Editorial pass state

> **History (Dec 17).** The editorial pass finished on Dec 10 (CLAUDE.md, "Editorial pass on chapters 1 to 52 ... finished"; `planning/automation/RUN.md` and `.claude/loop.md` are marked FINISHED (Dec 10)). This ledger is a record, not live state: don't restart `.claude/loop.md` or the pass from it unless Ganesh starts a new pass. Its flags are settled by later rules: Flag 3 on Dec 4 (ch 15 stays in Sho's POV); Flags 1 and 2 by the golden rule and `planning/editorial/AI_PATTERNS.md` in CLAUDE.md; Flag 7 by the prose, which now says "Golden Week's in three weeks" (ch 6).

Last updated: Dec 4, 2026. This file is the loop's ledger. Keep it true; never let it replace looking at the actual chapters.

```
phase: 2                      # 1 = assessment (report-only), 2 = revision
structure_approved: yes       # user's message "approve", Dec 4 06:18 UTC; only the user's own message can set this to yes
chapter_approval: per-chapter # Ganesh, Dec 4 08:02 UTC: drafts may run ahead into project files; nothing goes into the arc file or gets committed until he approves.
paused: no                    # kill switch: yes = stop immediately and say so
assessment: v2 delivered; map approved Dec 4 (no splits, no ch 13/13 move)   # planning/editorial/PHASE1_ASSESSMENT.md
```

## Baseline (chapter.py stats, Nov 23, before the pass)

Words of prose, heading and scene breaks excluded. 5 to 10% off the total is the user's orientation (about 50,300 to 53,100), not a quota.

| Ch | Title | Words | Phase 1 verdict | Status | Checker attempts | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Ball to the face | 5,575 | moderate, no split | done | 3 | 5,329 (-4.4%); in arc1.md Dec 4 |
| 2 | The wig | 4,611 | moderate, no split | done | 1 | in arc1.md Dec 4 |
| 3 | Dawn reps | 4,802 | light, no split | done | 2 | about 4,650 (-3%); in arc1.md Dec 4 |
| 4 | The King | 4,814 | moderate, no split | done | 2 | about 4,745 (-1.5%); in arc1.md Dec 4 |
| 5 | Eyes closed | 3,345 | light, no split | done | 2 | about 3,255 (-3%); in arc1.md Dec 4 |
| 6 | Jackets | 3,600 | moderate, no split | done | 2 | 3,447 (-4.2%); in arc1.md Dec 4 |
| 7 | The sixth spot (Ennoshita) | 2,346 | POV piece written Dec 8 | done | 2 | was an unnumbered interlude; numbered ch 7 on Dec 11 |
| 8 | Blue castle | 4,847 | moderate, no split | done | 2 | 4,700 (-3.0%); in arc1.md Dec 4 |
| 9 | Bottle cap | 4,435 | moderate, no split | done | 1 | 4,333 (-2.3%); in arc1.md Dec 4 |
| 10 | Grand King | 4,620 | light, no split | done | 2 | about 4,552 (-1.5%); in arc1.md Dec 4 |
| 11 | Guardian deity | 4,079 | light, no split | done | 1 | 4,013 (-1.6%); in arc1.md Dec 4 |
| 12 | The ace who left | 3,949 | light, no split | done | 1 | about 3,815 (-3.4%); in arc1.md Dec 4 |
| 13 | 40 yen | 3,807 | light, no split | done | 1 | about 3,705 (-2.7%); in arc1.md Dec 4 |
| 14 | Neighborhood | 3,411 | light, no split | done | 1 | about 3,420 (+0.3% after Ganesh's line fixes); in arc1.md Dec 4 |
| 15 | Call for the ball | 3,180 | light (maker's assessment) | done | 1 | 2,994 (-5.8%); in arc1.md Dec 4 |
| 16 | Rice cooker | 2,103 | light (maker's assessment) | done | 2 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 17 | Prime number | 1,767 | light (maker's assessment) | done | 2 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 18 | Garbage Dump | 2,307 | light (maker's assessment) | done | 1 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 19 | Not a team yet | 2,279 | light (maker's assessment) | done | 2 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 20 | Bracket | 1,951 | light (maker's assessment) | done | 2 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 21 | Don't wave goodbye (Yamaguchi) | 3,046 | POV piece written Dec 8 | done | 2 | was an unnumbered interlude; numbered ch 21 on Dec 11 |
| 22 | Fly | 1,018 | light (maker's assessment) | done | 2 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 23 | First Official Serve | 4,978 | no Phase 1 entry (RUN.md: 5-line assessment) | done | 0 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 24 | Iron Wall | 3,497 | no Phase 1 entry (RUN.md: 5-line assessment) | done | 0 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 25 | Ace | 3,778 | no Phase 1 entry (RUN.md: 5-line assessment) | done | 0 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 26 | Scouting Seijoh | 3,500 | no Phase 1 entry (RUN.md: 5-line assessment) | done | 0 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 27 | Set 1 | 4,290 | no Phase 1 entry (RUN.md: 5-line assessment) | done | 0 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 28 | One finger | 3,376 | no Phase 1 entry (RUN.md: 5-line assessment) | done | 0 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 29 | Set 2 | 4,326 | no Phase 1 entry (RUN.md: 5-line assessment) | done | 0 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 30 | The rail (Mio) | 5,505 | no Phase 1 entry (RUN.md: 5-line assessment) | done | 0 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 31 | Set 3 | 4,950 | no Phase 1 entry (RUN.md: 5-line assessment) | done | 0 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 32 | Tall-kun | 3,552 | no Phase 1 entry (RUN.md: 5-line assessment) | done | 0 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 33 | Dinner | 3,175 | no Phase 1 entry (RUN.md: 5-line assessment) | done | 0 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 34 | The key (Tanaka) | 3,022 | no Phase 1 entry (RUN.md: 5-line assessment) | done | 0 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 35 | Stay | 2,575 | no Phase 1 entry (RUN.md: 5-line assessment) | done | 0 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 36 | Invitation | 3,855 | no Phase 1 entry (RUN.md: 5-line assessment) | done | 0 | merged Dec 10 with the day's edits (commits 7caee80, aa5ef79, a745ce5); report in project files second-serve/merge/ |
| 37 | Red pen | 3,146 | medium pass (Dec 10) | done | 1 | medium pass Dec 10, 3165 to 3087 words, checker-reviewed; changelog in project files second-serve/revised/ch35_changelog.md |
| 38 | Villager B | 3,355 | medium pass (Dec 10) | done | 1 | medium pass Dec 10, 3392 to 3319 words, checker-reviewed; changelog in project files second-serve/revised/ch36_changelog.md |
| 39 | Flying falls | 4,513 | medium pass (Dec 10) | done | 1 | medium pass Dec 10, 4492 to 4409 words, checker-reviewed; changelog in project files second-serve/revised/ch37_changelog.md |
| 40 | Read (Kenma) | 5,326 | medium pass (Dec 10) | done | 1 | medium pass Dec 10, 5289 to 5143 words, checker-reviewed; changelog in project files second-serve/revised/ch38_changelog.md |
| 41 | Tape | 4,773 | medium pass (Dec 10) | done | 1 | medium pass Dec 10, 4762 to 4688 words, checker-reviewed; changelog in project files second-serve/revised/ch39_changelog.md |
| 42 | Ikkei | 4,270 | medium pass (Dec 10) | done | 1 | medium pass Dec 10, 4226 to 4149 words, checker-reviewed; changelog in project files second-serve/revised/ch40_changelog.md |
| 43 | Saitama | 5,384 | medium pass (Dec 10) | done | 1 | medium pass Dec 10, 5379 to 5264 words, checker-reviewed; changelog in project files second-serve/revised/ch41_changelog.md |
| 44 | Moonrise | 3,451 | medium pass (Dec 10) | done | 1 | medium pass Dec 10, 3424 to 3359 words, checker-reviewed; changelog in project files second-serve/revised/ch42_changelog.md |
| 45 | Hand up (Ukai) | 4,120 | medium pass (Dec 10) | done | 1 | medium pass Dec 10, 4061 to 4000 words, checker-reviewed; changelog in project files second-serve/revised/ch43_changelog.md |
| 46 | All of it | 3,126 | medium pass (Dec 10) | done | 1 | medium pass Dec 10, 3110 to 3050 words, checker-reviewed; changelog in project files second-serve/revised/ch44_changelog.md |
| 47 | Owls and cats | 2,818 | medium pass (Dec 10) | done | 1 | medium pass Dec 10, 2791 to 2749 words, checker-reviewed; changelog in project files second-serve/revised/ch45_changelog.md |
| 48 | 4 into 1 | 3,000 | medium pass (Dec 10) | done | 1 | medium pass Dec 10, 2977 to 2956 words, checker-reviewed; changelog in project files second-serve/revised/ch46_changelog.md |
| 49 | The lie | 3,155 | medium pass (Dec 10) | done | 1 | medium pass Dec 10, 3088 to 3034 words, checker-reviewed; changelog in project files second-serve/revised/ch47_changelog.md |
| 50 | The last game | 2,846 | medium pass (Dec 10) | done | 1 | medium pass Dec 10, 2799 to 2796 words, checker-reviewed; changelog in project files second-serve/revised/ch48_changelog.md |
| 51 | Last ball | 4,549 | medium pass (Dec 10) | done | 1 | medium pass Dec 10, 4514 to 4446 words, checker-reviewed; changelog in project files second-serve/revised/ch49_changelog.md |
| 52 | Barbecue | 3,785 | full pass (Dec 10) | done | 1 | Ganesh line-edited and confirmed Dec 10; in arc3.md |
| | **Total ch 1 to 14** | **55,895** | | | | |

Status values: `queued`, `drafting`, `checking`, `awaiting-user-ok`, `done`, `escalated`.

## Flags (for the user; the loop does not resolve these itself)
- Ch 23 Continuity block keeps the old stat letter "Serve stays D." as history; stat letters are retired (Nov 22). Not in the prose.

1. **Length rule conflict.** The golden rule in `CLAUDE.md` and `NEW_CHAT_PROMPT.md` says chapters are "slow and stretched" at about 4,000 to 5,500 words. The editorial prompt asks for a modest reduction. For the chapters 1 to 14 pass the editorial prompt governs (recorded in `CLAUDE.md`). Open: does the same apply to chapter 15 onward?
2. **Style rule conflict.** The user's standing hard rule bans negative parallelisms ("Not X. Y.", "It wasn't X. It was Y.") in any form. The editorial prompt says not to ban such constructions mechanically. The loop keeps the standing ban and treats the editorial prompt's "don't ban mechanically" as applying to the other repetition patterns (A to E). Open: confirm or change.
3. **Chapter 15 (settled Dec 4: stays in Sho's POV).** The next planned chapter was ch 15. The loop does not write it until the user says whether the editorial rules apply to it.
4. **Recent chapters grew under the old rule.** Chapters 8 to 14 were rebuilt Nov 22 to the old golden rule and added scenes (for example the tape reach test in ch 13, the pickup-rotation work and the extra rallies in ch 14). Phase 1 should judge those additions against the new rules, not assume they stay.
5. **Splits renumber everything.** Any approved split shifts ch 15 to 74 and every cross-reference. It needs its own OK on the list of affected files (see `LOOP.md`).
6. **Facts check is a prompt, not a gate.** `chapter.py facts` flags quoted lines and scores from a chapter's Continuity block that are missing from a revised file. It has about 10% noise (a dialogue tag splitting a quoted line, a bullet quoting another chapter or a replaced line), so every flagged line gets a judgement in the change log.
7. **Ch 6 Golden Week (Phase 1 D1, run Dec 4).** Prose says "Golden Week's in 2 weeks"; Continuity says 3 weeks, and the dates support 3. Left unchanged in the prose for Ganesh's call. Ch 6 Continuity "Next:" bullet ("Before ch 7: freeze the chapter map...") is stale (E6).

## Open continuity contradictions found so far

- Ch 3 Continuity: "Konbini by the shrine (ch 29 notebook)": old 29 = new 34, which has the notebook but no konbini (the konbini is in ch 26 and 33). Ch 4 Continuity: "ch 16" for the "Early" ritual: old 16 = new 19/20, neither has it (it's in ch 12, 21, 32, 35). Left as written (Dec 4 stale-number sweep).

- Ch 10 Continuity says Oikawa's toss is "barely spinning"; ch 25 (arc2.md, the toss goes up "spinning") and the notebook ("Jump spin serve") say it spins. Not on the ch 10 page. Only Ganesh can drop the words (found by the ch 10 checker, Dec 4). Resolved Dec 4 07:30: Ganesh dropped "barely spinning".

None logged by the pass yet. Known carried-over notes from the Nov 22 revisions live in `handofff.md` and the Continuity blocks.

## Log

- Nov 23: editorial prompt saved verbatim; goal, loop, constraints, state and the review skill created; `chapter.py` and `lint.py` added under `tools/`. Phase 1 not started (waiting for the user to start it).
- Nov 23 (later): user said go. Phase 1 assessment drafted from a full read of ch 1 to 6, measurements across all 13 chapters (`tools/patterns.py`) and re-reads of ch 8 to 14; checker review running. Stopped at the approval gate: no chapter edited, `structure_approved` still no.
- Dec 4: user re-sent the editorial prompt (matches the saved copy; not re-saved) and asked for the goal and loop skills (already in the repo; offered to the user's account). Fresh read of ch 8 to 14 and a quote check done; findings added to `PHASE1_ASSESSMENT.md` ("Second read of ch 7 to 13"), part C updated (ch 13 keeps the Yamaguchi scene; ch 10's set-3 run-in rewritten so it stops copying set 2). Phase 1 delivered. Stopped at the approval gate: no chapter edited, `structure_approved` still no.
- Dec 4: checker REJECTED v1 (wrong counts, proposals that conflicted with the ledger). v2 fixes the numbers (verified by hand against the files), withdraws the conflicting proposals, re-sizes treatments to about -5.5% and adds decisions E1 to E7. No second checker pass yet. Still at the approval gate: nothing edited, `structure_approved: no`. Also saved `planning/PROJECT_INSTRUCTIONS.md` (the text for the Claude project's instructions box).
- Dec 4 (merge): the two Dec 4 entries above came from 2 sessions working at once. Both are merged into `PHASE1_ASSESSMENT.md`: v2 is the main body, the second read is kept in full at the end, and the differences are put to the user as E8. Nothing in `arc1.md` changed.
- Dec 4 (approval): user wrote "approve" (06:18 UTC). Read as: the chapter map in part C is approved (no splits; the optional ch 13 to 14 move and the ch 1 split not taken). Defaults applied until the user says otherwise: E2 notebook entries untouched; E3 the stated Satoshi-aside default; E5 the negative-parallelism ban stays; E7 per-chapter approval. Still open and asked: E4 (Ennoshita's "Mm."), E6 (stale chapter numbers), E8 (v2 vs second read sizes), ch 10 Continuity wording. Phase 2 started with ch 1.
- Dec 4: ch 1 revised (about 5,330 words, -4.4%). Checker: REJECT x2 (restored 3 over-edited sentences, then 1 word), approvable on attempt 3. Saved to revised/ch01.md and changelog/ch01.md. `arc1.md` not touched; waiting for the user's OK (per-chapter mode).
- Dec 4: user OK on ch 1 ("ok", 06:24 UTC); replaced in arc1.md, round trip OK, handoff updated. Ch 2 drafting.
- Dec 4: ch 2 revised (about 4,425, -4%). Checker APPROVE on attempt 1 with 4 small fixes, applied. Waiting for the user's OK.
- Dec 4: user OK on ch 2 (06:27 UTC); in arc1.md, round trip OK, handoff updated. Ch 3 drafting.
- Dec 4: ch 3 revised (about 4,650, -3%). Checker REJECT on attempt 1 (2 orphaned pronouns, 1 cut sentence restored); fixed. Waiting for the user's OK.
- Dec 4: user OK on ch 3 (06:31 UTC); in arc1.md, round trip OK, handoff updated. Ch 4 drafting.
- Dec 4: ch 4 revised (about 4,745, -1.5%; middle protected by Continuity scores). Checker REJECT on attempt 1 (2 format breaks, 1 revert, 1 extra cut); fixed. Waiting for the user's OK.
- Dec 4: user OK on ch 4 (06:34 UTC); in arc1.md, round trip OK, handoff updated. Ch 5 drafting.
- Dec 4: ch 5 revised (about 3,255, -3%). Checker REJECT on attempt 1 (cut the young-defenders aside whole); fixed. Waiting for the user's OK.
- Dec 4: user OK on ch 5 (06:39 UTC); in arc1.md, round trip OK, handoff updated. User chose to hand ch 6 onward to the unattended run (planning/automation/RUN.md); the project thread stops here. Ch 6 is next for that run.
- Dec 4: Ganesh started the RUN.md run (ch 1 to 36 full, 37 to 52 light) from a project thread with his /goal message. `chapter_approval` set to `batch`. `chapter.py` now reads arc1/2/3 by chapter number; `check 1 52` round trip OK (ch 27 has a single CRLF before ch 28; the tool keeps each chapter's existing line endings). Rows 14 to 50 added with current word counts. Ch 6 next.
- Dec 4: ch 6 done (3,600 to 3,450, -4.2%). Checker REJECT on attempt 1 (cut "twice as hard and nothing twice as smart", which ch 24 calls back; not in Continuity, so facts missed it); fixed, APPROVE on attempt 2. In arc1.md, check 1 52 OK. Maker prompt now greps later chapters and the bible before any cut.
- Dec 4 (06:50): Ganesh stopped the /goal run and chose the project thread with per-chapter OK. `chapter_approval` back to per-chapter. E6 answered yes: ch 6 Continuity block's old chapter numbers updated via CHAPTER_MAP.md (ch 22/28 to 26/33, ch 32 to 37, knee ch 22 to 27); round trip OK. Ch 6 prose from the /goal run is in arc1.md; Ganesh to pick between it and the thread's draft.
- Dec 4 (06:51): Ganesh chose the /goal run's ch 6 plus the Golden Week fix (prose "2 weeks" to "3 weeks", matching Continuity); applied, round trip OK. Ch 6 final. E4 answered: thin Ennoshita's "Mm." in ch 8 to 14, keep the uses Continuity blocks quote. Ch 8 drafting.
- Dec 4 (06:52): Ganesh: pronoun "1" reads wrong ("the 1 who had to stop it" should be "the one who..."). Rule changed in NEW_CHAT_PROMPT.md. Swept ch 1 to 6 in arc1.md (66 lines, prose and matching Continuity quotes; counts, ratios and quotes of later chapters kept as digits); round trip OK. Ch 8 onward gets it in the revision.
- Dec 4: ch 8 revised (4,700, -3.0%), "Mm." thinned to the quoted one, numbers as words. Checker REJECT on attempt 1 (paragraph merge, orphaned pronoun, 2 working lines cut); fixed; APPROVE on attempt 2. "after 6" made "after six" (loose hour). Waiting for Ganesh's OK.
- Dec 4: Ganesh OK on ch 8 (07:06 UTC); in arc1.md, round trip OK, handoff updated. Ch 9 drafting.
- Dec 4: ch 9 revised (4,333, -2.3%). Checker ESCALATE_HUMAN on attempt 1 only for Suga's "Not even the ball. Your feet." (negative parallelism quoted in Continuity); recommended fix 2 applied. Asked Ganesh.
- Dec 4: Ganesh picked "Just your feet." (07:14 UTC) after being told a pick counts as his OK for ch 9; ch 9 in arc1.md, round trip OK. Ch 10 drafting (light, pending his E8 pick).
- Dec 4: ch 10 revised (light per Ganesh's E8 pick; set 3 run-in rewritten so it stops copying ch 9; Daichi's slide at Oikawa's contact; Continuity quotes match the prose; ch 14 to ch 16 ref). Checker REJECT on attempt 1 (run-in still echoed ch 9 and 2 wording fixes), APPROVE on attempt 2. "Barely spinning" flagged for Ganesh. Waiting for his OK.
- Dec 4: Ganesh OK on ch 10 (07:30 UTC) and dropped "barely spinning" from its Continuity; in arc1.md, round trip OK. Ch 11 drafting.
- Dec 4: ch 10 gate line changed at Ganesh's request ("...I watched." now "No," he said. "I watched him. Every practice, for a whole year."). Ch 11 revised (4,013, -1.6%), checker APPROVE on attempt 1. Checker flags 2 stale Continuity notes in ch 11 (ch 12 opens at 4:15 Thursday, not end of practice; ch 14's "Two weeks ago" note done). Waiting for Ganesh.
- Dec 4: Ganesh OK on ch 11 (07:41 UTC) with both stale Continuity notes fixed; in arc1.md, round trip OK. Ch 12 drafting (light, pending E8 pick).
- Dec 4: ch 1 to 5 Continuity blocks: old chapter numbers updated via CHAPTER_MAP.md (E6), each checked against the arc files; 2 unresolved refs logged above. Ch 8 block: pronoun one.
- Dec 4: ch 12 revised (light per Ganesh, every scene kept). Checker APPROVE on attempt 1; findings 1 to 3 and 6 applied. Asked Ganesh: ch 11/11 seam (thighs shake "by the eighth" vs "the third, the same as yesterday") and the Asahi flinch line.
- Dec 4: Ganesh OK on ch 12 with both line fixes (07:49 UTC); in arc1.md, round trip OK. Ch 13 drafting.
- Dec 4: ch 13 revised (light, every scene kept; D2 now "since set 2 at Seijoh"). Checker APPROVE on attempt 1; findings 1, 2, 3, 6 applied (2 working lines restored). Waiting for Ganesh's OK.
- Dec 4: Ganesh OK on ch 13 (08:01 UTC: "if there is anything i will tell later, NOW OK"); in arc1.md, round trip OK. Ch 14 checking.
- Dec 4 (08:01): Ganesh switched to batch: chapters go into the arc file on checker APPROVE, a short note per chapter, he comments later. Questions that change a story fact still go to him first.
- Dec 4 (08:02): Ganesh revised that: keep drafting and checking ahead, put each chapter's md in project files, and replace/commit/push only after his approval.
- Dec 4: ch 14 revised (light). Checker APPROVE on attempt 1; findings 1, 3, 5 applied. In project files, waiting for Ganesh's OK (not committed).
- Dec 4: ch 15 revised (light, Sho's POV kept: the text was never rebuilt as a Suga POV). Score 5-7 to 7-8 per ch 14's must-change bullet; set 2 scores written Karasuno first. Checker APPROVE on attempt 1; findings 1, 2, 10 applied. Ganesh to decide: keep Sho POV or order a Suga rewrite; notebook's "Up, not out.". In project files, not committed.
- Dec 4: ch 16 revised (light). Checker REJECT on attempt 1 (maker rewrote the bet line; reverted to the original), APPROVE on attempt 2. In project files, not committed.
- Dec 10: two unnumbered POV interludes inserted (Ennoshita after ch 6 in arc1.md, Yamaguchi after ch 20 in arc2.md), Ganesh approved. chapter.py `bounds` now stops at "## Interlude:", so ch 6 and ch 20 extract without the interlude; `check 1 34` round trip OK. Ch 10 melon-bread gloss dropped.

- Dec 11: Ganesh: no interludes. The Ennoshita and Yamaguchi pieces are ch 7 and ch 21; every later chapter moved up (Arc 1 ch 1 to 19, Arc 2 ch 20 to 36, Arc 3 ch 37 to 52, Arc 4 plan ch 53 to 74). chapter.py and aipatterns.py use the new ranges; `chapter.py check 1 52` passes. This ledger is renumbered; rows above this line written before Dec 11 use the old numbers in their notes.