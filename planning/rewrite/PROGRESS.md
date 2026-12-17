# Rewrite series: progress log

One line per finished step, with its commit. On a resume: `git pull`, read this file, carry on from the last finished step. Prompts live in `planning/rewrite/prompts/`.

## Prompt 01: Research (started Dec 17, 2026)
- Step 0: research folder, README and both logs created (8ec3378).
- Step 1: RULES_2012.md and sources/README.md (5687d59; card rules quoted and third set tagged unsure, 3de404e).
- Step 2: MATCH_MECHANICS.md (7ed6b2e).
- Step 3: rotation.py, MATCH_LOG_FORMAT.md, TOOL_TEST.md and two logs; ch 4 set 1 has one score error between 6-7 and 10-10 (6bfd5ae).
- Step 1, sources: the PDFs could not be saved at first (e6203af); after the network opened, three saved (a37503e), the 2009-12 text written out with pages (99d4107), README pointer (5aed191).
- Ganesh's ch 4 idea (change only the summary paragraph) tested: does not fit; the two-number fix does (bd92c17).
- Step 4: canon_spine/SPINE_2012.md and canon_spine/VOICES.md; technical time-outs settled in RULES_2012.md (2fa23bc).
- Step 5: satoshi_world/BACKGROUND.md (0803dca).
- Step 6: README index and the handofff.md Status line (this commit); then main merged into duet/webnovel.

## Prompt 02: Rename and Dec 17 notes (started Dec 17, 2026)
- Step 0: backups pushed: backup/before-nagi = eda6a1a (main), backup/before-nagi-webnovel = e1ae843 (duet/webnovel). Webnovel check before start: 0 files differ.
- Step A1: rename map written (planning/rewrite/RENAME_MAP.md), committed alone.
- Step A2: book and bible renamed (6a4346b): arc1 1,218, arc2 977, arc3 989 names, bible 317; Shoyo and every other sho- word unchanged; line endings kept; chapter.py check 1 52 round trip OK. Rules, plans, research, tools, skills renamed (this commit).
- Step A2 (Webnovel): main merged into duet/webnovel, 92 files renamed (dcc4a01), webnovel.py check: 0 files differ.
- Step A3: planning/publishing/RENAME_NOTE.md (author's note and the re-upload list) (this commit).
- Part B: notes B1 to B20 in the book, one commit per chapter (506ae24, 9d116f3, 3c3231f, 10f19f0, e2f8d90, c409a44, 7e11b07, 848e4a3, fb552e2, 276e20b, a6f7559) and the bible, handofff and Arc 4 plan (575f705). Checks: aipatterns per chapter (no new hits in changed lines), chapter.py check 1 52 round trip OK, no dashes, rotation.py on set 1 clean. editorial-review checker: REJECT on nine one-line fixes, all made, recheck approved.
- Part B (Webnovel): main merged into duet/webnovel, 16 files updated, map rewritten (WN 060/061 cut moved two paragraphs, WN 009 ending anchor), webnovel.py check: 0 files differ (0feba48).
- Part B: DEC17_NOTES_DONE.md, decisions, re-upload list and handofff Status line (cd197d9).
- Follow-ups (Ganesh's six answers, Dec 17): ch 4, 10, 15 and 41, bible and handofff (15090e5, 625d28b, 6ab0046, 38cd577, a763fbc); Webnovel 0392b17 (WN 058/059 cut moved, WN 059 "Off the page"); webnovel.py check: 0 files differ; CORE project file says Nagi; logs (this commit).

## Prompt 03: Plot-hole audit (started Dec 17, 2026; report only, no chapter changed)
- Step 1: audit/CHATGPT_CHECK.md, 108 claims checked (35 confirmed, 12 unexplained, 3 already fixed, 43 not a hole, 15 preference), with its score logs (this commit).
- Step 2.1: audit/CLOCK.md, calendar of the whole book and 11 findings (9 confirmed, 2 unexplained; 1 Major) (this commit).
- Step 2.3: audit/PLACES.md, maps from book quotes and 10 items (3 unexplained, 2 already fixed, 5 not a hole) (this commit).
- Step 2.2: audit/KNOWLEDGE.md, fact ledger and 9 findings (3 confirmed, 3 unexplained; no Major; overheard talks checked, none unearned) (this commit).
- Step 2.7: audit/THREADS.md, 40 threads tracked and 8 findings (2 confirmed, 3 dropped with no plan) (this commit).
- Step 2.5: audit/CANON.md, canon results and every canon event touched, 25 rows (8 confirmed, 2 unexplained; 3 Major: Tanaka's foot-says-cross, Kageyama's set 2 read, the Shinzen win; voices hold) (this commit).
- Step 2.6: audit/NAGI.md, eye, ace line, praise, asks, numbers and Satoshi checks, 9 findings (4 confirmed, 5 unexplained; 1 Major) (this commit).
- Step 2.8: audit/PEOPLE.md, page time and arcs for the cast, 6 items (4 unexplained gaps, no contradiction) (this commit).
- Step 2.4: audit/MATCHES.md, every match and set in ch 1 to 52 run through rotation.py (logs and helper scripts in audit/logs and audit/tools), 41 open findings (31 confirmed, 10 unexplained; 2 Major) (this commit).
- Step 3: audit/AUDIT.md, the master list: 108 open findings H-001 to H-108 after merging duplicates (69 confirmed: 7 Major, 41 Minor, 21 Cosmetic; 39 unexplained), five root causes give 84 of them, six items left for Ganesh, preference list (this commit). Prompt 03 done; the book is unchanged.

## Prompt 04: Rewrite design (started Dec 17, 2026; plans only, ends at a hard stop)
- Inputs read; Ganesh's six answers to prompt 03 logged in DECISIONS.md; bible camp dates now match the book (d9d254b) (a992d95).
- Step 1: design/KEEP.md: the pace models, the six POV chapters, the lines and scenes to protect chapter by chapter, the running threads, the canon spine with owners, and the facts Arc 4 relies on (bd52db6).
- Step 2: design/GENIUS_GAP.md: why Nagi doesn't notice (his yardstick is Satoshi), one measured ladder anchored on Ukai's clipboard, who notices per arc (rationed, H-084), Tsukishima's three dry beats, the awareness question for Ganesh, and the Hinata contrast with every shared-court scene checked (ce68ecf).
- Step 2: design/SIDE_STORIES.md: want, what the book gives now, and one to three beats each for Tsukishima, Yamaguchi, Ennoshita, Narita and Kinoshita, Tanaka, Asahi, Noya, Suga, Daichi, Kiyoko, Hinata and Kageyama, Yachi (one class duty morning), Shimada and Takinoue, Ikkei, Takeda-sensei and the camp guests (a938e5b).
- Step 2: design/FAMILY.md: a want each for Dad (the festival song) and Mom (her own July exam) marked for Ganesh, the pudding ledger, Mio's notebook, and home scenes per arc (new: ch 13 or 14 weeknight, ch 19 door frame pencil, ch 37 to 38 kitchen table exam week) (00aa8d9).
- Step 2: design/SATOSHI.md (proposal for Ganesh): proposed facts for the seven open points (born 1995, knee 2015, dead early 2024, children's home, sports recommendation, nothing named), his dreams by age, and the memory beats chapter by chapter (new in ch 6 search, 16, 17, 35, 36, 46; ch 39 trimmed; ch 52 drops Sendai) (daa106c).
- Step 2: design/WORLD.md: the 2012 school year (H-002 keeps Apr 2; H-022 Golden Week school days; H-059 two weeks of light work; H-062 to H-066, H-077), how the reader learns the Inter-High and Spring High, the places (H-106 shrine stays on Nagi's hill; H-065 trip 1 at Nekoma High; H-012 the key). SATOSHI.md years made exact: born January 1995, dead February 2024, twenty-nine (95af7fc).
- Step 2: design/UKAI.md: Ukai's own thread (first-year coach's doubt; his grandfather's clipboard from ch 13; ch 22 window beat; ch 42 "That's mine."; ch 52 "Tab."), every decision about Nagi from ch 11 to ch 52 with its reason or a one-line fix for each missing one, H-014, H-016, H-073, H-075, H-079, H-088, H-089. SIDE_STORIES.md's H-088 beat matched to it (52acf23, 8a10434).
- Step 3: design/CHAPTER_MAP_V2.md: 52 chapters stay 52 with the same numbers (a NEW ch 37 is the alternative, for Ganesh); KEEP 1, LIGHT 24, REVISE 27; every finding H-001 to H-108 placed with a one-line fix (H-024 closed, H-105 done); spine placed incl. Hinata's birthday (37) and the Asahi and Hinata collision (47); costs: about 207,700 words, about 107 Webnovel files, Arc 4 plan files and per-arc fact changes listed (baeac66).
- Step 4: design/RUN_PLAN.md: book order per arc, with one match card per multi-chapter match drafted before its first chapter; no parallel drafting (one arc file, one chapter at a time); eight added checks per chapter (bigger, noticers list, ladder, Ukai's reasons, Satoshi, owner's last line, H-IDs, notes-only fixes); flagged process changes for prompt 05: match cards, NOTICERS.md, Satoshi beats wait on Ganesh, renumbering if he picks a NEW ch 37 (76c1900).
- Step 5: design/FOR_GANESH.md (one page, seven questions with recommendations, incl. the Webnovel file count against Ganesh's Dec 12 rule, raised by the coordinator); RUN_PLAN.md and CHAPTER_MAP_V2.md note that question; handofff.md line added. HARD STOP: waiting for Ganesh's approval and answers before prompt 05 (bb0c3cc).
- Design updated to Ganesh's approval (Dec 17): 54 chapters, two NEW (ch 16 "Both feet", ch 38 "Light work"); book renumbered in the map (old 16 to 36 become 17 to 37, old 37 to 52 become 39 to 54, Arc 4 from 55); about 217,800 words; Webnovel about 112 files, renumbered from WN 031 in prompt 06. CHAPTER_MAP_V2.md rebuilt; SATOSHI, FAMILY, GENIUS_GAP, UKAI, SIDE_STORIES, WORLD, RUN_PLAN and FOR_GANESH updated (8d64b2c).

## Prompt 05: the rewrite, Arc 1 (Dec 17, 2026)
- Run start: rewrite/v2 made from the book branch tip 8d64b2c, and rewrite/v2-webnovel from the duet/webnovel tip 9aaa288 (untouched until prompt 06). Prompt 05 calls the book branch "main" (its step 2 merges origin/claude/ecstatic-sagan-930qnw); the GitHub branch named main is an October 30 upload behind it, so it was not used (5539476).
- Step 1 done: chapter cards for ch 1 to 20 (planning/rewrite/cards/), four match cards with eight rotation logs (all clean), NOTICERS.md, KNOCK_ON.md; ten corrections to the design logged in DECISIONS.md (camp May 2 to 6, ch 11 sekihan at breakfast, ch 20 "Give it till June.", H-026 wording, Yamamoto serving, Kenma never holds the ball) (16dea5c).
- Ch 1 "Ball to the face" (LIGHT): line fixes H-001, H-002, H-106, two inline definitions cut, four checker line fixes; independent review approved; 5,349 words; chapter.py check 1 19 OK (4efa685).
- Ch 2 "The wig" (LIGHT): H-002 line, two banned repeats, checker's line fixes, Nagi no longer imagines the quick; review approved; chapter.py check 1 19 OK (7a95990).
- Ch 3 "Dawn reps" (LIGHT): H-003 (Suga looked in at the one toss, went for a run, never got to his serves), H-106, antenna definition cut, two banned repeats, checker's five line fixes; review approved after fixes; 4,701 words; chapter.py check 1 19 OK (700d53b).
- Ch 4 "The King" (LIGHT): H-106 (side path), two inline definitions cut, Friday dinner dated, university memory aligned, checker's four line fixes; score path rechecked against the set 1 log; 4,718 words; chapter.py check 1 19 OK (14ad9c7).
- Ch 5 "Eyes closed" (LIGHT): H-004 (freeze, two steps, ball well beyond him), H-005 (free ball back over at 22-20), banned repeats, checker's line fixes, Continuity updated; score and touches rechecked against the set 1 log; 3,280 words; chapter.py check 1 19 OK (ae357f1).
- Ch 6 "Jackets" (REVISE): new PC search scene (H-103), wall beat and *Slow.* with *Wall: 118/200.*, plan items 1 and 3, Event 1 matched to ch 5, H-106, checker's fixes, Continuity rewritten, knock-on 7 logged; 4,099 words; chapter.py check 1 19 OK (4388a7e).
- Ch 7 "The sixth spot" (KEEP): knock-on check against the ch 1 to 6 changes; nothing affected, no text change (fff252e).
- Ch 8 "Blue castle" (LIGHT): H-006 (4-9 into the other middle, 5-10 off the end blocker, Kindaichi at the bench), H-007, two banned repeats, checker's knock-on fixes (Ennoshita's "their setter's fingers", "the whole long rally"); Seijoh set 1 placeholder order fixed so the 7-17 opposite is front row; "End blocker" added to the glossary; 4,734 words; chapter.py check 1 19 OK (6d4672b).
- Ch 9 "Bottle cap" (LIGHT): H-008, Tsukishima's new dry line ("You hit it off his hands because you can't hit over them." "Not yet."), banned repeats out, checker's five small fixes; rotation log clean; 4,324 words; chapter.py check 1 19 OK (d4dfbb1).
- Ch 10 "Grand King" (LIGHT): H-010 (number 4 back row from 21-18, every late ball from behind the line, notebook entry), H-009 (Takeda-sensei opens the notebook mid-speech), "thought about lying" cut, checker's fixes; rotation log clean; chapter.py check 1 19 OK (e6b79cd).
- Ch 11 "Guardian deity" (REVISE): breakfast as a real scene with Mom's sekihan, Dad's second bowl and Mio's bet (H-011), the key with Tanaka (H-012), the Satoshi memory grown into a short scene, banned repeats out, checker's fixes; scene plan in the card; {int("4361"):,} words; chapter.py check 1 19 OK (3291812).
- Ch 12 "The ace who left" (REVISE): new Friday class duty with Yachi (the crow, four sorries), Daichi's Inter-High line, a Satoshi analyst memory in Suga's story, banned repeats cut, checker's fixes; Inter-High added to GLOSSARY.md; 4,339 words; chapter.py check 1 19 OK (387e852).
- Ch 13 "40 yen" (REVISE): Sunday lunch with Dad, Ukai's grandfather's clipboard and the pass tally, H-015 (Hinata's ACE shout has its cause), "since Friday", the Satoshi left-foot line tied to ch 11, banned repeats cut, checker's fixes; 4,055 words; chapter.py check 1 19 OK (cac5f9a).
- Ch 14 "Neighborhood" and ch 15 "Call for the ball" (REVISE): Ukai's reasons for the line-up said aloud, H-017 (the libero swaps on the page), H-018 (Suga's feet turn, no held ball; the chapter break sits in the ball's fall), H-019, H-020 (2-1 and 2-2 on the page), Shimada's third ace at Nagi, H-021 (Yamaguchi doesn't get up), the Sendai flash matches ch 11, banned repeats cut, checker's fixes, knock-ons added to KNOCK_ON #1; 3,530 and 3,096 words; both logs No errors; chapter.py check 1 19 OK (b455609).
- NEW ch 16 "Both feet" (Apr 18 to 27): written and checked; staged in planning/rewrite/new_chapters/ch16_both_feet.md until the Arc 1 renumbering commit puts it into arc1.md (chapter.py works on the old numbers until then). H-016 (the Wednesday check), H-021 second half (Yamaguchi's own step and terms), the plate, Dad's song, the wall count, the magnet; 3,174 words (this commit).
