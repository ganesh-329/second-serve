# Rules audit (Part B)

Reader 7 read the bible, the rule files, the plans and every Continuity block against the chapters, the wiki and the newest decisions. Made against claude/ecstatic-sagan-930qnw at b28d5c6.

These change Ganesh's rules, so he approves them before anything else (see README.md). Findings are grouped by file, and Continuity blocks come last in chapter order. Each Old is copied exactly from the file it names. Where two readers found the same text, the findings were combined into one fix (a "Note (merge)" line says so).

165 findings: 14 High, 66 Medium, 85 Low.


## CLAUDE.md

- R001 | Stale decision | Medium
  File: CLAUDE.md, ## The eye is grounded (user, Dec 4, hard rule), Keep the costs physical
  Conflicts with: story bible.md, The eye: how it grows: "**Ganesh, Dec 12:** the eye is a partial awakening that gives Sho an edge, a cut above the rest, never a superpower. When he asks for it, it comes, and it always depends on his stamina. The cost lessens through Arc 3."; design.md (Dec 12): "**He never sets.**", no near-truths, the sub rules; NEW_CHAT_PROMPT.md, Rule changes (Dec 4): every new rule goes into CLAUDE.md too.
  Dates: Dec 4; Dec 12.
  Current: Dec 12. CLAUDE.md is loaded into every session; it has none of today's rules.
  Old: Keep the costs physical: tired or burning eyes, lost depth, headaches, and the read arriving later and less sure when he is worn out.
  New:
  ```
  Keep the costs physical: tired or burning eyes, lost depth, headaches, and the read arriving later and less sure when he is worn out. It is a partial awakening that gives him an edge, never a superpower (Ganesh, Dec 12): when he asks for it, it comes, and every ask draws on his stamina. The cost lessens through Arc 3.

  ## Sho on the team (Ganesh, Dec 12)

  Asahi is the ace in Sho's first year, and Tanaka moves up one step at a time. Sho comes in for Asahi or Tanaka, sometimes for Tsukishima or Hinata, never for Daichi or Kageyama, with Ukai's reason on the page. Sho never sets. No near-truths, ever: nobody suspects the other life, and the truth stays with Sho until he dies.
  ```
  Pattern: P19
  Status: applied (Dec 12)
- R002 | Stale decision | Medium
  File: CLAUDE.md, ## Editorial pass on chapters 1 to 14 (user, Nov 23)
  Conflicts with: handofff.md, Status: "Next (editorial pass): **done.**"
  Dates: Nov 23 and Dec 4; done Dec 10.
  Current: handofff.md. The section still describes a gate ("Phase 2 starts only on the user's own message approving the map") and a running loop with per-chapter approval, and says ch 15 "(the Suga POV) was on hold".
  Old: ## Editorial pass on chapters 1 to 14 (user, Nov 23)
  New: ## Editorial pass on chapters 1 to 52 (user, Nov 23 to Dec 10; finished, kept for reference if Ganesh starts another pass. Ch 15 stayed in Sho's POV.)
  Status: applied (Dec 12)

## NEW_CHAT_PROMPT.md

- R003 | Stale decision | High
  File: NEW_CHAT_PROMPT.md, ## EDITORIAL PASS ON CH 1 TO 13 (Nov 23): read this before anything else
  Conflicts with: handofff.md, Status: "Next (editorial pass): **done.** Ch 1 to 52 are in the book. Dec 10: the **medium pass on Arc 3 (ch 37 to 51)** is finished and pushed"; handofff.md, Status: ch 15 "stays in Sho's POV, Ganesh took the recommended option" (Dec 4); planning/editorial/STATE.md: every row done.
  Dates: Nov 23; Dec 4; Dec 10.
  Current: handofff.md. This is the first section a new chat reads, and it tells it to run Phase 1, then STOP, and that ch 15 is on hold as a Suga POV. All three are over.
  Old:
  ```
  ## EDITORIAL PASS ON CH 1 TO 13 (Nov 23): read this before anything else

  The user wrote an editorial prompt for chapters 1 to 14 and wants it remembered. It is saved verbatim at `planning/editorial/EDITORIAL_REVISION_PROMPT.md`. Read it in full, then `planning/editorial/STATE.md` and `planning/editorial/loop-constraints.md`. The goal is `planning/editorial/GOAL.md`, the loop is `planning/editorial/LOOP.md`, and the skills are `editorial-goal`, `editorial-loop` and `editorial-review`.

  - Phase 1 first: an honest assessment, chapter by chapter, and a proposed chapter map. Report only. Then STOP. Phase 2 (revising) starts only when the user's own message approves the map.
  - The prompt overrides the length target below for ch 1 to 14: the user wants somewhat more compact, natural, human-feeling prose (a modest 5 to 10% trim, not a quota). When a sentence works, leave it alone. Continuity is non-negotiable.
  - Chapter 15 (Suga POV) is on hold until the user decides whether these rules apply to it. The rest of this file describes the earlier revision workflow and still applies where the editorial prompt is silent.
  ```
  New:
  ```
  ## Editorial pass (Nov 23 to Dec 10): finished

  The editorial pass is done: ch 1 to 36 full, ch 37 to 52 light, then a medium pass on ch 37 to 51 (Dec 10). Ch 15 stays in Sho's POV (Ganesh, Dec 4). The user's editorial prompt stays saved verbatim at `planning/editorial/EDITORIAL_REVISION_PROMPT.md`; read it in full if Ganesh starts another pass. `handofff.md` says what is next.
  ```
  Status: applied (Dec 12)
- R004 | Stale decision | High
  File: NEW_CHAT_PROMPT.md, ## Story rules, - Sho is an ACE (outside hitter) being built.
  Conflicts with: NEW_CHAT_PROMPT.md, Rule changes (Ganesh, Dec 4): "Every new or changed rule goes into all the rule, planning and skill files in the same commit"; design.md (Dec 12): "**He never sets.**"; "**Near-truths (decided, Question 12):** none, ever."; bible hard rule 4: "never Daichi or Kageyama; Dec 12"; bible, The eye: how it grows: "When he asks for it, it comes, and it always depends on his stamina."
  Dates: Story rules Oct 30 to Dec 10; Dec 12 rules.
  Current: Dec 12. None of the four Dec 12 rules is in this file's Story rules.
  Old: - Sho is an ACE (outside hitter) being built. Receive, defense and the eye are the all-rounder layer of an ace. At least 1 line of the ace in every chapter.
  New:
  ```
  - Sho is an ACE (outside hitter) being built. Receive, defense and the eye are the all-rounder layer of an ace. At least 1 line of the ace in every chapter.
  - Asahi is the ace in Sho's first year; Tanaka moves up one step at a time. Sho comes in for Asahi or Tanaka, sometimes for Tsukishima or Hinata, never for Daichi or Kageyama, and the page gives Ukai's reason each time (Ganesh, Dec 12).
  - Sho never sets (Ganesh, Dec 12).
  - No near-truths, ever (Ganesh, Dec 12). Nobody suspects the other life, and the truth stays with Sho until he dies.
  - The eye is a partial awakening that gives him an edge, never a superpower (Ganesh, Dec 12). When he asks for it, it comes, and every ask draws on his stamina; the cost lessens through Arc 3.
  ```
  Pattern: P19
  Status: applied (Dec 12)
- R005 | Stale decision | Medium
  File: NEW_CHAT_PROMPT.md, ## What a revision may and may not change, "Observation Haki" is a thought only for Sho
  Conflicts with: design.md, Question 3: "**Answered Dec 12: the name is a reference only (One Piece exists in their world; the characters say it isn't really that; Sho goes along because he can't tell the truth). Ch 5 and ch 52 only; ch 19, 24 and 35 change. See E6.**"; bible hard rule 3: "He has no name for it. "Observation Haki" is only a kid's One Piece joke (ch 5, ch 52), and it isn't really that (Dec 12)."
  Dates: Nov 13 and Dec 10; Dec 12.
  Current: Dec 12. "A thought only for Sho" licenses the name in his head anywhere; Dec 12 limits it to ch 5 and ch 52.
  Old: "Observation Haki" is a thought only for Sho, never said aloud by him (Dec 10: Mio says it once in ch 52, her own comparison "From One Piece", and it becomes her notebook name for the eye; it replaced "fast-forward").
  New: "Observation Haki" is only a One Piece joke and the eye isn't really that (Dec 12): it comes up in ch 5 and ch 52 (Mio: "From One Piece") and nowhere else. Everywhere else it is "the eye" or "it".
  Status: applied (Dec 12)
- R006 | Stale decision | Low
  File: NEW_CHAT_PROMPT.md, ## The heart of it (my words), (the 1st is ch 15, Suga)
  Conflicts with: as in R035 (ch 15 stays Sho's, Dec 4; first POV is ch 7, Ennoshita, Dec 11).
  Dates: Nov 13; Dec 4; Dec 11.
  Current: Dec 4 and Dec 11. The section is headed "my words", so this changes only the bracketed pointer, which reads as an editor's note; check with Ganesh if he wrote it himself.
  Old: (the 1st is ch 15, Suga)
  New: (the 1st is ch 7, Ennoshita)
  Status: applied (Dec 12)
- R007 | Stale decision | Low
  File: NEW_CHAT_PROMPT.md, ## Read before you touch anything, "Revision of ch 1 to 34" (my decisions)
  Conflicts with: story bible.md heading "## Revision of ch 1 to 36 (old 1 to 29) (user decisions, Nov 13)".
  Dates: Nov 13 renumbering.
  Current: the bible heading. A search for the quoted name finds nothing.
  Old: "Revision of ch 1 to 34" (my decisions)
  New: "Revision of ch 1 to 36 (old 1 to 29)" (my decisions)
  Status: applied (Dec 12)

## handofff.md

- R008 | Decision review | Medium
  File: handofff.md, User's rules (hard), - **Not artificial.**, Ch 20, 22 and 23 stay as they are; the fix applies from ch 24 on.
  Conflicts with: story bible.md, How these people talk, rule 6: "No running counters every chapter (wipe counts, debt ledgers, "retroactive")." Chapters: ch 23:440 "If you miss," said Tanaka, handing him the ball, "you owe me the serve. Retroactive."; ch 23:442 "How do I owe a serve retroactively?"; ch 23:498 Tanaka yelling "THAT'S MY SERVE, THAT'S MY RETROACTIVE SERVE,"; ch 23:518 "MY SPOT," said Tanaka, slapping Sho's hand on the way past. "Retroactively."
  Dates: Oct 30 (exception); the editorial pass (Dec 4 to Dec 10) later revised ch 20 to 23.
  Current: Decision review. The exception was a scheduling note from before the editorial pass, and the pass is over; what it protects now is the very gag rule 6 names, four times in ch 23. Verdict: drop the exception.
  Old: Ch 20, 22 and 23 stay as they are; the fix applies from ch 24 on.
  New: The fix applies to every chapter, ch 20, 22 and 23 included.
  Status: applied (Dec 12)
- R009 | Stale decision | Medium
  File: handofff.md, Open threads to carry forward, "MY SPOT. Retroactively."
  Conflicts with: story bible.md, How these people talk, rule 6 (as above). The open-threads list tells the next writer to carry the gag forward.
  Dates: Oct 30; rule Oct 30.
  Current: rule 6.
  Old: On the ch 23 pinch serve: "If you miss, you owe me the serve. Retroactive." "MY SPOT. Retroactively."
  New: On the ch 23 pinch serve Tanaka claimed the serve as his; that joke is spent and doesn't come back.
  Pattern: P20
  Status: applied (Dec 12)
- R010 | Stale decision | Medium
  File: handofff.md, Open threads to carry forward, Toss height stolen from Yamaguchi. Serve still D.
  Conflicts with: story bible.md, Status cards (RETIRED Nov 22); NEW_CHAT_PROMPT.md: "no status cards, letter grades or named power stages anywhere in or after chapters".
  Dates: Oct 30; Nov 22.
  Current: Nov 22.
  Old: Toss height stolen from Yamaguchi. Serve still D.
  New: Toss height stolen from Yamaguchi. His serve still needs work.
  Status: applied (Dec 12)
- R011 | Stale decision | Medium
  File: handofff.md, Open threads to carry forward, He calls it Observation Haki.
  Conflicts with: story bible.md, hard rule 3: "He has no name for it. "Observation Haki" is only a kid's One Piece joke (ch 5, ch 52), and it isn't really that (Dec 12)."
  Dates: Oct 30; Dec 12.
  Current: Dec 12.
  Old: It did not fire in ch 23. He calls it Observation Haki.
  New: It did not fire in ch 23. He has no name for it ("Observation Haki" is only the ch 5 joke and Mio's word in ch 52).
  Status: applied (Dec 12)
- R012 | Plan vs chapters | Medium
  File: handofff.md, Status, Ch 45 "Hand up", "MINE!" set to Asahi;
  Conflicts with: design.md, "**He never sets.**"; ch 45:146 "He took the ball at the antenna, a bad ball, too tight to the net and drifting, with three Ubugawa blockers lining up in front of him." ch 45:148 "He took a full swing at it, the whole bow, into the middle of the triple block."
  Dates: Oct 30 status; Dec 12.
  Current: the chapter.
  Old: "MINE!" set to Asahi;
  New: takes a bad second ball at the antenna and swings at it himself (he never sets, Dec 12);
  Status: applied (Dec 12)
- R013 | Plan vs chapters | Medium
  File: handofff.md, Status, Ch 51 "Last ball", **last ball: Sho's back-row hit dug by Konoha
  Conflicts with: story bible.md, Arc 3 outline, ch 51 row: "At match point Sho is the decoy and Kageyama sets Tanaka (Dec 12)."; ch 51:190 "Tanaka hit it cross with everything he had, past the blocker's fingers, deep." ch 51:192 "Konoha was there."
  Dates: Nov; Dec 12.
  Current: the chapter and the bible.
  Old: **last ball: Sho's back-row hit dug by Konoha, the map (no eye) puts Sho in Bokuto's line, the ball beats his platform into the bench**
  New: **last ball: Sho is the decoy, Kageyama sets Tanaka, Konoha digs Tanaka's cross, the map (no eye) puts Sho in Bokuto's line, the ball beats his platform into the bench** (Dec 12)
  Status: applied (Dec 12)
- R014 | Stale decision | Medium
  File: handofff.md, Status, - On hold until the user decides whether the editorial rules apply to it: new ch 15 "Call for the ball" as a **Suga POV**
  Conflicts with: handofff.md, Status: "ch 15 revised (light, -5.8%; stays in Sho's POV, Ganesh took the recommended option" (Dec 4); and two lines up: "Next (editorial pass): **done.**" The line before this one also says "Phase 1 (assessment and proposed chapter map, report-only) has NOT started".
  Dates: Nov 23; Dec 4; Dec 10.
  Current: Dec 4 and Dec 10. Two lines of the same Status list contradict each other.
  Old: - On hold until the user decides whether the editorial rules apply to it: new ch 15 "Call for the ball" as a **Suga POV**
  New: - History (settled Dec 4: ch 15 stays in Sho's POV; the note below is the old Suga POV plan): new ch 15 "Call for the ball" as a **Suga POV**
  Status: applied (Dec 12)
- R015 | Stale decision | Low
  File: handofff.md, Status, Phase 1 (assessment and proposed chapter map, report-only) has NOT started;
  Conflicts with: handofff.md, Status: "Next (editorial pass): **done.**"
  Dates: Nov 23; Dec 10.
  Current: Dec 10.
  Old: Phase 1 (assessment and proposed chapter map, report-only) has NOT started; Phase 2 starts only after the user's own message approves the map.
  New: Phase 1 and Phase 2 are finished (the whole pass is done, Dec 10).
  Status: applied (Dec 12)
- R016 | Stale decision | Low
  File: handofff.md, User's rules (hard), - **POV chapters (Oct 30).** From ch 30
  Conflicts with: story bible.md, POV chapters: ch 7 "The sixth spot" (Ennoshita) and ch 21 "Don't wave goodbye" (Yamaguchi) (Dec 11).
  Dates: Oct 30; Nov 13; Dec 11.
  Current: Dec 11.
  Old: From ch 30, chapters told by other characters are sprinkled between Sho's
  New: Chapters told by other characters (the first is ch 7, Ennoshita) are sprinkled between Sho's
  Status: applied (Dec 12)
- R017 | Dead weight | Medium
  File: handofff.md, Where things live, - Story bible (live doc): https://claude.ai/artifact/
  Conflicts with: handofff.md line 3 and this section name arc-1-chapters.md and arc-2-chapters.md; the book is arc1.md, arc2.md, arc3.md in the repo (CLAUDE.md, Book and Webnovel stay in step: "The book (arc1.md, arc2.md, arc3.md here) is edited first"). Per-chapter workflow, step 6: "insert into the Arc 2 doc, export, save to the project"; step 2a sends the canon agent to fetch fandom pages, while Status says "in Claude Code cloud sessions the fandom wiki is blocked ... use the largest revision of each page" (Dec 10).
  Dates: Oct (live docs); Dec 10 (dump).
  Current: the repo files and the wiki dump. A new chat following "Where things live" would write chapters into a Claude Doc that is no longer the book.
  Old:
  ```
  - Story bible (live doc): https://claude.ai/artifact/CzEHV4vyfey9WUYExLRVrK. Project copy: second-serve/story-bible.md
  - Arc 1 chapters 1 to 19 (live doc, finished): https://claude.ai/artifact/XR47XChbme3QjgaTLAuPAL. Project copy: second-serve/arc-1-chapters.md
  - Arc 2 chapters from 19 (live doc): https://claude.ai/artifact/Vb8jKuNfrZmwMYVo927Uwv. Project copy: second-serve/arc-2-chapters.md
  ```
  New:
  ```
  - The book lives in the repo: `story bible.md`, `arc1.md` (ch 1 to 19), `arc2.md` (ch 20 to 36), `arc3.md` (ch 37 to 52). The old Claude Docs live docs and the ids below are history (Oct to Nov); never write chapters into them.
  ```
  Note: step 6 of the Per-chapter workflow ("insert into the Arc 2 doc, export") and step 2a's fandom fetches need the same update (edit the arc file in place; use the wiki dump).
  Status: applied (Dec 12)
- R018 | Stale decision | Low
  File: handofff.md, Status, Read the bible's "Revision of ch 1 to 34 (old 1 to 29)" section
  Conflicts with: story bible.md heading "## Revision of ch 1 to 36 (old 1 to 29) (user decisions, Nov 13)".
  Dates: Nov 13.
  Current: the bible heading.
  Old: Read the bible's "Revision of ch 1 to 34 (old 1 to 29)" section
  New: Read the bible's "Revision of ch 1 to 36 (old 1 to 29)" section
  Status: applied (Dec 12)

## story bible.md

- R019 | Bible vs wiki | High
  File: story bible.md, Voice sheet (early series), | Tanaka | Daichi-san, Suga-san, surnames loudly | Shouting, faces, over-celebrates |
  Conflicts with: wiki Ry_nosuke_Tanaka, Statistics: "his ability to perform when he's cornered doesn't deteriorate. He shows incredible mental fortitude during games, and this mental strength gives him the qualities of an ace. Although he doesn't demonstrate it, it's been noted by Daichi that he does have pretty good game sense." Quotes: "I'll have all of my regrets after the match!"; his haiku "It's a senpai's job / To always be there and help / His precious juniors". Relationships (with Noya): "Whenever they're excited, they tend to shout or celebrate excessively".
  Dates: voice sheet undated (early series).
  Current: the wiki. The row gives Tanaka only his volume, and the page follows it: Tanaka has about 37 all-caps lines across the chapters, five "FACE LIES!" in ch 49 alone (ch49:98, :102, :134, :284), "THAT'S MY SPOT YOU'RE BEING GOOD IN!" word for word in ch 18:140 and ch 45:164, and in ch 38:54 Sho sums him up as "Tanaka-senpai makes faces." His nerve when the team is cornered, his game sense and his plain senpai advice, the things that make him Tanaka, have no line in the rule.
  Old: | Tanaka | Daichi-san, Suga-san, surnames loudly | Shouting, faces, over-celebrates | Shows nearly everything, protective of juniors | Melts at "senpai", adopts him on the spot |
  New: | Tanaka | Daichi-san, Suga-san, surnames loudly | Rough and short. Loud when he's excited or defending a junior; steady when the team is cornered, because a bad stretch doesn't shake him. Better game sense than he shows. Gives juniors plain advice and means it ("I'll have all of my regrets after the match!") | Shows his joy, his anger and his tears; hides the fear that he's ordinary, and talks himself out of it | Melts at "senpai", adopts him on the spot |
  Pattern: P01
  Status: applied (Dec 12)
- R020 | Bible vs wiki | High
  File: story bible.md, Canon voices (short notes), - **Tanaka:** yells, "Ha?!", intimidation faces
  Conflicts with: wiki Ry_nosuke_Tanaka (as in R019): "his ability to perform when he's cornered doesn't deteriorate. He shows incredible mental fortitude during games".
  Dates: none.
  Current: the wiki. "yells" leads the note, and the note is the brief the interactions agent gets (handofff.md, Per-chapter workflow, step 2b: "Give it the bible's rules and the canon voice notes in the brief").
  Old: - **Tanaka:** yells, "Ha?!", intimidation faces, protective of juniors, cries easily, worships Kiyoko. Rough speech, big feelings said out loud.
  New: - **Tanaka:** rough speech, "Ha?!", intimidation faces, cries easily, worships Kiyoko. Loud when he celebrates or stands up for a junior, and level when the team is losing: a bad stretch doesn't shake him (canon: "I'll have all of my regrets after the match!"). A senpai who gives plain advice in his own words. One real shout in a scene is plenty; his other notes are his nerve, his kindness and his game sense.
  Pattern: P01
  Status: applied (Dec 12)
- R021 | Bible vs wiki | Medium
  File: story bible.md, Canon voices (short notes), - **Nishinoya:** declarations.
  Conflicts with: wiki Y_Nishinoya: "In-game, however, his attitude changes drastically as he becomes incredibly focused and serious, remaining calm and doing everything in his power to provide the support his team needs until the very end." Also "surprisingly considerate of his friends' feelings and insecurities".
  Dates: none.
  Current: the wiki. "Simple, loud, absolute" covers Noya off the court only; ch 38:54 has Sho say "Noya-senpai is short and shouts louder than Hinata." The calm libero in a rally and the friend who notices fear are missing.
  Old: - **Nishinoya:** declarations. "Leave it to me!" "I've got your back!" Simple, loud, absolute.
  New: - **Nishinoya:** declarations off the court ("Leave it to me!" "I've got your back!"), simple and absolute. In a rally he goes calm and focused, and his calls are short and clear. Kinder than he looks: he notices when a teammate is scared and says the thing that steadies him.
  Status: applied (Dec 12)
- R022 | Bible vs wiki | Medium
  File: story bible.md, Canon voices (short notes), - **Ennoshita:** calm, reasonable, mature
  Conflicts with: wiki Chikara_Ennoshita: 'He is considered the "Don of the Second Years" for his ability to rein in Tanaka and Nishinoya.' Also "lacks confidence in himself".
  Dates: none.
  Current: the wiki. "Few words" makes him a quiet face on the bench; canon gives him a job in the group (the one who reins in Tanaka and Noya) and a doubt of his own.
  Old: - **Ennoshita:** calm, reasonable, mature, the sensible second year. Few words, no counting gags.
  New: - **Ennoshita:** calm, reasonable, mature, the sensible second year, and the one who can rein in Tanaka and Noya. Quiet with the third years, blunt with his own year. Doubts himself as a player. No counting gags.
  Status: applied (Dec 12)
- R023 | Bible vs wiki | Medium
  File: story bible.md, Canon voices (short notes), - **Asahi:** hesitant, "um", apologizes
  Conflicts with: wiki Asahi_Azumane: "Glass Heart"; "he clearly states that he has no intention of letting anyone take his ace position away from him".
  Dates: none. Related decision: Ganesh, Dec 12, Asahi stays the ace in Sho's first year (bible Master prompt, hard rule 4).
  Current: the wiki. The note gives only the timid half. The half that wants the ball is what makes "Asahi stays the ace" believable next to a sub ace, and the bible's ace path needs it on the page.
  Old: - **Asahi:** hesitant, "um", apologizes, self-deprecating, big and gentle.
  New: - **Asahi:** hesitant, "um", apologizes, self-deprecating, big and gentle (canon calls it a glass heart). Under that, he wants the ball: once he's back, he says plainly that nobody takes the ace spot from him, and he means it.
  Status: applied (Dec 12)
- R024 | Bible vs wiki | Low
  File: story bible.md, Noun KB: characters, Karasuno players, | 3 | Azumane Asahi |
  Conflicts with: wiki Asahi_Azumane (as in R023).
  Dates: none.
  Current: the wiki.
  Old: | 3 | Azumane Asahi | 3 | Wing spiker, ace | 184.7\* | Biggest power, timid personality |
  New: | 3 | Azumane Asahi | 3 | Wing spiker, ace | 184.7\* | Biggest power; gentle and nervous, but won't give up the ace spot |
  Status: applied (Dec 12)
- R025 | Bible vs wiki | Medium
  File: story bible.md, Canon voices (short notes), - **Kiyoko:** very few words.
  Conflicts with: wiki Kiyoko_Shimizu: "After Yachi joins the team, Kiyoko opens up a lot more and she is seen smiling more often, even cracking jokes". Also "serious and passionate" about the manager's job.
  Dates: none.
  Current: the wiki. Yachi joins in ch 38, so from Arc 3 on the note is out of date.
  Old: - **Kiyoko:** very few words.
  New: - **Kiyoko:** few words, serious about the manager's job, and people stop when she speaks. After Yachi joins (ch 38) she opens up: she smiles more and now and then makes a small joke.
  Status: applied (Dec 12)
- R026 | Bible vs wiki | Medium
  File: story bible.md, Soul sheet, Nishinoya Yu, Tsukishima Kei, Yamaguchi Tadashi, Ennoshita Chikara (canon, short), - **Tsukishima:** won't care too much
  Conflicts with: wiki Kei_Tsukishima: he became "Karasuno's blocking playmaker, thanks to encouragement he received from various people at the Tokyo training camp,particularly [[Tadashi Yamaguchi|Yamaguchi]] and [[Kōtarō Bokuto|Bokuto]]." Bible, Arc 3 outline, ch 44 row: "The moonrise night itself is Tsukishima and Yamaguchi's".
  Dates: none.
  Current: the wiki. The soul entry is frozen at his Arc 1 self, and its only Sho line is "Notices Sho noticing." In Arc 3 his change belongs to Yamaguchi, Bokuto and Kuroo; the entry should say so, so nobody hands it to Sho.
  Old: - **Tsukishima:** won't care too much because his brother cared and got hurt. Plays smart, gives the minimum on purpose. Notices Sho noticing.
  New: - **Tsukishima:** won't care too much because his brother cared and got hurt. Plays smart, gives the minimum on purpose, and finds open effort annoying. Notices Sho noticing. At the Tokyo camp he starts to care, through Yamaguchi, Bokuto and Kuroo (the moonrise night, ch 44, is his); Sho is never the reason.
  Status: applied (Dec 12)
- R027 | Bible vs wiki | Low
  File: story bible.md, Soul sheet, Nishinoya Yu, Tsukishima Kei, Yamaguchi Tadashi, Ennoshita Chikara (canon, short), - **Ennoshita:** ran from practice once
  Conflicts with: wiki Chikara_Ennoshita (as in R022).
  Dates: none.
  Current: the wiki.
  Old: - **Ennoshita:** ran from practice once and came back. Watches everything; says little.
  New: - **Ennoshita:** ran from practice once and came back, and still feels it. Watches everything. Says little to the third years, and he's the one who makes Tanaka and Noya settle down.
  Status: applied (Dec 12)
- R028 | Bible vs wiki | Low
  File: story bible.md, Canon voices (short notes), - **Hinata:** loud, short bursts
  Conflicts with: wiki Sh_y_Hinata: "he is also shown to be quite observant. He is capable of reading social cues and be incredibly empathetic toward others' struggles. As such, he often says just what others need to hear".
  Dates: none.
  Current: the wiki. The note makes him noise only; the side of him that reads people is the one that meets Sho.
  Old: - **Hinata:** loud, short bursts, sound words ("the ball went whoosh"), lots of questions and "amazing!", honest, scared then fired up. Polite to seniors.
  New: - **Hinata:** loud, short bursts, sound words ("the ball went whoosh"), lots of questions and "amazing!", honest, scared then fired up. Polite to seniors. He reads people better than he seems to, and now and then says exactly what someone needs to hear.
  Status: applied (Dec 12)
- R029 | Bible vs wiki | Low
  File: story bible.md, Voice sheet (early series), | Hinata | Kageyama (or "stupid King" when mad)
  Conflicts with: wiki Tobio_Kageyama, nicknames: "Bakageyama ... (by Shōyō Hinata". Chapters: ch 22:32 "I can't SET MYSELF, BAKAGEYAMA!"; "stupid King" appears in no chapter.
  Dates: none.
  Current: the wiki and the chapters.
  Old: | Hinata | Kageyama (or "stupid King" when mad), Tanaka-senpai, Sugawara-san, Daichi-san |
  New: | Hinata | Kageyama (or "Bakageyama" when mad), Tanaka-senpai, Sugawara-san, Daichi-san |
  Status: applied (Dec 12)
- R030 | Bible vs wiki | Medium
  File: story bible.md, Canon voices (short notes), - **Takeda:** polite, earnest
  Conflicts with: no note exists for Yachi (9 chapters), Kinoshita (8) or Narita (15). Wiki Hitoka_Yachi: "paranoid with an overactive imagination"; Hisashi_Kinoshita: "very anxious when it comes to his own abilities"; Kazuhito_Narita: a "calm, friendly person who doesn't get riled up too easily".
  Dates: none.
  Current: add the three notes after Takeda's line (missing line, so Old is the line they go after).
  Old: - **Takeda:** polite, earnest, long sentences, a little poetic, admits what he doesn't know.
  New:
  ```
  - **Takeda:** polite, earnest, long sentences, a little poetic, admits what he doesn't know.
  - **Yachi:** nervous, apologizes, imagines the worst out loud, then does the job well. Looks after people and writes everything down.
  - **Kinoshita:** worried about his own play, warm to the team, quick to tease Tanaka from the bench.
  - **Narita:** calm and friendly, hard to rile.
  ```
  Status: applied (Dec 12)
- R031 | Bible vs chapters | Low
  File: story bible.md, Original nouns: Sho and his eyes, Kiyose Sho, | Age / school | 15, Karasuno 1st year (class open) |
  Conflicts with: ch 2:18 "Kiyose Sho. 1-5."; ch 2:94 "the same third-floor classroom, 1-5"; handofff.md, Open threads: "Sho is in class 1-5 (Yachi's canon class)."
  Dates: none.
  Current: the chapters.
  Old: | Age / school | 15, Karasuno 1st year (class open) |
  New: | Age / school | 15, Karasuno 1st year, class 1-5 (Yachi's class) |
  Status: applied (Dec 12)
- R032 | Stale decision | High
  File: story bible.md, Master prompt, HARD RULES, rule 11 "The heart of the story comes first"
  Conflicts with: planning/reviews/eye_and_sho/design.md, Sho's player identity: "**He never sets.**"; design.md, D11: "**Near-truths (decided, Question 12):** none, ever. Nobody suspects the other life, and the truth stays with Sho until he dies."
  Dates: hard rules Oct 30 to Dec 12; design decisions Dec 12.
  Current: design.md (Dec 12). Neither rule is anywhere in the bible's hard rules, and the no-near-truths rule is in no rule file at all. Every agent reads the master prompt first.
  Old:
  ```
      hotter, and people start again from the bottom with no regrets.
  ```
  New:
  ```
      hotter, and people start again from the bottom with no regrets.
  12. Sho never sets (Dec 12). On a bad second ball he hits it or covers;
     other people set for him.
  13. No near-truths, ever (Dec 12). Nobody suspects the other life, and
     the truth stays with Sho until he dies. No line hints at it, as a
     joke or otherwise.
  ```
  Pattern: P19
  Status: applied (Dec 12)
- R033 | Stale decision | High
  File: story bible.md, The all-rounder (how his play changes, skill by skill), | Set | Only by accident |
  Conflicts with: design.md, Sho's player identity: "**He never sets.**"; bible, Who reads Sho: "sets for Sho and teaches him to decide late (ch 46; Sho never sets, Ganesh Dec 12)".
  Dates: row Oct 30; rule Dec 12.
  Current: Dec 12. The row still plans an emergency set and "A usable high set" as his Arc 3 goal. Ch 45:146 already shows the new version: "He took the ball at the antenna, a bad ball, too tight to the net and drifting" and he swings at it.
  Old: | Set | Only by accident | Emergency 2nd ball: calls "Mine!" and sends a high set to the side with the smaller block; Akaashi teaches him hands | A usable high set |
  New: | Set | Never (Ganesh, Dec 12) | When the 2nd ball breaks down he calls who takes it (ch 48) and hits or covers; Akaashi sets for him and teaches him to decide late (ch 46) | Calls the broken 2nd ball; never sets it |
  Pattern: P19
  Note (merge): Combined with reader 7b's finding on the same text; one fix covers both.
  Status: applied (Dec 12)
- R034 | Stale decision | Medium
  File: story bible.md, Soul spine, the eye stops costing anything, the burning gone by the Saitama week
  Conflicts with: story bible.md, The eye: how it grows: "**Ganesh, Dec 12:** ... When he asks for it, it comes, and it always depends on his stamina. The cost lessens through Arc 3."
  Dates: soul spine Oct 30; Dec 12.
  Current: Dec 12. "Stops costing anything" tells a writer the eye is free from mid-Arc 3; Dec 12 says it always draws on his stamina (design.md says ch 49 shows the limit).
  Old: the eye stops costing anything, the burning gone by the Saitama week
  New: the eye costs less each day and the burning is gone by the Saitama week, though every ask still draws on his stamina and a long day slows it
  Status: applied (Dec 12)
- R035 | Stale decision | Medium
  File: story bible.md, Master prompt, HARD RULES, rule 10, (see "POV chapters"; the 1st is ch 15, Suga)
  Conflicts with: handofff.md, Status: "ch 15 revised (light, -5.8%; stays in Sho's POV, Ganesh took the recommended option"; bible, POV chapters: "ch 7 "The sixth spot" (Ennoshita) and ch 21 "Don't wave goodbye" (Yamaguchi)"; ch 7 is titled "Chapter 7: The sixth spot (Ennoshita)", ch 15 "Chapter 15: Call for the ball" in Sho's POV.
  Dates: rule Nov 13; reversal Dec 4; numbering Dec 11.
  Current: Dec 4 and Dec 11.
  Old:
  ```
     "POV chapters"; the 1st is ch 15, Suga).
  ```
  New:
  ```
     "POV chapters"; the 1st is ch 7, Ennoshita).
  ```
  Status: applied (Dec 12)
- R036 | Stale decision | Low
  File: story bible.md, Revision of ch 1 to 36 (old 1 to 29), Decided (user, Nov 13), - **POVs before ch 30 are allowed.**
  Conflicts with: handofff.md, Status: ch 15 "stays in Sho's POV, Ganesh took the recommended option" (Dec 4).
  Dates: Nov 13; Dec 4.
  Current: Dec 4. The line still reads as a live decision. The POV section's "**User, Nov 13:** ... (old ch 12, now ch 15, becomes a Suga POV)" is a dated quote and can stay as history once this line records the reversal.
  Old: - **POVs before ch 30 are allowed.** Old ch 12 "Call for the ball" (new ch 15) becomes a **Suga POV**. A Daichi POV during Golden Week stays optional.
  New: - **POVs before ch 30 are allowed.** Old ch 12 "Call for the ball" (new ch 15) was to become a **Suga POV**; on Dec 4 Ganesh kept it in Sho's POV. The first POV chapter is ch 7 "The sixth spot" (Ennoshita). A Daichi POV during Golden Week stays optional.
  Status: applied (Dec 12)
- R037 | Decision review | High
  File: story bible.md, Arc 3 outline, ch 49 row, Tanaka: "FACE LIES!" Nekomata calls a timeout for #13.
  Conflicts with: ch 49:98 "THAT WAS A LIE!" Tanaka roared, across the whole court. "YOUR FACE LIED! FACE LIES!"; ch 49:102 "FEET, FACE, SAME THING!" Tanaka was beaming. "FACE LIES! I KNEW YOU HAD IT IN YOU!"; ch 49:134 "FACE LIES!" bellowed Tanaka, from the other end of the court, at nobody in particular, with his fists in the air.; ch 49:284 "with Tanaka on one side yelling "FACE LIES!" every ten meters for no reason at all".
  Dates: outline row Oct 30, revised later; origin is handofff.md, Open threads: "Face lies if you make it." (he'll fix it).
  Current: Decision review. The row quotes a shout, so the chapter used it as a refrain: five times in one chapter, the last two for no reason. It shrinks Tanaka to a catchphrase in the chapter where Sho's showcase needs him as a real teammate. Verdict: change. Keep the beat (Tanaka sees the lie and claims it, since the line is his from ch 34), drop the quoted shout from the plan.
  Old: Tanaka: "FACE LIES!" Nekomata calls a timeout for #13.
  New: Tanaka sees the lie work and claims it once, in his own words. Nekomata calls a timeout for #13.
  Pattern: P20
  Note (merge): Combined with reader 7b's finding on the same text; one fix covers both.
  Status: applied (Dec 12)
- R038 | Decision review | Low
  File: story bible.md, Eyes as a weapon, ### Weapons (private names, each used at most once in prose)
  Conflicts with: design.md, Part 3, item 7 (recommendation, not yet decided): drop "each used once in prose" and keep the names as planning labels only. Chapters: none of the ten Arc 3 names (Suzumushi, Byakugan, Kagemane, Hawk-Eye, Kawarimi, Blind Spot, Sogeking, Den Den Mushi, Kai as a weapon) appears in any chapter, which matches design E6 (the eye has no name in his head).
  Dates: Oct 30; recommendation Dec 12.
  Current: Question for Ganesh. The chapters already follow "never in prose"; the header still permits one use each, and the Arc 4 list says the same.
  Old: ### Weapons (private names, each used at most once in prose)
  New: Question for Ganesh. Option A (design item 7): "### Weapons (planning labels only, never in prose)". Option B: keep as is.
  Note (merge): Combined with reader 7b's finding on the same text; one fix covers both.
  Status: applied (Dec 12)
- R039 | Contradiction | High
  File: `story bible.md`, "Eyes as a weapon" > "The doctrine", point 4: "who sets the 2nd ball when he has to"
  Conflicts with: `planning/reviews/eye_and_sho/design.md`, "Sho's player identity": "**He never sets.**"; `planning/arc4/BRIEF.md`, hard rules: "Sho never sets, in any game (Ganesh, Dec 12)". Ch 48 now has Sho call the broken second ball for Daichi to set: "DAICHI-SAN! HIGH! LEFT!"
  Dates: doctrine Oct 30; never sets Dec 12.
  Current: Dec 12. The doctrine is the master plan every later arc file copies, so it would put Sho back on the second ball.
  Old: 4. **It shows on the court, never in speeches.** The reader sees the eye in Sho's head; everyone else sees a 1st year who is always where the ball goes, whose passes get cleaner, whose blocks start landing, who sets the 2nd ball when he has to, who serves at the right person.
  New: 4. **It shows on the court, never in speeches.** The reader sees the eye in Sho's head; everyone else sees a 1st year who is always where the ball goes, whose passes get cleaner, whose blocks start landing, who calls the broken 2nd ball for the right man to take, who serves at the right person.
  Pattern: P19
  Note (merge): Combined with reader 7a's finding on the same text; one fix covers both.
  Status: applied (Dec 12)
- R040 | Stale decision | Medium
  File: `story bible.md`, "Eyes as a weapon" > "The all-rounder", line under the table: "Ukai has a 1st year he can put in for anyone in the back row or on the wing."
  Conflicts with: design.md, Question 21 answer: Sho comes on "in Asahi's or Tanaka's place... Sometimes Tsukishima or Hinata come off for him to rest. Daichi never comes off (the captain), and Kageyama never does (the setter)." Bible "Sho's place on the team" already says the same.
  Dates: Oct 30 vs Dec 12.
  Current: Dec 12. "Anyone in the back row or on the wing" includes Daichi, the one wing spiker Sho may never replace.
  Old: By Spring High prelims, Ukai has a 1st year he can put in for anyone in the back row or on the wing.
  New: By Spring High prelims, Ukai has a 1st year he can put in for Asahi or Tanaka, or to rest Tsukishima or Hinata, and never for Daichi or Kageyama (Ganesh, Dec 12).
  Note (merge): Combined with reader 7a's finding on the same text; one fix covers both.
  Status: applied (Dec 12)
- R041 | Bible vs chapters | Medium
  File: `story bible.md`, "Arc 3 outline", row 46: "Akaashi teaches him hands."
  Conflicts with: ch 46: "So I'll set you, and when you're at the top I'll say one word, *line* or *cross*. Hit where I say." The bible's own "Who reads Sho" row was corrected Dec 12: "sets for Sho and teaches him to decide late (ch 46; Sho never sets, Ganesh Dec 12)".
  Dates: outline Oct 30; Akaashi row Dec 12.
  Current: the Dec 12 row and ch 46. "Teaches him hands" means setting hands, which no chapter shows and the rule forbids.
  Old: Phone call: tells Mio all of it. Akaashi teaches him hands. Nekomata's tape
  New: Phone call: tells Mio all of it. Akaashi sets for him and calls line or cross at the top, so he learns to decide late. Nekomata's tape
  Pattern: P19
  Note (merge): Combined with reader 7a's finding on the same text; one fix covers both.
  Status: applied (Dec 12)
- R042 | Bible vs chapters | Low
  File: `story bible.md`, "Eyes as a weapon" > "Training (June to August)", progress markers: "Akaashi's sets read (6/20, then 13/20 once he reads the hitters instead)"
  Conflicts with: ch 46: "On the first twenty, six went where Akaashi said. On the second twenty, eleven. On the third... it was fourteen." `planning/arc4/08_continuity.md` already records "6/20, 11/20, 14/20" as the hitting lesson (Dec 12).
  Dates: Oct 30 vs the page.
  Current: ch 46. The marker describes a set-reading drill the book never wrote.
  Old: Akaashi's sets read (6/20, then 13/20 once he reads the hitters instead)
  New: Akaashi's line-or-cross calls hit (6/20, 11/20, 14/20, ch 46)
  Status: applied (Dec 12)
- R043 | Decision review | Medium
  File: `story bible.md`, "Arc 4 outline" > "Power rules for Arc 4 (from 05)": "Weapons (private names, each used once in prose): Kagura Shingan (Field map, ch 55), Shunpo..., Mirage Tempo..., Getsuga..., Kage Bunshin..., Tekkai..."
  Conflicts with: design.md E6 and Part 3 item 7 (as R006). `planning/arc4/10_structure.md` writes each one into a chapter as "(once, as a thought)" (ch 55, 56, 65, 66, 71, 73), and the bible spine bolds "**Field map forms (Kagura Shingan)**".
  Dates: Nov 12 vs Dec 12.
  Current: Dec 12 direction. Damage is future only: six anime technique names in Sho's head in one arc would undo the Dec 12 work that cut "Observation Haki" from his thoughts.
  Old: Weapons (private names, each used once in prose)
  New: Weapons (planning labels only; never in prose or in Sho's head)
  Note: FUTURE rule wording, not plot. The six "(once, as a thought)" notes in 10_structure follow when the Arc 4 work starts.
  Status: applied (Dec 12)
- R044 | Stale decision | Medium
  File: `story bible.md`, "Arc 4 outline" > "Power rules for Arc 4 (from 05)": "The eye loses on the page in every match after Ougiminami."
  Conflicts with: design.md, Question 1 (answered Dec 12): "The eye comes in most matches and wins small things. The five-set final keeps the stamina fade." Its bible line (B22) was taken out of the apply and parked in "Future (after Arc 3)".
  Dates: Nov 12 vs Dec 12.
  Current: Dec 12, but Ganesh parked it on purpose. The bible section says "Where a report disagrees with this section, this section wins", so a writer starting Arc 4 from the bible gets the old rule as the authority.
  Old: - The eye loses on the page in every match after Ougiminami. If a draft has the eye winning a big point, rewrite it so the arms win.
  New: Question for Ganesh. (a) Recommended: keep the line and add after it: "(Superseded Dec 12, Question 1: the eye comes in most matches and wins small things; see `planning/reviews/eye_and_sho/design.md`, "Future (after Arc 3)", B22. Applied when the Arc 4 work starts.)" (b) Leave it until the future pass, as decided at 09:43.
  Status: applied (Dec 12)
- R045 | Stale decision | Medium
  File: `story bible.md`, "Arc 4 outline" > "Sho's minutes": "Tanaka starts every match. Sho starts only 2 sets..."
  Conflicts with: design.md, "Sho's substitutions" (guidance Ganesh approved Dec 12): "Some matches pass with no Sho substitution at all, so he never pushes the canon players off the court." The minutes table puts Sho on court in all six prelim matches (Ougiminami set 2, Kakugawa set 1, Johzenji set 1, Wakutani set 3, every Seijoh set, sets 3 to 5 of the final).
  Dates: Nov 12 vs Dec 12.
  Current: Dec 12. Not tagged FUTURE in design.md, so it applies now.
  Old: Tanaka starts every match. Sho starts only 2 sets, both for a reason a reader can repeat. Every canon ending has him off court or in the back row with nothing to do.
  New: Question for Ganesh. Which match passes with no Sho at all? Options: (a) Kakugawa, recommended: a short match where Daichi's soft-block call and Tsukishima's stuff are the story, and Sho's beat there can move to another match; (b) Johzenji, which loses the jump-float debut (it would then debut at Wakutani South); (c) keep all six and record that the guidance is met across the whole tournament.
  Status: applied (Dec 12)

## planning/PROJECT_INSTRUCTIONS.md

- R046 | Stale decision | Medium
  File: planning/PROJECT_INSTRUCTIONS.md, MY DECISIONS, - Sho is an ace (outside hitter) being built and plays the wing.
  Conflicts with: design.md (Dec 12) and bible hard rules 3 and 4, as in R004.
  Dates: Dec 4 to Dec 10; Dec 12.
  Current: Dec 12. This file is the Claude project's instructions box, so a chat outside the repo never sees today's rules.
  Old: - Sho is an ace (outside hitter) being built and plays the wing. Receive, defense and the eye are the all-rounder layer of an ace. Never make him excessively competent.
  New:
  ```
  - Sho is an ace (outside hitter) being built and plays the wing. Receive, defense and the eye are the all-rounder layer of an ace. Never make him excessively competent.
  - Asahi is the ace in Sho's first year; Tanaka moves up one step at a time. Sho comes in for Asahi or Tanaka, sometimes for Tsukishima or Hinata, never for Daichi or Kageyama, with Ukai's reason on the page. Sho never sets (Dec 12).
  - No near-truths, ever: nobody suspects the other life, and the truth stays with Sho until he dies (Dec 12).
  - The eye is a partial awakening, an edge and never a superpower. When he asks for it, it comes, and every ask draws on his stamina; the cost lessens through Arc 3 (Dec 12).
  ```
  Pattern: P19
  Status: applied (Dec 12)

## planning/arc3/07_soul.md

- R047 | Dead weight | Low
  File: planning/arc3/07_soul.md, banner "Overridden in part (Ganesh, Dec 10)": "ch 50 is the source of truth."
  Conflicts with: the file's own old numbering (barbecue = ch 45) and today's numbering (ch 52). "Ch 50" was the Nov 14 number, so the banner points at the Ubugawa and Fukurodani games in today's book.
  Current: ch 52.
  Old: ch 50 is the source of truth.
  New: ch 52 (today's numbering) is the source of truth.
  Pattern: P21
  Status: applied (Dec 12)

## planning/arc3/BRIEF.md

- R048 | Dead weight | Medium
  File: planning/arc3/BRIEF.md, top of file (no "Old chapter numbers" banner)
  Conflicts with: `planning/revision/CHAPTER_MAP.md` (as R025). None of the eleven `planning/arc3/` files carries the banner, though all use old numbers (BRIEF: "Arc 1 chapters 1-15... Arc 2 chapters 16-28"; 10_structure's table starts "| 29 | Invitation |", today's ch 36).
  Current: CHAPTER_MAP.
  Old: # Shared brief for the Arc 3 planning agents ("Second Serve", a Haikyuu!! reincarnation fanfic)
  New:
  ```
  # Shared brief for the Arc 3 planning agents ("Second Serve", a Haikyuu!! reincarnation fanfic)

  > **Old chapter numbers.** This file uses the OLD chapter numbers (for example "ch 22" for the forced eye is today's ch 29, and "ch 45" for the barbecue is today's ch 52). Read them through `planning/revision/CHAPTER_MAP.md`.
  ```
  Note: the same banner, under each title, for `01_science.md` to `10_structure.md`.
  Pattern: P21
  Status: applied (Dec 12)

## planning/arc4/01_canon.md

- R049 | Dead weight | Medium
  File: planning/arc4/01_canon.md, top of file (no "Old chapter numbers" banner)
  Conflicts with: `planning/revision/CHAPTER_MAP.md`: "Historical planning reports (`planning/arc3/`, `planning/arc4/01` to `09` and `planning/arc4/BRIEF.md`...) keep the OLD numbers". Only BRIEF.md says so at its top; 01 to 09 don't, and they cite chapters like "ch 44" (today's ch 51) and "ch 45" (today's ch 52) with nothing to warn the reader.
  Current: CHAPTER_MAP.
  Old: # 01: Haikyuu Arc 4 canon, detailed (Spring High Miyagi prelims, manga ch ~98 to ~190, anime S2 ep 12 to 25 and S3 ep 1 to 10)
  New:
  ```
  # 01: Haikyuu Arc 4 canon, detailed (Spring High Miyagi prelims, manga ch ~98 to ~190, anime S2 ep 12 to 25 and S3 ep 1 to 10)

  > **Old chapter numbers.** This report uses the OLD chapter numbers (for example "ch 44" is today's ch 51 and "ch 45" is today's ch 52). Read them through `planning/revision/CHAPTER_MAP.md`.
  ```
  Note: the same banner, under each file's own title, for `02_ace_science.md` to `09_divergence.md`.
  Pattern: P21
  Status: applied (Dec 12)

## planning/arc4/06_soul.md

- R050 | Plan vs chapters | High
  File: planning/arc4/06_soul.md, Kageyama and Sho sample dialogue: "The 1 from the back. At Fukurodani. At match point."
  Conflicts with: ch 51 after D051-03, as in R012.
  Current: ch 51. Same beat as 10_structure ch 58; whatever Ganesh picks for R012 applies here.
  Old: > "The 1 from the back. At Fukurodani. At match point."
  New: Question for Ganesh (same options as R012). Option (a) here: > "The run from the back. At Fukurodani. At match point." / > "They believed it." / > "Next time I'm setting it."
  Pattern: P19
  Status: applied (Dec 12)

## planning/arc4/10_structure.md

- R051 | Stale decision | Medium
  File: planning/arc4/10_structure.md, "Ch 53: Shoes you don't care about (Sho)", "Sho wants": "for 9 years."
  Conflicts with: design.md Decisions log 28 (Dec 12, 10:24): "Let's Satoshi's analyst be Eight years." The bible's ace path already says "for 8 years".
  Dates: Nov 12 vs Dec 12.
  Current: eight. The apply changed chapters, Continuity blocks, bible and handoff, not the Arc 4 spec, which is the file chapter 53 will be written from.
  Old: written by the man who watched V.League strength coaches for 9 years.
  New: written by the man who watched V.League strength coaches for 8 years.
  Pattern: P19
  Status: applied (Dec 12)
- R052 | Plan vs chapters | High
  File: planning/arc4/10_structure.md, "Ch 58: Land it (Sho)", conversation 2: "The 1 from the back. At Fukurodani." "Konoha dug it."
  Conflicts with: ch 51 after D051-03 (Dec 12): Sho's back-row run at 23-24 is a decoy ("It was the ball they'd run in practice and kept for a match, and Fukurodani had to believe it was coming"), Kageyama sets Tanaka, and "Konoha dug Tanaka". Sho hits no back-row ball at Fukurodani in ch 50 or 51.
  Dates: plan Nov 12; ch 51 change Dec 12.
  Current: ch 51. As written, Kageyama asks Sho to fix a swing he never took, and the ball "built" here is the one Sho asks for at Seijoh (ch 69) and in the final (ch 72), so the error runs through the arc's spine.
  Old: "The 1 from the back. At Fukurodani." "Konoha dug it."
  New: Question for Ganesh. (a) Recommended, rebased on ch 51's decoy: "The run from the back. At Fukurodani. At match point." "They believed it." "Next time I'm setting it. What do you want from it." (the plan's next line, "What do you want from it.", then drops); (b) rebase on ch 50's out-of-system kill at the net and drop "from the back"; (c) keep the beat and add a back-row swing to an earlier camp game in Arc 3 (a new chapter fact, so Ganesh's call).
  Note: the same exchange is in `planning/arc4/06_soul.md` (R022), and `08_continuity.md` item 25 still reads "Partly paid (back-row set at match point, ch 44...)".
  Pattern: P19
  Status: applied (Dec 12)
- R053 | Plan vs chapters | Low
  File: planning/arc4/10_structure.md, "Ch 62: Ikkei (Sho)", "Canon anchor": "I want to see if he's done it."
  Conflicts with: ch 42 after D042-04: "Bring him back after the camp. I want to see which half he's in."
  Dates: plan Nov 12; ch 42 change Dec 12.
  Current: ch 42. Ch 62 pays this line, so the payoff should quote the line that is on the page ("which half" also sets up the scarecrow joke for the children's gym).
  Old: "Bring him back after the camp. I want to see if he's done it." (08 item 13.)
  New: "Bring him back after the camp. I want to see which half he's in." (08 item 13; line as changed Dec 12, D042-04.)
  Pattern: P19
  Status: applied (Dec 12)
- R054 | Plan vs chapters | Medium
  File: planning/arc4/10_structure.md, "Ch 62: Ikkei (Sho)", conversation 1: "(His old teammate on a broken ankle is on the page from Arc 3; never named here.)"
  Conflicts with: ch 42, Ikkei's only chapter: no teammate, ankle or injury story (grep "ankle", "broke", "teammate" across ch 37 to 52 finds nothing about Ikkei). The only near thing is "the man in the old team photo in Karasuno's club room, the one everybody looked at and nobody talked about".
  Current: ch 42. The plan's "Ikkei looks at Keishin, not at Sho, for a while" leans on a seed that was never planted, so the look would mean nothing to a reader.
  Old: (His old teammate on a broken ankle is on the page from Arc 3; never named here.)
  New: Question for Ganesh. (a) Recommended: replace with "(Nothing about Ikkei's past is on the page; the look at Keishin carries it alone.)"; (b) plant one line about the old teammate earlier in Arc 4 (ch 57 or 58, from Keishin), then keep the beat.
  Status: applied (Dec 12)
- R055 | Plan vs chapters | Medium
  File: planning/arc4/10_structure.md, "Ch 59: Tanaka starts (Sho)", conversation 3: "Oh, it's the one who tooled Aone."
  Conflicts with: ch 25: Sho tooled "the right-side blocker" ("This time the right-side blocker was on time... Sho hit high off the outside hand"), while "the big one" stuffed him; ch 45: "Against Date Tech, after Aone, their big blocker, had stuffed him twice."
  Current: ch 25 and ch 45. Futakuchi would be misremembering his own match.
  Old: Oh, it's the one who tooled Aone. Do it again, I dare you.
  New: Oh, it's the one who tooled our right side. Do it again, I dare you.
  Note: the same chapter's "Aone nods once after the tool" is a new tool in ch 59 and can stay.
  Status: applied (Dec 12)
- R056 | Stale decision | High
  File: planning/arc4/10_structure.md, "Ch 69: 1 more (Sho)", "He does": "1 line of Osaka: a setter calling "Matsumoto!" and the hand staying down."
  Conflicts with: bible, "Arc 4 outline" > "Other decisions": "Every gym memory is in Sendai, at an away tournament the spring before the knee went (the 22-22 match, the setter calling *Matsumoto!*, floor wax). No gym in Osaka on the page (Ganesh, Dec 12)." Ch 52 ties the memory to Sendai too.
  Dates: Nov 12 vs Dec 12.
  Current: Dec 12. This is the arc's soul climax image, and design.md's leave-list names only 06_soul.md's copy, so this one would survive the later pass.
  Old: 1 line of Osaka: a setter calling "Matsumoto!" and the hand staying down.
  New: 1 line of Sendai: a setter calling "Matsumoto!" and the hand staying down.
  Pattern: P19
  Status: applied (Dec 12)
- R057 | Plan vs chapters | Medium
  File: planning/arc4/10_structure.md, "Ch 57: Behind Shimada Mart (Sho)", "He does": "Yamaguchi is already there, and goes still when he sees him."
  Conflicts with: ch 21: Sho brought Yamaguchi to Shimada and fetches him every week ("Kiyose had been at the bus stop at nine every Sunday since"), and Shimada coaches both of them ("Kiyose, you too"); design.md Question 7 (Dec 12): "Shimada's Sundays happen but are short". The plan stages Sho's arrival as a surprise intrusion on Yamaguchi's secret, and has Shimada size up Sho's serve as if for the first time.
  Dates: plan Nov 12; ch 21 Dec 8 to 11; Q7 Dec 12.
  Current: the chapters. Yamaguchi's fear of the pinch-serve slot (the hook) still works; the surprise doesn't.
  Old: Sunday behind Shimada Mart: Yamaguchi is already there, and goes still when he sees him.
  New: Question for Ganesh. (a) Recommended: the next ordinary short Sunday, and the new thing is the jump: "Sunday behind Shimada Mart, the short session as always: Yamaguchi goes still when Sho goes back to the jump float."; (b) the Sundays lapsed over the camp summer and this is the first one back (needs one line saying so).
  Status: applied (Dec 12)
- R058 | Dead weight | Medium
  File: planning/arc4/10_structure.md, "11. Canon checks for the canon agent (per chapter)"
  Conflicts with: the same file's section 5 and the bible spine (Dec 11 numbers): Ougiminami is ch 55, Kakugawa 56, Johzenji 65, Wakutani 66, Seijoh 67 to 69, the final 70 to 73, January 74. Section 11 still uses the Nov 14 numbers, two lower.
  Dates: renumbered Dec 11; section 11 missed.
  Current: Dec 11. A canon agent working "per chapter" would check Ougiminami facts for ch 53, which is the weight room.
  Old:
  ```
  - **53:** Ougiminami venue, Towada and Akimiya details, the 1st quick of the tournament, the match point.
  - **54:** Kakugawa set 2 score; when Daichi calls the soft block; Tsukishima's 17-15 stuff; Hyakuzawa's position (wing, which side he blocks).
  - **63:** which set the nosebleed is in; Suga and Narita's order; Kiyoko's *ganbatte*; Futamata's position.
  - **64:** when in set 1 the collision happens; Nakashima's set 1 ace off Ennoshita; whether Daichi returns; set 3's last point.
  - **65 to 67:** Kyoutani's entry point; Yamaguchi's set 2 run and its end; Kunimi's late entry; Oikawa's off-court set; the last rally; Seijoh's coach's line.
  - **68 to 71:** Tsukishima's injury (set and score); Suga's double switch (set); Yamaguchi's serve in the final (set); Semi's pinch serves; Goshiki's net touch; the last rally and point; Akiteru and Saeko in the stands.
  - **72:** canon's camp invitations and when they're announced; who attends the Miyagi 1st-year camp.
  ```
  New:
  ```
  - **55:** Ougiminami venue, Towada and Akimiya details, the 1st quick of the tournament, the match point.
  - **56:** Kakugawa set 2 score; when Daichi calls the soft block; Tsukishima's 17-15 stuff; Hyakuzawa's position (wing, which side he blocks).
  - **65:** which set the nosebleed is in; Suga and Narita's order; Kiyoko's *ganbatte*; Futamata's position.
  - **66:** when in set 1 the collision happens; Nakashima's set 1 ace off Ennoshita; whether Daichi returns; set 3's last point.
  - **67 to 69:** Kyoutani's entry point; Yamaguchi's set 2 run and its end; Kunimi's late entry; Oikawa's off-court set; the last rally; Seijoh's coach's line.
  - **70 to 73:** Tsukishima's injury (set and score); Suga's double switch (set); Yamaguchi's serve in the final (set); Semi's pinch serves; Goshiki's net touch; the last rally and point; Akiteru and Saeko in the stands.
  - **74:** canon's camp invitations and when they're announced; who attends the Miyagi 1st-year camp.
  ```
  Pattern: P21
  Status: applied (Dec 12)
- R059 | Dead weight | Low
  File: planning/arc4/10_structure.md, header: "Chapter numbers in this file were updated to the new numbering on Nov 14"
  Conflicts with: `planning/revision/CHAPTER_MAP.md`: "`planning/arc4/10_structure.md`... use the Dec 11 numbers", and section 1 of the same file: "Renumbered Dec 11".
  Current: Dec 11 (once R018 and R020 are applied).
  Old: Chapter numbers in this file were updated to the new numbering on Nov 14 (see planning/revision/CHAPTER_MAP.md).
  New: Chapter numbers in this file use the current (Dec 11) numbering (see planning/revision/CHAPTER_MAP.md).
  Pattern: P21
  Status: applied (Dec 12)
- R060 | Dead weight | Low
  File: planning/arc4/10_structure.md, "12. Continuity notes for the writers", "Already fixed in the text"
  Conflicts with: Dec 11 numbering and the current ch 52. The weight room is under the old gym in ch 45, 51 and 52 (Nov 14's 49 and 50), the arc3.md line numbers have moved, and ch 52's ledger now reads "*Eyes: 3. 1 by itself. 2 on purpose. Didn't hurt.*"
  Current: the chapters.
  Old: the weight room is "under the old gym" in ch 45 (lines 3169, 3415), 49 and 50; Mio's ledger in ch 52 reads *Eyes: 3. 1 by itself. 2 asked.*
  New: the weight room is "under the old gym" in ch 45, 51 and 52; Mio's ledger in ch 52 reads *Eyes: 3. 1 by itself. 2 on purpose. Didn't hurt.*
  Pattern: P21
  Status: applied (Dec 12)
- R061 | Dead weight | Medium
  File: planning/arc4/10_structure.md, header banners, first line after them: "**Dates moved Dec 10:**"
  Conflicts with: Ganesh's Dec 12 decisions (design.md Decisions log), which reach the `planning/arc4/` files only in two places (BRIEF.md's "Sho never sets" line and 08_continuity's Akaashi row): 8 analyst years, Satoshi 198 cm and about 330 reach, gym memories in Sendai, no near-truths, ch 51's match point now Tanaka's, the eye in most Arc 4 matches (Q1), and the substitution guidance. Section 5's intro still says "~1 per match, often 0".
  Dates: banners Nov 22, Dec 4, Dec 10; decisions Dec 12.
  Current: Dec 12. The Dec 4 and Dec 10 banners show the house way to retire parts of a report without rewriting it; a Dec 12 banner is the cheap guard until the Arc 4 pass.
  Old: **Dates moved Dec 10:**
  New:
  ```
  > **Overridden in part (Ganesh, Dec 12).** Sho never sets, in any game. Satoshi was an analyst for 8 years, stood 198 cm and peaked at about 330 cm reach. Osaka is his home; every gym memory (the 22-22 match, the setter calling *Matsumoto!*, floor wax) is in Sendai. Nobody suspects Sho's other life, ever. At ch 51's match point Sho's back-row run is a decoy and Kageyama sets Tanaka, whom Konoha digs. The eye comes in most Arc 4 matches and wins small things, and the five-set final keeps the stamina fade. Every Sho sub has a reason on the page, some matches have none, and he never comes on for Daichi or Kageyama. Details: `planning/reviews/eye_and_sho/design.md` ("Future (after Arc 3)" and the Decisions log).

  **Dates moved Dec 10:**
  ```
  Note: the same banner belongs at the top of `planning/arc4/01` to `09` and BRIEF.md (BRIEF already has the sets line). It records decisions; it changes no plot.
  Pattern: P19
  Status: applied (Dec 12)

## planning/arc4/BRIEF.md

- R062 | Dead weight | Medium
  File: planning/arc4/BRIEF.md, banner "Old chapter numbers": "means today's ch 50... means today's ch 30"
  Conflicts with: `planning/revision/CHAPTER_MAP.md` (Dec 11): old 45 is today's ch 52 and old 25 is today's ch 32. The banner was written in Nov 14 numbers and never moved. The brief also mixes numberings: "Mio named the eye "Observation Haki" (from One Piece; ch 50, Dec 10)" is a Nov 14 number (today's ch 52), not an old one.
  Dates: banner after Nov 14; renumbering Dec 11.
  Current: CHAPTER_MAP. The banner exists to translate numbers, and it translates them wrong.
  Old: > **Old chapter numbers.** This brief was written before the Nov 14 renumbering, so every chapter number in it is OLD (for example "Ch 45 is the end of Arc 3" means today's ch 50, and "Oikawa (ch 25)" means today's ch 30). Read them through `planning/revision/CHAPTER_MAP.md`.
  New: > **Old chapter numbers.** This brief was written before the Nov 14 and Dec 11 renumberings, so its chapter numbers are OLD (for example "Ch 45 is the end of Arc 3" means today's ch 52, and "Oikawa (ch 25)" means today's ch 32). One is a Nov 14 number: "ch 50" for Mio naming the eye is today's ch 52. Read them through `planning/revision/CHAPTER_MAP.md`.
  Pattern: P21
  Status: applied (Dec 12)
- R063 | Stale decision | Low
  File: planning/arc4/BRIEF.md, "Premise in brief": "9 years a V.League video analyst"
  Conflicts with: design.md Decisions log 28 (Dec 12): eight years.
  Current: eight.
  Old: 9 years a V.League video analyst
  New: 8 years a V.League video analyst
  Pattern: P19
  Status: applied (Dec 12)

## planning/automation/PUBLISHING.md

- R064 | Dead weight | Low
  File: planning/automation/PUBLISHING.md, header, Written Dec 4, 2026. Ganesh's plan: each chapter goes on Webnovel as Part 1 and Part 2
  Conflicts with: planning/publishing/tools/webnovel_map.tsv (99 Webnovel files, 001 to 099, with anchors and endings) and CLAUDE.md, Book and Webnovel stay in step (Ganesh, Dec 12).
  Dates: Dec 4; Dec 12.
  Current: webnovel_map.tsv and webnovel.py. "50 chapters = 100 releases" and the SPLITS.md workflow are superseded; SPLITS.md has rows for nine chapters.
  Old: Written Dec 4, 2026. Ganesh's plan: each chapter goes on Webnovel as Part 1 and Part 2 (50 chapters = 100 releases); paying Patreon members read ahead.
  New: Superseded (Dec 12): the Webnovel split now lives in planning/publishing/tools/webnovel_map.tsv and webnovel.py, and SPLITS.md is history. Written Dec 4, 2026. Ganesh's plan then: each chapter goes on Webnovel as Part 1 and Part 2; paying Patreon members read ahead.
  Status: applied (Dec 12)

## planning/automation/RUN.md

- R065 | Dead weight | Low
  File: planning/automation/RUN.md, header, Written Dec 4, 2026 for the `/goal` and `/loop` prompts in this folder.
  Conflicts with: handofff.md, Status: "Next (editorial pass): **done.**"; planning/automation/GOAL_PROMPT.md sets "chapter_approval is batch for this run" while STATE.md says "chapter_approval: per-chapter" (Dec 4 08:02).
  Dates: Dec 4; done Dec 10.
  Current: handofff.md. The file says it "wins" over older files on scope, path limits and approval mode, which is a live override for a finished run.
  Old: Written Dec 4, 2026 for the `/goal` and `/loop` prompts in this folder.
  New: FINISHED (Dec 10): this run is over and no longer overrides any file. Kept for reference, with GOAL_PROMPT.md and HOOKS.md. Written Dec 4, 2026 for the `/goal` and `/loop` prompts in this folder.
  Status: applied (Dec 12)

## planning/editorial/HANDOFF_NOTES_THREAD.md

- R066 | Contradiction | Low
  File: planning/editorial/HANDOFF_NOTES_THREAD.md, The old editorial-pass drafts (ch 16 to 51): stale, not committed, - Ch 52's light pass was never started.
  Conflicts with: handofff.md, Status: "Next (editorial pass): **done.** Ch 1 to 52 are in the book. Dec 10: the **medium pass on Arc 3 (ch 37 to 51)** is finished and pushed"; STATE.md rows all done.
  Dates: Dec 10, 07:30 UTC; Dec 10 later.
  Current: handofff.md. The file says "Read this before anything else" and is a morning snapshot that the same day overtook.
  Old: - Ch 52's light pass was never started. Ganesh paused the pass ("Stop for now", Dec 5) and moved to his own line notes.
  New: - Ch 52's light pass was never started. Ganesh paused the pass ("Stop for now", Dec 5) and moved to his own line notes. (Later on Dec 10 the pass was closed: handofff.md "Next (editorial pass): done". This file is a snapshot of Dec 10 morning.)
  Status: applied (Dec 12)

## planning/editorial/STATE.md

- R067 | Stale decision | Low
  File: planning/editorial/STATE.md, Flags, 3. **Chapter 15 (Suga POV) is on hold.**
  Conflicts with: handofff.md, Status: ch 15 "stays in Sho's POV, Ganesh took the recommended option" (Dec 4).
  Dates: Nov 23; Dec 4.
  Current: Dec 4.
  Old: 3. **Chapter 15 (Suga POV) is on hold.**
  New: 3. **Chapter 15 (settled Dec 4: stays in Sho's POV).**
  Status: applied (Dec 12)

## planning/future/LONG_TERM_DIRECTION.md

- R068 | Plan vs long-term direction | Medium
  File: planning/future/LONG_TERM_DIRECTION.md, "Status" line at the top
  Conflicts with: design.md "Future (after Arc 3)" and Decisions log 12, 14 to 18, 20 to 22 (Dec 12): Asahi stays the ace at first-year nationals; the eye fully awakens at Inarizaki with stamina its only cost; the quarterfinal without Hinata is the team's win; Washijo's camp, program and "monster of an ace" second year. None of this is in the long-term file, which the bible ("See `planning/future/LONG_TERM_DIRECTION.md`") and the Arc 3 banners point to as the place "later years are". design.md itself notes the one tension: "A monster ace still has to lose those two believably".
  Dates: Dec 10 vs Dec 12.
  Current: both stand; the long-term file just doesn't know about the newer one.
  Old: Status: **filed, not developed.** Ganesh (Dec 10): "the given below will be developed way later : but i need you to file it in". Don't build lore, outlines or chapters from this file until Ganesh starts that work. When that work starts, settle the open items in section C with him first.
  New:
  ```
  Status: **filed, not developed.** Ganesh (Dec 10): "the given below will be developed way later : but i need you to file it in". Don't build lore, outlines or chapters from this file until Ganesh starts that work. When that work starts, settle the open items in section C with him first.

  **Dec 12:** Ganesh made more future decisions in the eye and Sho review: Asahi stays the ace at first-year nationals and Sho comes on only where a match needs him; the eye fully awakens at Inarizaki, and stamina is its only cost; the quarterfinal without Hinata is won as a team, with Sho one of them; Washijo invites Sho to the Miyagi first-year camp and gives him a strength program, so Sho is a monster of an ace in his second year. They are in `planning/reviews/eye_and_sho/design.md` ("Future (after Arc 3)" and the Decisions log). Read them with this file; where they touch section C, the Dec 12 words are newer.
  ```
  Pattern: P19
  Status: applied (Dec 12)
- R069 | Stale decision | Low
  File: planning/future/LONG_TERM_DIRECTION.md, "C. Conflicts with the old plans", item 7 (Hinata's fever): "Karasuno win narrowly without him, with Sho on court."
  Conflicts with: design.md Decisions log 18 (Dec 12): "They get through it as a team... with Sho one of them, never carrying them alone", and its note that this wording "should read as the team's win, not Sho's".
  Dates: Dec 10 vs Dec 12.
  Current: Dec 12. Ganesh's own quote above it stays; only the plain-terms summary changes.
  Old: The fever stays in the Kamomedai quarterfinal as in canon, Hinata is taken off, and Karasuno win narrowly without him, with Sho on court.
  New: The fever stays in the Kamomedai quarterfinal as in canon, Hinata is taken off, and Karasuno win narrowly without him, as a team (Tsukishima, Noya, Tanaka, Asahi and the rest, with Sho one of them; Ganesh, Dec 12).
  Status: applied (Dec 12)

## planning/future/PENDING_PASSES.md

- R070 | Stale decision | Medium
  File: planning/future/PENDING_PASSES.md, "Status" line at the top: "**logged, not started.** Do not start either pass..."
  Conflicts with: design.md (Dec 12): both passes were designed, decided question by question, and applied to ch 1 to 52 the same day (Decisions log 1 to 29; ch 42, 51 and 52 already carry its fixes).
  Dates: Dec 11 vs Dec 12.
  Current: Dec 12. A thread that opens this file is told not to start work that is finished, and is sent to a brief whose open items (the nosebleed, the name, near-truths) are now decided elsewhere.
  Old: Status: **logged, not started.** Do not start either pass until Ganesh or the coordinator says so. Nothing here changes any chapter yet. More items get appended below as they come up.
  New: Status: **both passes run, Dec 12.** Ganesh ran the eye pass and the Sho depth pass together on Dec 12, and the fixes are applied to ch 1 to 52. Every decision is in `planning/reviews/eye_and_sho/design.md` (see its Decisions log); read that first. The notes below are the brief and the reader evidence those decisions answered. More items get appended below as they come up.
  Status: applied (Dec 12)
- R071 | Dead weight | Low
  File: planning/future/PENDING_PASSES.md, "Final notes (Dec 12...)": "plus Mio's ch 50 line"
  Conflicts with: the file's own numbering (book chapter numbers, Dec 11) and ch 52, where Mio names it ("Like Observation Haki," said Mio).
  Current: ch 52.
  Old: plus Mio's ch 50 line
  New: plus Mio's ch 52 line
  Pattern: P21
  Status: applied (Dec 12)

## planning/reviews/eye_and_sho/README.md

- R072 | Stale decision | Low
  File: planning/reviews/eye_and_sho/README.md, header, Report only. Nothing in the chapters, the bible or any other file has been changed.
  Conflicts with: story bible.md now carries the Dec 12 answers (hard rules 3 and 4, "The eye: how it grows", ch 44 "Kuroo's hands", ch 51 "Kageyama sets Tanaka (Dec 12)"); ch 51:190 has Tanaka hit the last ball.
  Dates: Dec 12 (both).
  Current: the bible and chapters. A reader trusting the README would treat applied fixes as still open.
  Old: Report only. Nothing in the chapters, the bible or any other file has been changed. Every finding here waits for Ganesh.
  New: Written as a report only. Ganesh answered on Dec 12 (design.md), and his answers have since gone into the bible and the chapters; TRACKER.md is the place to check what is applied.
  Status: applied (Dec 12)

## planning/reviews/eye_and_sho/design.md

- R073 | Contradiction | Medium
  File: planning/reviews/eye_and_sho/design.md, "D11. What Arc 4 needs from ch 1 to 52": "Fix 07_training.md, which cites "You're thinner" as ch 45; it is ch 52."
  Conflicts with: `planning/revision/CHAPTER_MAP.md`: `planning/arc4/07_training.md` keeps the OLD numbers, and old ch 45 is today's ch 52. "ch 45" there is already right.
  Dates: CHAPTER_MAP Dec 11; design.md Dec 12.
  Current: CHAPTER_MAP. Applying D11 as worded would put one current number inside a file of old ones and make it wrong for anyone reading it through the map.
  Old: - **Reach, height, weight:** set up in ch 52. Fix 07_training.md, which cites "You're thinner" as ch 45; it is ch 52.
  New: - **Reach, height, weight:** set up in ch 52. 07_training.md cites "You're thinner" as ch 45, which is right in its old numbering (today's ch 52); it needs the old-numbers banner, not a change (see CHAPTER_MAP).
  Pattern: P21
  Status: applied (Dec 12)

## planning/revision/01_audit_ch01-05.md

- R074 | Stale decision | Low
  File: planning/revision/01_audit_ch01-05.md, title, # 01: Audit of ch 1 to 5 (arc1.md)
  Conflicts with: NEW_CHAT_PROMPT.md, Read before you touch anything: "**They use the OLD chapter numbers; read them through CHAPTER_MAP.md.**"
  Dates: Nov 13 reports; banners Dec 4 and Dec 10; Dec 12 decisions.
  Current: All ten reports and BRIEF.md carry dated override banners (eye Dec 4; cards Nov 22 and Dec 10), but no banner says the numbers are old, and none points to the Dec 12 decisions (no near-truths, Sho never sets, the sub rules). The same banner line belongs under the title of 02 to 10 and BRIEF.md.
  Old: # 01: Audit of ch 1 to 5 (arc1.md)
  New:
  ```
  # 01: Audit of ch 1 to 5 (arc1.md)

  > **Old chapter numbers.** This report uses the numbering before Nov 13: read every chapter number through `planning/revision/CHAPTER_MAP.md` (column "Dec 11 (current)"). Ganesh's Dec 12 decisions in `planning/reviews/eye_and_sho/design.md` also override it.
  ```
  Status: applied (Dec 12)

## .claude/loop.md

- R075 | Dead weight | Medium
  File: .claude/loop.md, first line, Second Serve editorial run: do exactly 1 chapter, then schedule the next iteration.
  Conflicts with: handofff.md, Status: "Next (editorial pass): **done.**"
  Dates: Dec 4; done Dec 10.
  Current: handofff.md. A bare /loop still starts a maker, a checker, commits and pushes on the next STATE.md row, and STATE.md's header still says "Last updated: Dec 4".
  Old: Second Serve editorial run: do exactly 1 chapter, then schedule the next iteration.
  New: FINISHED (Dec 10): the editorial run is over (handofff.md, "Next (editorial pass): done"). Do not run this loop unless Ganesh starts a new pass. Second Serve editorial run: do exactly 1 chapter, then schedule the next iteration.
  Status: applied (Dec 12)

## .claude/skills/editorial-review/SKILL.md

- R076 | Stale decision | High
  File: .claude/skills/editorial-review/SKILL.md, checklist, 7h. **Long-term plan (Ganesh, Dec 10).**
  Conflicts with: design.md (Dec 12) rules as in R004; NEW_CHAT_PROMPT.md, Rule changes (Dec 4): every new rule goes into "the `editorial-review` and `editorial-loop` skills".
  Dates: Dec 10; Dec 12.
  Current: Dec 12. This is the checker every revision passes through; without the item, a chapter that has Sho set, sub for Daichi or drop a near-truth gets an APPROVE. The checklist also has no check on volume or catchphrases (see P02, P20).
  Old: 7h. **Long-term plan (Ganesh, Dec 10).** Flag anything that contradicts `planning/future/LONG_TERM_DIRECTION.md` (for example a line that assumes Karasuno lose early at nationals).
  New:
  ```
  7h. **Long-term plan (Ganesh, Dec 10).** Flag anything that contradicts `planning/future/LONG_TERM_DIRECTION.md` (for example a line that assumes Karasuno lose early at nationals).
  7j. **Sho on the team and the eye (Ganesh, Dec 12).** Flag any beat where Sho sets; where he subs for Daichi or Kageyama, or subs with no reason on the page; where a line hints that someone suspects the other life, or Sho says the truth as a joke; where the eye is free, works like a superpower, or is called "Observation Haki" outside ch 5 and ch 52.
  7k. **Volume and refrains.** Quote every all-caps line and any shout or catchphrase that comes back in the chapter or from an earlier one. Keep the one shout a scene needs; flag the rest.
  ```
  Pattern: P01
  Status: applied (Dec 12)

## arc1.md, Continuity blocks

- R077 | Continuity block wrong | Medium
  File: arc1.md, Continuity (ch 2), "- Ace line: the 1 heavy hit off the back wall, and Tanaka's "Again. Me.""
  Conflicts with: ch 2: "Sugawara-san," Tanaka said, already walking to the line. "Set me one."
  Dates: block line dates from the Nov revision of ch 2 (a30c6b1); the prose has no "Again. Me." anywhere in ch 1 to 52
  Current: The chapter. Tanaka's answer to the back-wall hit is "Set me one." and the block quotes a line that is not on the page.
  Old: - Ace line: the 1 heavy hit off the back wall, and Tanaka's "Again. Me."
  New: - Ace line: the 1 heavy hit off the back wall, and Tanaka's answer to it, "Sugawara-san. Set me one."
  Status: applied (Dec 12)
- R078 | Continuity block wrong | Low
  File: arc1.md, Continuity (ch 2), "the lowest of Sho's, *Sho 4*, at hip height (ch 52)"
  Conflicts with: ch 2: The lowest of his was at about the height of his hip. *Sho four.* / ch 52: with *Sho 4* beside it in faded pencil
  Dates: ch 2 changed by the numbers-as-words pass (a5eb470, "Ch 1 to 6: numbers as words except where a digit is natural"); ch 52 and both blocks still say *Sho 4*
  Current: Neither as it stands: the block quotes the pencil mark as *Sho 4*, ch 2 now reads *Sho four.*, ch 52 reads *Sho 4*. A pencil label on a door frame is a place "where a digit is natural", so ch 52 and the block look right and ch 2 should go back to the digit (Question for Ganesh if he prefers the word).
  Old: the lowest of Sho's, *Sho 4*, at hip height (ch 52)
  New: the lowest of Sho's, *Sho 4*, at hip height (ch 52; ch 2's prose reads *Sho four.* since the numbers pass, so the two disagree: put ch 2 back to the digit, a pencil label where a digit is natural)
  Status: changed (Ganesh call 42: ch 2 now reads *Sho 4.*) (Dec 12)
- R079 | Continuity block wrong | Medium
  File: arc1.md, Continuity (ch 3), "- Ace line: Tanaka's wrist turn, and the 3rd ball landing cross."
  Conflicts with: ch 3: The sixth went across the court flat and fast, and hit the floor just inside the far sideline (and the same block, a few bullets up: "Sho's 6th lands cross inside the far sideline (Dec 12: the 2nd to 5th miss)")
  Dates: Dec 12 note on the lesson bullet; the Ace line was not updated
  Current: The chapter and the block's own Dec 12 lesson bullet: it is the sixth ball.
  Old: - Ace line: Tanaka's wrist turn, and the 3rd ball landing cross.
  New: - Ace line: Tanaka's wrist turn, and the 6th ball landing cross.
  Status: applied (Dec 12)
- R080 | Continuity block wrong | Low
  File: arc1.md, Continuity (ch 5), "Sho's receive cost 4 points in set 1 (ch 4: 0-2, 0-3, the 10-10 ace; ch 5: 23-22)."
  Conflicts with: ch 4: The third came to the corner as well, and Sho was there in time, and his arms were flat, and it still went off them into the net. 0-4. / ch 4: Sho got it up this time, high and short, nowhere near Yamaguchi, and Tsukishima had to run under it and send it back as a free ball, and Tanaka hit the free ball off Yamaguchi's arm. 0-3.
  Dates: none
  Current: The chapter. 0-4 is a plain receive error the list leaves out, and at 0-3 Sho got the ball up and the rally went on. With 0-4 in and 0-3 out, the count is still Sho's "Four" (ch 6).
  Old: Sho's receive cost 4 points in set 1 (ch 4: 0-2, 0-3, the 10-10 ace; ch 5: 23-22).
  New: Sho's receive cost 4 points in set 1 (ch 4: 0-2, 0-4, the 10-10 ace; ch 5: 23-22; at 0-3 he got it up and Tanaka hit the free ball).
  Status: applied (Dec 12)
- R081 | Continuity block wrong | Low
  File: arc1.md, Continuity (ch 6), ""21 to 25." "That's four. More than two.""
  Conflicts with: ch 6: "21 to 25. In the second set. We lost the first one too." / "Mm. Four points." His father thought about it. "You only need to win by two."
  Dates: none
  Current: The chapter. The block quotes Dad's line in an older wording.
  Old: "21 to 25." "That's four. More than two."
  New: "21 to 25. In the second set. We lost the first one too." "Mm. Four points." "You only need to win by two."
  Status: applied (Dec 12)
- R082 | Continuity block wrong | Low
  File: arc1.md, Continuity (ch 6), "Sho asks it and gets nothing (a3: "begged it to come, and it never had")."
  Conflicts with: arc3.md (ch 37 to 52): the line "begged it to come, and it never had" does not appear in any chapter, 1 to 52; ch 6 itself: He stood there with his weight on the balls of his feet and his whole head turned toward Hinata, and asked.
  Dates: the cross-reference was written Dec 4 (ee55399); no later chapter has the line
  Current: The chapters. The cross-reference points at a line that is not in arc3 (or anywhere), so an editor protecting it would look for nothing.
  Old: Sho asks it and gets nothing (a3: "begged it to come, and it never had").
  New: Sho asks it and gets nothing (no later chapter quotes this moment).
  Status: applied (Dec 12)
- R083 | Dead weight | Low
  File: arc1.md, Continuity (ch 6), "(日名田), crossed out, then kana (a3:5704)."
  Conflicts with: arc3.md line 5704 now reads "*183. Aug.*" (ch 52's door-frame mark); the 日名田 notebook line appears only in ch 6: wrote it in the wrong characters, 日名田, because he'd only ever heard it shouted
  Dates: raw line number from before the arc3 edits; no date
  Current: The chapters. A raw line number in another arc file goes stale with every edit, and this one now points at an unrelated line.
  Old: (日名田), crossed out, then kana (a3:5704).
  New: (日名田), crossed out, then kana.
  Status: applied (Dec 12)
- R084 | Dead weight | Medium
  File: arc1.md, Continuity (ch 6), "- Next: Ch 8, Sakanoshita and the Seijoh practice match (Sho starts in Ennoshita's spot, on the wing). Before ch 8: freeze the chapter map and split old ch 7 per Option B."
  Conflicts with: ch 7: ## Chapter 7: The sixth spot (Ennoshita); ch 7's block: "Placement: between ch 6 "Jackets" and ch 8 "Blue castle"", and ch 8's block: "Old ch 7's 1st half" (the split is done)
  Dates: Nov 14 Option B split, done; ch 7 is a POV chapter since the Dec 11 renumbering (a90f1cc)
  Current: The chapters. The next chapter is ch 7, and the split and map freeze this bullet asks for were done long ago.
  Old: - Next: Ch 8, Sakanoshita and the Seijoh practice match (Sho starts in Ennoshita's spot, on the wing). Before ch 8: freeze the chapter map and split old ch 7 per Option B.
  New: - Next: Ch 7 "The sixth spot" (Ennoshita POV, Sunday and Monday), then ch 8, Sakanoshita and the Seijoh practice match (Sho starts in Ennoshita's spot, on the wing). The Option B split and the chapter map are done.
  Status: applied (Dec 12)
- R085 | Dead weight | Low
  File: arc1.md, Continuity (ch 7), "- Ch 2 (line 610): "The second years who lived far out came only after school.""
  Conflicts with: arc1.md line 610 now reads "Morning practice was stretching, then passing in pairs, then the bell."; the quoted line is at 612: The second years who lived far out came only after school
  Dates: none
  Current: The chapter text. Raw arc1 line numbers drift with every edit; the quote alone finds the line.
  Old: - Ch 2 (line 610): "The second years who lived far out came only after school."
  New: - Ch 2: "The second years who lived far out came only after school."
  Status: applied (Dec 12)
- R086 | Dead weight | Low
  File: arc1.md, Continuity (ch 7), "also seen on Sho's first day "when he came down wrong after a spike and the ball landed on his head" (ch 2, line 792)."
  Conflicts with: arc1.md line 792 now reads "Tanaka fell over laughing."; the knee line is at 794: Sho's left hand was on his left knee before he'd straightened up.
  Dates: none
  Current: The chapter text, as above.
  Old: also seen on Sho's first day "when he came down wrong after a spike and the ball landed on his head" (ch 2, line 792).
  New: also seen on Sho's first day "when he came down wrong after a spike and the ball landed on his head" (ch 2: "Sho's left hand was on his left knee before he'd straightened up.").
  Status: applied (Dec 12)
- R087 | Continuity block wrong | Low
  File: arc1.md, Continuity (ch 8), "Play like you did when you told me it was four." (ch 6)."
  Conflicts with: ch 8: "Play like you did when you told me your receive cost us four points."
  Dates: none
  Current: The chapter. The block quotes the older, shorter wording.
  Old: Play like you did when you told me it was four." (ch 6).
  New: Play like you did when you told me your receive cost us four points." (ch 6).
  Status: applied (Dec 12)
- R088 | Continuity block wrong | Medium
  File: arc1.md, Continuity (ch 8), "(numbers come at Golden Week, ch 16/16; ch 10: his jacket has no number)"
  Conflicts with: ch 16: "Not yet. They hand out the jerseys the morning of the match." / ch 17: Kiyoko brought the jerseys after breakfast, folded and clean, smelling of laundry soap.
  Dates: the Dec 11 renumbering (a90f1cc, "Number every POV piece as a chapter") turned the old "ch 15/16" into "ch 16/16"
  Current: The chapters: the jerseys come in ch 17. "16/16" is a renumbering slip.
  Old: (numbers come at Golden Week, ch 16/16; ch 10: his jacket has no number)
  New: (numbers come at Golden Week: ch 16, "Not yet"; ch 17, Kiyoko hands out the jerseys; ch 10: his jacket has no number)
  Status: applied (Dec 12)
- R089 | Continuity block wrong | Low
  File: arc1.md, Continuity (ch 9), "(*Stealing is learning.*)"
  Conflicts with: ch 9: *I'm copying a first year,* he thought, and almost laughed.
  Dates: removed by the ch 9 reader fixes (607454e: "unplaceable 'stealing is learning' callback")
  Current: The chapter. The thought was cut and replaced; the block still quotes the old one.
  Old: (*Stealing is learning.*)
  New: (*I'm copying a first year.*)
  Status: applied (Dec 12)
- R090 | Continuity block wrong | Medium
  File: arc1.md, Continuity (ch 10), "(ch 16/16 tell the rest)"
  Conflicts with: ch 17: "It's fine," said Ennoshita. He was smoothing out a sheet. He said it very easily. "Really. I ran away once (ch 7's block: "reason and story told aloud only in ch 17")
  Dates: Dec 11 renumbering (a90f1cc) turned the old "ch 15/16" into "ch 16/16"
  Current: The chapters: Ennoshita tells the rest in ch 17.
  Old: (ch 16/16 tell the rest)
  New: (ch 17 tells the rest)
  Status: applied (Dec 12)
- R091 | Continuity block wrong | Low
  File: arc1.md, Continuity (ch 12), "Ukai sweeps the coins, gives him both: "Next." Sho: "I'll bring it tomorrow."**"
  Conflicts with: ch 12: "Sir, that's 40..." / "Next," said the man, and looked past him at Tanaka.
  Dates: none
  Current: The chapter. Sho never says "I'll bring it tomorrow."; he starts to say he is 40 short and Ukai cuts him off.
  Old: Ukai sweeps the coins, gives him both: "Next." Sho: "I'll bring it tomorrow."**
  New: Ukai sweeps the coins, gives him both. Sho: "Sir, that's 40..." Ukai: "Next."**
  Status: applied (Dec 12)
- R092 | Dead weight | Low
  File: arc1.md, Continuity (ch 12), "- **For ch 13 (must change):**"
  Conflicts with: ch 13: "You owe me 40 yen," he said, going past. / Part of me was relieved.; no "Shop-niisan" or "stalker" in ch 13
  Dates: Nov 22 to-do; ch 13 was revised after it; ch 11's block marks its own to-do "(done)", this one has no mark
  Current: The chapter. Every item on the list is now on the page, so the bullet reads as open work that is already done.
  Old: - **For ch 13 (must change):**
  New: - **For ch 13 (must change; all done in ch 13 as now written):**
  Status: applied (Dec 12)
- R093 | Continuity block wrong | Low
  File: arc1.md, Continuity (ch 13), "Suga to Sho: "You noticed, didn't you. Wednesday. The third high one. When I held it.""
  Conflicts with: ch 13: "You noticed, didn't you," Sugawara said quietly. "On Wednesday. The third high set I gave you. My hands held on to it." (ch 14's block also says ch 14 "pays off ch 13's "My hands held on to it."")
  Dates: Dec 4 plain English sweep changed the line
  Current: The chapter.
  Old: Suga to Sho: "You noticed, didn't you. Wednesday. The third high one. When I held it."
  New: Suga to Sho: "You noticed, didn't you. On Wednesday. The third high set I gave you. My hands held on to it."
  Status: applied (Dec 12)
- R094 | Continuity block wrong | Low
  File: arc1.md, Continuity (ch 13), ""Hinata. Hopeless. Fast, though. Put down fast.""
  Conflicts with: ch 13: "The small one. Hinata. Hopeless. But he's fast. Write that down."
  Dates: none
  Current: The chapter.
  Old: "Hinata. Hopeless. Fast, though. Put down fast."
  New: "The small one. Hinata. Hopeless. But he's fast. Write that down."
  Status: applied (Dec 12)
- R095 | Dead weight | Low
  File: arc1.md, Continuity (ch 14), "- **For ch 15 (Suga POV, must change):**"
  Conflicts with: ch 15: "KEEP SETTING HIM! UNTIL IT GOES THROUGH!"; ch 15's block, Dec 4: "Breakthrough score 7-8", "the old stairwell line is gone", "the third "staring at his own hand" dropped"
  Dates: Dec 4 editorial pass of ch 15 did every item
  Current: The chapter and ch 15's own block: the list is done, but nothing here says so.
  Old: - **For ch 15 (Suga POV, must change):**
  New: - **For ch 15 (Suga POV, must change; all done in the Dec 4 pass, see ch 15's block):**
  Status: applied (Dec 12)
- R096 | Continuity block wrong | Low
  File: arc1.md, Continuity (ch 15), "- Next: Ch 16, Golden Week training camp, Hinata gets #10, stories of Ikkei's old training; first status card rank-up."
  Conflicts with: ch 17: "Hinata. 10." / ch 17: "Then, last year, the old Coach Ukai came back. Our coach's grandfather.; ch 16 is "Rice cooker" (the camp's first days, the payphone)
  Dates: Dec 11 renumbering split the old camp chapter into ch 16 and ch 17
  Current: The chapters: #10 and the old Coach Ukai story are in ch 17.
  Old: - Next: Ch 16, Golden Week training camp, Hinata gets #10, stories of Ikkei's old training; first status card rank-up.
  New: - Next: Ch 16, Golden Week training camp (the rice cooker, the payphone); ch 17 has the jerseys (Hinata gets #10) and Ennoshita's story of old Coach Ukai's return; first status card rank-up.
  Note: Keeps "first status card rank-up" so the stale-flag bullet just above it still points at something.
  Status: applied (Dec 12)
- R097 | Dead weight | Medium
  File: arc1.md, Continuity (ch 16), "**Continuity (ch 16, 1st half)** /  / - Split Nov 14 (Option B) from old ch 13; this half gets its full Continuity block when it is rebuilt. Facts for this stretch are in the 2nd half's old block below."
  Conflicts with: ch 16 is a whole chapter ("## Chapter 16: Rice cooker") and the next block is ch 17's, which still carries ch 16's facts: "Mio moved the fridge calendar magnet", "Daichi confiscated Sho's alarm", "Lights-out: "The rice cooker. We have unfinished business."", "Asahi made a 2nd pot of rice", "Ukai pulled Sho 1 rep early ("Water.")"; ch 17's prose has none of these (the magnet and payphone are "Oh, and," she said. "Mio moved the magnet." in ch 16)
  Dates: split Nov 14; Dec 11 renumbering (a90f1cc) made every piece its own chapter
  Current: The chapters. There is no 2nd half of ch 16 any more; "the 2nd half's old block below" is ch 17's block, so an editor reading ch 17's block takes camp facts for ch 17 facts.
  Old:
  ```
  **Continuity (ch 16, 1st half)**

  - Split Nov 14 (Option B) from old ch 13; this half gets its full Continuity block when it is rebuilt. Facts for this stretch are in the 2nd half's old block below.
  ```
  New:
  ```
  **Continuity (ch 16)**

  - Split Nov 14 (Option B) from old ch 13; since the Dec 11 renumbering this is all of ch 16 and the old 2nd half is ch 17. Ch 17's block still carries this chapter's camp facts (the alarm, the rice cooker, lights out, Asahi's onigiri, "Water.", the payphone and the magnet); move them here when ch 16 gets its full block.
  ```
  Note: Old and New span three lines (heading, blank line, first bullet).
  Status: applied (Dec 12)
- R098 | Continuity block wrong | Medium
  File: arc1.md, Continuity (ch 17), "Ukai: the Little Giant's team never beat Nekoma; "So beat them")"
  Conflicts with: ch 49 as fixed today: Karasuno hadn't beaten Nekoma in years. Ukai had told them in May; ch 49's block (a1e6b78, Dec 12): "(Dec 12, reader B: was "the Little Giant's team never beat Nekoma", not canon)"; ch 17 still has: "They never beat Nekoma. Not once."
  Dates: ch 17 block undated (canon list from the Dec 4 pass); ch 49 fix Dec 12
  Current: The Dec 12 ch 49 fix is newer and calls the claim not canon, but ch 17's prose and this block's "Canon covered" list still give it as canon. Question for Ganesh whether ch 17's line changes to match ch 49; until then the block should not call it canon.
  Old: Ukai: the Little Giant's team never beat Nekoma; "So beat them")
  New: Ukai: Karasuno haven't beaten Nekoma in years (Dec 12: ch 49 calls "the Little Giant's team never beat Nekoma" not canon, but ch 17's prose still says it; Question for Ganesh); "So beat them")
  Status: changed (Ganesh call 41: ch 17 fixed) (Dec 12)
- R099 | Continuity block wrong | Medium
  File: arc1.md, Continuity (ch 17), "- Open contradiction, not changed here: ch 44 (arc3) says the Little Giant's team never beat Nekoma was Daichi's line, "in the club room, the morning of the 1st practice match", with Ukai answering "So beat them". This chapter gives both lines to Ukai, at the door of the camp building after breakfast. Also, canon has Kinoshita #7 and Narita #8 (bible roster); the prose hands out "Narita, 7. Kinosh..."
  Conflicts with: ch 44 has no Little Giant line at all; ch 49 now has Ukai had told them in May, the morning of the first Nekoma match, and then he'd said, *So beat them,*; ch 17 hands out Kinoshita, 7. Narita, 8.
  Dates: Dec 4 note; ch 49's block says "matching ch 17; was "Daichi... in the club room", editorial pass Dec 5"; jerseys fixed in the next bullet (Dec 4)
  Current: The chapters: both halves of this "open contradiction" are fixed, so the bullet invites a fix that is no longer needed.
  Old: - Open contradiction, not changed here: ch 44 (arc3) says the Little Giant's team never beat Nekoma was Daichi's line, "in the club room, the morning of the 1st practice match", with Ukai answering "So beat them". This chapter gives both lines to Ukai, at the door of the camp building after breakfast. Also, canon has Kinoshita #7 and Narita #8 (bible roster); the prose hands out "Narita, 7. Kinoshita, 8." Both left as written for Ganesh's call.
  New: - Resolved: ch 49 (arc3) now matches this chapter (Ukai told them in May, then said *So beat them*; editorial pass Dec 5), and the jerseys follow canon (next bullet). The open question left is whether the Little Giant line is canon (see the canon list above).
  Status: changed (Ganesh call 41: resolved) (Dec 12)
- R100 | Dead weight | High
  File: arc1.md, Continuity (ch 17), "He kept the truth (the ghost arm) to himself."
  Conflicts with: ch 16 (where this scene now is): "I watch a lot of volleyball," he said.; ch 16's block: "he keeps to himself that he knew Hinata's arm a blink early"; story bible.md, "Emperor's Eye (Elite Observational Genius): Arc 3 rules": "THE EYE IS GROUNDED (Ganesh, Dec 4, hard rule for every chapter and every file). Nobody, Sho included, sees anything that isn't there: no ghost"
  Dates: grounded-eye hard rule Dec 4; ch 16 block wording Dec 4
  Current: The grounded rule and ch 16's block. A Continuity block that calls the read "the ghost arm" describes the retired picture as fact and can steer a fix back to it.
  Old: He kept the truth (the ghost arm) to himself.
  New: He kept the truth (he knew Hinata's arm a blink early) to himself.
  Status: applied (Dec 12)
- R101 | Continuity block wrong | Low
  File: arc1.md, Continuity (ch 17), "a scanner over a barcode (ch 18 calls it back)"
  Conflicts with: ch 17: as if Sho had been mildly interesting for exactly one second and he'd already finished with him / ch 18: It was the same look as before the match. Flat, quiet, a scanner over a barcode.
  Dates: the same block's plain English sweep note (Dec 4): Kenma "had already finished with him" (was "filed him and closed the drawer"; ch 18 updated with it)
  Current: The chapter: ch 17 has no barcode image, so ch 18 now calls back a picture ch 17 never shows. The block should say so instead of quoting it as ch 17's.
  Old: a scanner over a barcode (ch 18 calls it back)
  New: and he "had already finished with him" (ch 18 still says "the same look as before the match... a scanner over a barcode", an image ch 17 no longer has)
  Status: applied (Dec 12)
- R102 | Continuity block wrong | Low
  File: arc1.md, Continuity (ch 17), "("That's 2." is a count)"
  Conflicts with: ch 17: Kenma, setter. Watches like I do. That's three, after Oikawa and Ennoshita. (same block, Dec 12 bullet; design.md D12, D017-04)
  Dates: Dec 4 note vs Dec 12 change
  Current: The Dec 12 wording. The Dec 4 note still protects the old "That's 2.".
  Old: ("That's 2." is a count)
  New: ("That's three, after Oikawa and Ennoshita." since Dec 12)
  Status: applied (Dec 12)
- R103 | Continuity block wrong | Low
  File: arc1.md, Continuity (ch 18), ""Two pictures. Both of them his.""
  Conflicts with: ch 18: Two answers. Both of them his. Both of them true a moment ago.
  Dates: changed in 7caee80 (Dec 10 merge of the Dec 5 revisions); block from Dec 4
  Current: The chapter.
  Old: "Two pictures. Both of them his."
  New: "Two answers. Both of them his."
  Status: applied (Dec 12)
- R104 | Continuity block wrong | Low
  File: arc1.md, Continuity (ch 18), "ch 45 (arc3, Ukai POV) says that in May "the kid had muttered on the bench about Nekoma's back row shifting a step every time their setter touched the ball, and Ukai had looked"; in this chapter Sho only writes it down. Ch 36 (arc2) says the "holds the ball for 1 beat" notebook line was "boxed twice"; here Sho boxes one line (the rule) and, on a fresh page, "Kenma."."
  Conflicts with: ch 45: when the kid had pointed from the bench at Nekoma's back row shifting a step every time their setter touched the ball; ch 36 has no "boxed twice": > Kenma saw the checks and set into them. He holds the ball for 1 beat to make me look.
  Dates: Dec 4 note; ch 36 and ch 45 edited since
  Current: The chapters: the ch 36 half is resolved, and the ch 45 quote is out of date (still open: ch 18 shows Sho only writing it down).
  Old: ch 45 (arc3, Ukai POV) says that in May "the kid had muttered on the bench about Nekoma's back row shifting a step every time their setter touched the ball, and Ukai had looked"; in this chapter Sho only writes it down. Ch 36 (arc2) says the "holds the ball for 1 beat" notebook line was "boxed twice"; here Sho boxes one line (the rule) and, on a fresh page, "Kenma.".
  New: ch 45 (arc3, Ukai POV) says that in May "the kid had pointed from the bench at Nekoma's back row shifting a step every time their setter touched the ball"; in this chapter Sho only writes it down (still open). Ch 36 no longer says the line was "boxed twice", so that half is resolved.
  Status: applied (Dec 12)
- R105 | Continuity block wrong | High
  File: arc1.md, Continuity (ch 19), ""Observation Haki" as written (a thought, never said aloud)"
  Conflicts with: ch 19 notebook now: > It fired once in set 2, uninvited. Showed me a cross that was right.; planning/reviews/eye_and_sho/design.md, E6 (Decided Dec 12): "Everywhere else he calls it "the eye" or "it": the ch 19 notebook (E019-04, changed even though the Continuity block protects notebook wording, with the block's quote updated)"
  Dates: Dec 4 block note; Dec 12 decision E6
  Current: The Dec 12 decision. The block still protects "Observation Haki" in the ch 19 notebook, which would steer an editor to put the name back.
  Old: "Observation Haki" as written (a thought, never said aloud)
  New: the eye called "it" (E019-04, Dec 12: "Observation Haki" is out of the notebook and stays only as ch 5's thought)
  Status: applied (Dec 12)

## arc2.md, Continuity blocks

- R106 | Continuity block wrong | Medium
  File: arc2.md, Continuity (ch 20, 1st half), "Lines later chapters call back, all on the page here: ... Asahi's "nine of stomachache" and Ennoshita's count of the hand wipes (ch 22); "That's three." (the meat-bun count from ch 15's "You owe me 2 meat buns now.")"
  Conflicts with: ch 20 has no stomachache line now; Asahi's beat is: "Y-yeah," said Asahi. "Smash." / *That was not the voice of a man about to smash anything,* Sho noted. Ch 15 has: "You owe me two meat buns now," said Sho. "That's all I've got." Ch 22 still calls back: "Asahi's stomachache about Date Tech."
  Dates: block note Dec 4; ch 20 prose as of Dec 12.
  Current: the page. The bullet says the line is "on the page here" and it isn't, so an editor protecting it would protect nothing, and ch 22's callback now points at Sho's "That was not the voice..." line.
  Old: Asahi's "nine of stomachache" and Ennoshita's count of the hand wipes (ch 22); "That's three." (the meat-bun count from ch 15's "You owe me 2 meat buns now.")
  New: Asahi's "Y-yeah. Smash." and Sho's *That was not the voice of a man about to smash anything* (ch 22's "Asahi's stomachache about Date Tech" calls back to this beat; the old "nine of stomachache" line is gone) and Ennoshita's count of the hand wipes (ch 22); "That's three." (the meat-bun count from ch 15's "You owe me two meat buns now.")
  Status: applied (Dec 12)
- R107 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 20, 1st half), "The prose now writes its counts as words (Dec 4 numbers rule): "Twenty laps.", "Two syllables of hope... nine of stomachache", "thirty times", ..."
  Conflicts with: ch 20 has no "Two syllables of hope" and no "nine of stomachache"; the Date Tech beat is "Y-yeah," said Asahi. "Smash."
  Dates: Dec 4 note.
  Current: the page.
  Old: "Two syllables of hope... nine of stomachache", 
  New: (the Asahi stomachache count is gone from the page), 
  Status: applied (Dec 12)
- R108 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 20, 1st half), "Plain English sweep (Ganesh's Dec 4 rule; report planning/editorial/changelog/plain_english_13-19.md): Tanaka's "kata" is now "like it was a secret technique"."
  Conflicts with: ch 20: "The foot thing," said Tanaka, like it was a kata. Then he frowned. Also NEW_CHAT_PROMPT.md, "Japanese words: glossary, not prose (hard, Ganesh, Dec 11)", and planning/publishing/GLOSSARY.md: "**Kata.** A set routine of moves practiced in martial arts."
  Dates: Dec 4 note; Dec 11 glossary rule.
  Current: the Dec 11 glossary rule and the page ("kata" stays, glossed in the glossary).
  Old: Plain English sweep (Ganesh's Dec 4 rule; report planning/editorial/changelog/plain_english_13-19.md): Tanaka's "kata" is now "like it was a secret technique".
  New: Plain English sweep (Ganesh's Dec 4 rule; report planning/editorial/changelog/plain_english_13-19.md): Tanaka's "kata" became "like it was a secret technique" on Dec 4, and went back to "like it was a kata" under the Dec 11 glossary rule (Kata is in planning/publishing/GLOSSARY.md).
  Pattern: P22
  Status: applied (Dec 12)
- R109 | Dead weight | Low
  File: arc2.md, Continuity (ch 20, 1st half), "Split Nov 14 (Option B) from old ch 16; this half gets its full Continuity block when it is rebuilt. Facts for this stretch are in the 2nd half's old block below."
  Conflicts with: planning/revision/CHAPTER_MAP.md (renumbered Dec 11): "the Yamaguchi piece ch 21". Since Dec 11 the block right below this one is ch 21's (Yamaguchi); the 2nd half's old block is ch 22's, which this block's own later bullets name.
  Dates: Nov 14 stub; Dec 11 renumbering.
  Current: ch 22's block holds the facts.
  Old: Split Nov 14 (Option B) from old ch 16; this half gets its full Continuity block when it is rebuilt. Facts for this stretch are in the 2nd half's old block below.
  New: Split Nov 14 (Option B) from old ch 16; this half gets its full Continuity block when it is rebuilt. Facts for this stretch are in ch 22's block (the 2nd half's old block; ch 21's Yamaguchi chapter has sat between them since Dec 11).
  Status: applied (Dec 12)
- R110 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 22, rewritten dialogue-first), Editorial pass bullet, "its quotes now follow ch 20's revised prose ("Twenty laps.", "twenty minutes", "about nine of stomachache", ..."
  Conflicts with: ch 20 has no "about nine of stomachache"; its Asahi beat is "Y-yeah," said Asahi. "Smash." and *That was not the voice of a man about to smash anything,* Sho noted.
  Dates: Dec 4 note.
  Current: the page.
  Old: "about nine of stomachache", 
  New: "That was not the voice of a man about to smash anything" (the stomachache count is gone from ch 20), 
  Status: applied (Dec 12)
- R111 | Dead weight | Medium
  File: arc2.md, Continuity (ch 23), "Toss stolen from Yamaguchi's height. Serve stays D. No status card."
  Conflicts with: CLAUDE.md: "No status cards, no stat letters, no named power stages in the prose or after chapters." and story bible "Status cards (RETIRED Nov 22)".
  Dates: letter grades retired Nov 22.
  Current: the Nov 22 rule. "Serve stays D" keeps the retired letter grade alive in a block later editors read.
  Old: Toss stolen from Yamaguchi's height. Serve stays D. No status card.
  New: Toss stolen from Yamaguchi's height. His float goes where he sends it and hardly moves; Yamaguchi's moves (Dec 12, D023-02 to D023-04). No status card.
  Status: applied (Dec 12)
- R112 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 23), Rotation bullet, "So Hinata kills the overpass at the net, Asahi's kill for 24-13 is a back-row attack ("Asahi came in from the back row, and Kageyama set him."), Tsukishima blocks the quick at 24-14, and Daichi hits from the right for 25-14."
  Conflicts with: ch 23: "Kageyama set Asahi, coming from the back row." and "their quick hitter came in and hammered it off Tsukishima's left hand. / 24-14." The 24-14 point is Tokonami's; Tsukishima's block didn't stop it. The block's own Plain English bullet already gives the new Asahi wording.
  Dates: Dec 4.
  Current: the page.
  Old: So Hinata kills the overpass at the net, Asahi's kill for 24-13 is a back-row attack ("Asahi came in from the back row, and Kageyama set him."), Tsukishima blocks the quick at 24-14, and Daichi hits from the right for 25-14.
  New: So Hinata kills the overpass at the net, Asahi's kill for 24-13 is a back-row attack ("Kageyama set Asahi, coming from the back row."), Tokonami's quick goes off Tsukishima's block for 24-14, and Daichi hits from the right for 25-14.
  Status: applied (Dec 12)
- R113 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 23), Rotation bullet, "Ch 24 to 31 use their own orders (ch 25 "Same lineup, different start"; ..."
  Conflicts with: ch 25: "Same guys, new order." He moved the magnets around. Ch 25's own block: (was "Same lineup, different start ... He moved 2 magnets ... So we shift 1 spot.").
  Dates: ch 25 changed Dec 4.
  Current: ch 25's page.
  Old: Ch 24 to 31 use their own orders (ch 25 "Same lineup, different start";
  New: Ch 24 to 31 use their own orders (ch 25 "Same guys, new order.";
  Status: applied (Dec 12)
- R114 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 23), "Plain English (Ganesh, Dec 4): "Sendai got its sunrise early in June, and the rainy season hadn't started yet.";"
  Conflicts with: ch 23: "Sendai got its sunrise early in June and its rain late, and the rainy season, the month of June rain that the weather service announces every year, hadn't been declared yet."
  Dates: Dec 4; the line changed again later (no dated note).
  Current: the page.
  Old: Plain English (Ganesh, Dec 4): "Sendai got its sunrise early in June, and the rainy season hadn't started yet.";
  New: Plain English (Ganesh, Dec 4, since reworded): "Sendai got its sunrise early in June and its rain late, and the rainy season, the month of June rain that the weather service announces every year, hadn't been declared yet.";
  Status: applied (Dec 12)
- R115 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 24), "First use in the book, explained in the scene: "OSU!" ("they shouted back, the club's all-purpose yes"); the net touch ("Touching the net was a fault")."
  Conflicts with: ch 24: "OSU!" they shouted back. (no gloss). NEW_CHAT_PROMPT.md, "Japanese words: glossary, not prose (hard, Ganesh, Dec 11)"; GLOSSARY.md: "**Osu.** A short, loud "yes" or "hello" that club members shout to coaches and seniors."
  Dates: Dec 4 note; Dec 11 glossary rule.
  Current: the Dec 11 rule and the page.
  Old: First use in the book, explained in the scene: "OSU!" ("they shouted back, the club's all-purpose yes"); the net touch ("Touching the net was a fault").
  New: First use in the book: "OSU!" (no gloss in the prose since the Dec 11 glossary rule; Osu is in planning/publishing/GLOSSARY.md); the net touch, explained in the scene ("Touching the net was a fault").
  Pattern: P22
  Status: applied (Dec 12)
- R116 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 24), "(The only firing on a blocker; kept on purpose, see the ledger, the 08 plan and ch 27's "Date Tech, once".)"
  Conflicts with: ch 27 has no such line. The count is in ch 32: "Nekoma, at the end of the camp, twice, and a sting he'd blinked away. Date Tech, once. Today." Ch 29 also counts it: "and once more against Date Tech, always on its own, never when he asked."
  Dates: none; chapter numbers changed Nov 14 and Dec 11.
  Current: ch 32 and ch 29.
  Old: kept on purpose, see the ledger, the 08 plan and ch 27's "Date Tech, once".)
  New: kept on purpose, see the ledger, the 08 plan, ch 29's "once more against Date Tech" and ch 32's "Date Tech, once.")
  Status: applied (Dec 12)
- R117 | Continuity block wrong | Medium
  File: arc2.md, Continuity (ch 25), Plain English and style bullet, "The Satoshi aside after 25-22 ("At the club I'd have clipped that rally for the Monday meeting...") cut; the manga-editor line after the hallway stays (the one Satoshi joke in the chapter)."
  Conflicts with: ch 25 has no manga-editor line, and since Dec 12 it has a Satoshi aside after the hallway: "*His foot,* thought Sho. *Match point, and Noya-senpai kept it up with his foot.* Satoshi would have cut that rally out for the Tuesday meeting and played it twice." (eye_and_sho D025-02, approved Dec 12).
  Dates: Dec 4 note; Dec 12 apply.
  Current: the Dec 12 page. As written, the block tells an editor the club-meeting aside was cut and must stay cut, so the approved D025-02 line could be taken out as a regression.
  Old: The Satoshi aside after 25-22 ("At the club I'd have clipped that rally for the Monday meeting...") cut; the manga-editor line after the hallway stays (the one Satoshi joke in the chapter).
  New: The Satoshi aside after 25-22 ("At the club I'd have clipped that rally for the Monday meeting...") was cut Dec 4; on Dec 12 (D025-02) a new one came back after the hallway, on Noya's foot save: "Satoshi would have cut that rally out for the Tuesday meeting and played it twice." It is the one Satoshi aside in the chapter (Tuesday, as in ch 28's meetings). No manga-editor line is on the page.
  Status: applied (Dec 12)
- R118 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 25), "Oikawa's "I'll show you my serve. From very close." (ch 9) is in Sho's head."
  Conflicts with: ch 10 'Grand King': "Then watch closely at the prelims, Kiyose-kun," he said. "I'll show you my serve. From very, very close." Ch 9 is 'Bottle cap' (the old Nov 14 number for this scene).
  Dates: renumbering Dec 11.
  Current: ch 10.
  Old: Oikawa's "I'll show you my serve. From very close." (ch 9) is in Sho's head.
  New: Oikawa's "I'll show you my serve. From very close." is in Sho's head (ch 10, where Oikawa said "From very, very close.").
  Status: applied (Dec 12)
- R119 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 26), "Ukai to Sho on scouting a setter: "Not at him. At them. When all of them look good, that's him.""
  Conflicts with: ch 26: Ukai looked at him sideways. "At the hitters. When all of them look good, that's him."
  Dates: none.
  Current: the page.
  Old: Ukai to Sho on scouting a setter: "Not at him. At them. When all of them look good, that's him."
  New: Ukai to Sho on scouting a setter: "At the hitters. When all of them look good, that's him."
  Status: applied (Dec 12)
- R120 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 27), "Kageyama's sets sped up to beat the read (Sho: *He's trying to beat the word*)."
  Conflicts with: ch 27: *He's trying to beat the call,* thought Sho. *If the set's fast enough, it won't matter what they heard.*
  Dates: none.
  Current: the page.
  Old: (Sho: *He's trying to beat the word*)
  New: (Sho: *He's trying to beat the call*)
  Status: applied (Dec 12)
- R121 | Dead weight | Medium
  File: arc2.md, Continuity (ch 28, 1st half), "Split Nov 14 (Option B) from old ch 22; this half gets its full Continuity block when it is rebuilt. Facts for this stretch are in the 2nd half's old block below."
  Conflicts with: ch 29's block says the set 2 score path is "in ch 28's block"; ch 28 was changed on Dec 12 (eye_and_sho D028-01 to D028-06), so the chapter has been worked on but its block is still the stub.
  Dates: Nov 14 stub; Dec 12 apply.
  Current: the chapter; until the full block is written, the stub only needs to say where its facts are.
  Old: Split Nov 14 (Option B) from old ch 22; this half gets its full Continuity block when it is rebuilt. Facts for this stretch are in the 2nd half's old block below.
  New: Split Nov 14 (Option B) from old ch 22; this half still needs its full Continuity block. Its facts sit in ch 29's block: the "Set break" bullet (Sho's notebook read, Ukai's "Not now... Keep it.", Suga's hand signals, "...Good eye."), the 8-4 timeout bullet (Oikawa's two-finger wave, Takeda and "something for later"), the score path to 17-20, and Ukai's reasons for sending Sho in for Asahi. The rotation from the start of set 2 to 17-20 is not recorded anywhere (see ch 29's block).
  Status: applied (Dec 12)
- R122 | Continuity block wrong | Medium
  File: arc2.md, Continuity (ch 29), Rotation at 17-20 bullet, "the full start and score path to 17-20 are in ch 28's block (`planning/editorial/revised/ch26_cont.md` until it is in the arc file)."
  Conflicts with: Continuity (ch 28, 1st half): "this half gets its full Continuity block when it is rebuilt. Facts for this stretch are in the 2nd half's old block below." (it points back at ch 29's block). planning/editorial/revised/ holds only ch01 to ch14; ch26_cont.md does not exist. Ch 28's page has the path: 8-4 (Seijoh timeout), 8-5, 8-6, 10-8, 10-9, 12-11, 12-12, 15-15, 17-16, 17-17, 17-18, 17-19, 17-20.
  Dates: Nov 14 stub; Dec 4 recompute.
  Current: neither; the set 2 opening path is recorded nowhere. An editor checking a set 2 score or rotation is sent in a circle.
  Old: the full start and score path to 17-20 are in ch 28's block (`planning/editorial/revised/ch26_cont.md` until it is in the arc file).
  New: the start of set 2 and its full rotation path to 17-20 are not recorded anywhere yet: ch 28's block is still the Nov 14 stub, and the file it once pointed to (planning/editorial/revised/ch26_cont.md) does not exist. The scores on ch 28's page are 8-4 (Seijoh timeout), 8-5, 8-6, 10-8, 10-9, 12-11, 12-12, 15-15, 17-16, 17-17, 17-18, 17-19, 17-20; rebuild the rotation from them before any fix touches a set 2 score.
  Status: applied (Dec 12)
- R123 | Continuity block wrong | Medium
  File: arc2.md, Continuity (ch 29), The eye bullet, "every firing in this chapter is the gym noise dropping away, everything about one player at once, and Sho knowing a blink early where the ball or set is going (the Dec 4 sweep's wording, kept)."
  Conflicts with: design.md E1 (Dec 12): "It never shows a landing spot. Where the ball goes comes from the map or from his tape memory." Ch 29 after the Dec 12 apply: "and laid it over the page he'd written at the rail. Time seemed to slow, and Sho knew what the serve would do." and "Sho put his hands over the line early and held them still" (E029-01, E029-04); E029-03 and E029-06 added the body to the Iwaizumi reads.
  Dates: Dec 4 sweep; Dec 12 eye rule and apply.
  Current: the Dec 12 rule. The block still tells editors the eye gives the place and that the Dec 4 wording was kept, which would steer a fix back to landing-spot reads.
  Old: and Sho knowing a blink early where the ball or set is going (the Dec 4 sweep's wording, kept).
  New: and a blink early what that player's body is about to do; Sho gets the place by laying that read over his rail notes and his tape memory (Dec 12, design E1; E029-01, E029-03, E029-04 and E029-06 changed the Dec 4 wording so every read names the body and none names a landing spot by itself).
  Status: applied (Dec 12)
- R124 | Dead weight | Low
  File: arc2.md, Continuity (ch 29), "- Forced fusion (bible: power ladder note)."
  Conflicts with: story bible, "The eye: how it grows": "Growth in plain terms (Nov 22 and Dec 10: the old ladder's levels, from "Full awakening (Lv1)" at Inarizaki up to "Lv4 National team", are retired):". The forced-fusion note now sits under "Meta Vision: how the map grows" as "**Forced fusion, once (ch 29, set 2 vs Seijoh).**"
  Dates: ladder retired Nov 22 and Dec 10.
  Current: the bible's current heading.
  Old: - Forced fusion (bible: power ladder note).
  New: - Forced fusion (bible: "Forced fusion, once", under "Meta Vision: how the map grows"; the old power ladder is retired).
  Status: applied (Dec 12)
- R125 | Dead weight | Low
  File: arc2.md, Continuity (ch 29), "- No status card. The fusion was a one-time spike; no rank changed."
  Conflicts with: CLAUDE.md: "No status cards, no stat letters, no named power stages in the prose or after chapters." There are no ranks to change.
  Dates: Nov 22.
  Current: the Nov 22 rule.
  Old: - No status card. The fusion was a one-time spike; no rank changed.
  New: - No status card. The fusion was a one-time spike; afterward the eye goes back to firing on its own, and the depth comes back only by the Wednesday clinic (ch 35).
  Status: applied (Dec 12)
- R126 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 29), Set break bullet, "Sho told Ukai the end blocker's late outside hand ("He waits for the look... If the hitter doesn't look, the hand stays open. The line's there.")."
  Conflicts with: ch 28: "He leaves his outside hand open by the antenna, and when the hitter looks at it, he turns it in. Asahi-san looked, and hit into the block." He turned a page back without needing to. "If the hitter doesn't look, the line's there."
  Dates: none.
  Current: the page (the block's quote is a paraphrase written as a quote).
  Old: ("He waits for the look... If the hitter doesn't look, the hand stays open. The line's there.")
  New: ("He leaves his outside hand open by the antenna, and when the hitter looks at it, he turns it in... If the hitter doesn't look, the line's there."; this beat is on ch 28's page)
  Pattern: P22
  Status: applied (Dec 12)
- R127 | Continuity block wrong | Medium
  File: arc2.md, Continuity (ch 30), Editorial pass bullet, "Tics and negative parallelisms fixed: ... "She didn't watch the ball for those. She watched him." (now "For those she only watched him."), ... "She didn't stand on her seat. She sat on it" (now "This time she sat on her seat")."
  Conflicts with: ch 30 still reads: "She didn't watch the ball for those. She watched him. Between points he blinked hard," and the seat beat is now "Mio got down off her seat and sat." (no "This time she sat on her seat"). "missed all of that" and "Sho was still in the corner ..., away from them" did land.
  Dates: Dec 4; no later note.
  Current: the page. Half of the listed fix is not on the page, so the block tells editors a negative parallelism is fixed when it is still there.
  Old: "She didn't watch the ball for those. She watched him." (now "For those she only watched him."), "The girls didn't see any of that." (now "missed all of that"), "Sho wasn't with them. He was still in the corner" (now "Sho was still in the corner ..., away from them"), "She didn't stand on her seat. She sat on it" (now "This time she sat on her seat").
  New: "The girls didn't see any of that." (now "missed all of that"), "Sho wasn't with them. He was still in the corner" (now "Sho was still in the corner ..., away from them"), "She didn't stand on her seat. She sat on it" (now "Mio got down off her seat and sat."). Not on the page: "For those she only watched him."; the prose still reads "She didn't watch the ball for those. She watched him." (open: apply the fix in the chapter or drop it).
  Status: applied (Dec 12)
- R128 | Continuity block wrong | Medium
  File: arc2.md, Continuity (ch 31), Score path bullet, "30-31 Iwaizumi cross off Tanaka's hand, 31-31 Hinata broad,"
  Conflicts with: ch 31: "Hinata sided out on the fast quick, gone before Kindaichi had left the floor. 31-31." The same block's Cultural references bullet: "Hinata's 31-31 point is the fast quick (Dec 11, reader batch 6: was the broad attack, which canon Hinata learns later)."
  Dates: Dec 11.
  Current: the page and the Dec 11 note. The score path still gives Hinata the broad attack canon holds back for later.
  Old: 30-31 Iwaizumi cross off Tanaka's hand, 31-31 Hinata broad,
  New: 30-31 Iwaizumi cross off Tanaka's hand, 31-31 Hinata fast quick,
  Status: applied (Dec 12)
- R129 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 31), Editorial pass bullet, "the broad described in the sentence ("he started on the left and ran the whole width of the net before he jumped")."
  Conflicts with: ch 31 has no broad and no such sentence: "Hinata sided out on the fast quick, gone before Kindaichi had left the floor. 31-31."
  Dates: Dec 4 fix; Dec 11 change.
  Current: the page.
  Old: the broad described in the sentence ("he started on the left and ran the whole width of the net before he jumped").
  New: the broad described in the sentence (Dec 4; gone since Dec 11, when Hinata's 31-31 point became the fast quick: "gone before Kindaichi had left the floor").
  Pattern: P22
  Status: applied (Dec 12)
- R130 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 32), Editorial pass bullet, "Kept on purpose: ... "like cards being dealt", "Sho didn't have anything to say to that, because it was.""
  Conflicts with: ch 32 has no "Sho didn't have anything to say to that" (searched the whole book).
  Dates: Dec 4; no later note.
  Current: the page.
  Old: , "Sho didn't have anything to say to that, because it was."
  New:  (the line "Sho didn't have anything to say to that, because it was." is no longer on the page)
  Pattern: P22
  Status: applied (Dec 12)
- R131 | Continuity block wrong | Medium
  File: arc2.md, Continuity (ch 33), Editorial pass bullet, ""Across town, Tanaka would be walking" is "In half an hour" (at 4:14 Tanaka isn't out yet; ch 34 has him on the step at 4:51)." and "Kept on purpose: ... "It was going off anyway.""
  Conflicts with: ch 33 still reads: "Across town, Tanaka would be walking up the path with the key on one finger. He'd unlock the door." Ch 34: "4:51. The sky over the school was the color of weak tea." Ch 33 has no "It was going off anyway."
  Dates: Dec 4; no later note.
  Current: the page. The timing slip the Dec 4 fix meant to remove (Tanaka walking up the path at 4:14 when ch 34 opens at 4:51) is still in the chapter, and the block says it's gone.
  Old: "Across town, Tanaka would be walking" is "In half an hour" (at 4:14 Tanaka isn't out yet; ch 34 has him on the step at 4:51).
  New: "Across town, Tanaka would be walking" was to become "In half an hour" (at 4:14 Tanaka isn't out yet; ch 34 has him on the step at 4:51); the fix is not on the page, and the prose still says "Across town, Tanaka would be walking up the path" (open: apply it in the chapter). "It was going off anyway." (kept below) is not on the page either.
  Pattern: P22
  Status: applied (Dec 12)
- R132 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 33), Cultural references bullet, "genkan (ch 10, "the sunken entry inside the front door"), "Tadaima" / "Okaeri" (ch 1, ch 3), ... are explained earlier."
  Conflicts with: ch 10: "He sat down on the step in the genkan to take his shoes off" (no gloss). NEW_CHAT_PROMPT.md, Dec 11 glossary rule; GLOSSARY.md: "**Genkan.** The entry just inside the front door, a step lower than the rest of the house, where you take your shoes off."
  Dates: Dec 11.
  Current: the glossary rule.
  Old: genkan (ch 10, "the sunken entry inside the front door"), 
  New: genkan (ch 10; glossed in planning/publishing/GLOSSARY.md since the Dec 11 rule, not in the prose), 
  Pattern: P22
  Status: applied (Dec 12)
- R133 | Continuity block wrong | Medium
  File: arc2.md, Continuity (ch 34), Editorial pass bullet, "Narration fixes: "a tall first year built like a door" is "a tall first year, all arms and legs" (bible "Body": 182 cm, nothing trained under it); "Kageyama didn't set. The ball stayed in Kageyama's hands." is "Kageyama kept the ball." ..." and ""with his breath fogging" cut on Tuesday"
  Conflicts with: ch 34 still reads: "Sooner or later a tall first year built like a door came up out of the blue light with a cloth bundle under one arm and his breath fogging," and "Hinata ran in with his eyes wide open and jumped. Kageyama didn't set. The ball stayed in Kageyama's hands." Design D10 (Dec 12): "The starting body (decided, Question 6): decent, not untrained."
  Dates: Dec 4; Dec 12 body decision.
  Current: the page. Two of the listed fixes are not on the page (the negative parallelism is still there), and "nothing trained under it" now contradicts Ganesh's Dec 12 body decision.
  Old: "a tall first year built like a door" is "a tall first year, all arms and legs" (bible "Body": 182 cm, nothing trained under it); "Kageyama didn't set. The ball stayed in Kageyama's hands." is "Kageyama kept the ball." (negative-parallelism rule; Kageyama's hands were already named twice in the beat);
  New: "a tall first year built like a door" was to become "a tall first year, all arms and legs", and "Kageyama didn't set. The ball stayed in Kageyama's hands." was to become "Kageyama kept the ball." (negative-parallelism rule); neither fix is on the page (open: apply in the chapter; for the body, Ganesh's Dec 12 call is "decent, not untrained", so "built like a door" may stay);
  Status: applied (Dec 12)
- R134 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 34), Hinata and Kageyama bullet, "Hinata ran in with his eyes open; Kageyama kept the ball (Dec 4: was "Kageyama didn't set. The ball stayed in Kageyama's hands."; same event)."
  Conflicts with: ch 34: "Hinata ran in with his eyes wide open and jumped. Kageyama didn't set. The ball stayed in Kageyama's hands."
  Dates: Dec 4.
  Current: the page.
  Old: Hinata ran in with his eyes open; Kageyama kept the ball (Dec 4: was "Kageyama didn't set. The ball stayed in Kageyama's hands."; same event).
  New: Hinata ran in with his eyes open; Kageyama kept the ball (prose: "Kageyama didn't set. The ball stayed in Kageyama's hands."; the Dec 4 rewording to "Kageyama kept the ball." never landed).
  Pattern: P22
  Status: applied (Dec 12)
- R135 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 34), The eye bullet, "Tanaka sees only what anyone sees: Sho passing Oikawa's serve "like he'd known where it was going", calling balls early, ... Tuesday's "Left arm" is hearing, not the eye."
  Conflicts with: ch 34 (Dec 12, E034-01 and D034-02 to D034-05): "And Kiyose had passed it, and then called ball after ball for the rest of the set, until he couldn't." and "I don't know which arm. I can't see." Tanaka finds the arm himself: "The bruise on the left one was lower than the one on the right". No "like he'd known where it was going" and no "Left arm" from Sho.
  Dates: Dec 12.
  Current: the Dec 12 page (the block's own Ending bullet already has it).
  Old: Tuesday's "Left arm" is hearing, not the eye.
  New: Tuesday's "That one sounded different" is hearing, not the eye; Sho can't tell which arm, and Tanaka finds the low left arm himself (Dec 12). Tanaka's memory of set 2 is "called ball after ball for the rest of the set, until he couldn't" (the earlier "like he'd known where it was going" is gone).
  Status: applied (Dec 12)
- R136 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 34), Cultural references bullet, "yakisoba bread (ch 17, "a fried-noodle roll"), ... are earlier or plain."
  Conflicts with: ch 17: "Sho heard the words "yakisoba bread."" (no gloss). GLOSSARY.md: "**Yakisoba bread.** A soft roll stuffed with fried noodles, a favorite at school stores." (Dec 11 glossary rule).
  Dates: Dec 11.
  Current: the glossary rule.
  Old: yakisoba bread (ch 17, "a fried-noodle roll"), 
  New: yakisoba bread (ch 17; glossed in planning/publishing/GLOSSARY.md, not in the prose), 
  Status: applied (Dec 12)
- R137 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 35), Warning sign bullet, "Sho: the burning came on the first serve he took at 18-20 (before the line shot, before the block);"
  Conflicts with: ch 35: "On Sunday the burning had come on the first serve he took at 17-20, before the line shot, before the block, before he'd decided anything at all." Ch 29: Sho came on at 17-20 and passed Oikawa's serve for 18-20.
  Dates: none.
  Current: the page (17-20 is the score when he took that serve).
  Old: Sho: the burning came on the first serve he took at 18-20 (before the line shot, before the block);
  New: Sho: the burning came on the first serve he took at 17-20 (Oikawa's, which he passed for 18-20; before the line shot, before the block);
  Pattern: P22
  Status: applied (Dec 12)
- R138 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 35), Sho's sums bullet, "Asahi staying keeps Sho's minutes the same; "His hands had gone tight on the notebook anyway.""
  Conflicts with: ch 35: "His hands were tight on the notebook."
  Dates: Dec 4; reworded later with no note.
  Current: the page.
  Old: Asahi staying keeps Sho's minutes the same; "His hands had gone tight on the notebook anyway."
  New: Asahi staying keeps Sho's minutes the same; "His hands were tight on the notebook."
  Status: applied (Dec 12)
- R139 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 35), Editorial pass bullet, "the concession pivot ... is "His hands had gone tight on the notebook anyway."; "which was true, in its way" is "which was true" (narrator wink, 05 audit);"
  Conflicts with: ch 35: "His hands were tight on the notebook." and the Suga beat now ends: "Suga laughed, and shook his head, and let it go." (no "which was true"; eye_and_sho D035-02 and D035-03, Dec 12: "Ch 35 loses the narrator's "which was true"").
  Dates: Dec 4; Dec 12.
  Current: the Dec 12 page.
  Old: the concession pivot "And none of that was why he was standing there with his hands gone tight on the notebook." is "His hands had gone tight on the notebook anyway."; "which was true, in its way" is "which was true" (narrator wink, 05 audit);
  New: the concession pivot "And none of that was why he was standing there with his hands gone tight on the notebook." is "His hands were tight on the notebook."; "which was true, in its way" was cut to "which was true" (05 audit), and on Dec 12 cut entirely (D035-03, no near-truths: Suga just lets "Since April" go);
  Pattern: P22
  Status: applied (Dec 12)
- R140 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 35), Hook bullet, "(Dec 4: was "ch 29", the old number; CHAPTER_MAP.md: old 29 = new 34 "Invitation".)"
  Conflicts with: planning/revision/CHAPTER_MAP.md: "| 29 | 34 | 36 | Invitation | arc2.md |" (old 29 = Nov 14 ch 34 = current ch 36). The bullet itself already says "Details (dates, the exam condition) come in ch 36."
  Dates: Dec 4 note; Dec 11 renumbering.
  Current: CHAPTER_MAP.md.
  Old: (Dec 4: was "ch 29", the old number; CHAPTER_MAP.md: old 29 = new 34 "Invitation".)
  New: (Dec 4: was "ch 29", the old number; CHAPTER_MAP.md: old 29 = Nov 14 ch 34 = current ch 36 "Invitation".)
  Status: applied (Dec 12)
- R141 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 35), Cultural references bullet, "natto ("sticky fermented soybeans over rice"), taiyaki ("the little fish-shaped cakes", red bean) and Spring High are first uses in the book, explained in the scene (Dec 4). Earlier or plain: ... Observation Haki and One Piece (ch 5), ..."
  Conflicts with: ch 35: "Good," said Mio, and ate her natto. and "Outside the station there was a taiyaki stand" (no glosses; GLOSSARY.md has Natto and Taiyaki under the Dec 11 rule). Ch 35 no longer names Observation Haki: "*Best eyes in the gym,* he thought, sitting down. *Benched.*" (E035-01, Dec 12).
  Dates: Dec 4; Dec 11; Dec 12.
  Current: the page.
  Old: natto ("sticky fermented soybeans over rice"), taiyaki ("the little fish-shaped cakes", red bean) and Spring High are first uses in the book, explained in the scene (Dec 4).
  New: natto and taiyaki are first uses in the book, glossed in planning/publishing/GLOSSARY.md and not in the prose (Dec 11 rule); Spring High is a first use, explained in the scene (Dec 4). Observation Haki no longer appears in this chapter (Dec 12, E035-01: "Best eyes in the gym").
  Note: the "Earlier or plain" list in the same bullet still names "Observation Haki and One Piece (ch 5)"; drop it with this fix (Old for that part: "Observation Haki and One Piece (ch 5), ", unique).
  Status: applied (Dec 12)
- R142 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 36), Editorial pass bullet, "Numbers follow the Dec 4 rule (four times, eleven times, one elbow, one beat, four rallies, one step, first ball, a thousand years, nine years, two trips, ..."
  Conflicts with: ch 36: "The English had come back better than before, after eight years of reading scouting reports in it." design.md D2: "Eight years as the video analyst for one V.League club (Dec 12, 10:24: was nine...)".
  Dates: Dec 12, 10:24.
  Current: eight years. The block's own Friday bullet already says "eight years of scouting reports".
  Old: a thousand years, nine years, two trips
  New: a thousand years, eight years (was nine; Dec 12, Satoshi's analyst years), two trips
  Status: applied (Dec 12)
- R143 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 36), Takeda's message bullet, "(quoted in full, minus the list of group schools, cut Dec 11 reader batch 7; matches ch 30's 1st line and the 4th-line clause "a week of matches in Tokyo, against Nekoma, Fukurodani and others, several sets a day")"
  Conflicts with: ch 35: "*Everyone! I have just got off the phone with Nekoma High School!*" and "Somewhere in the fourth were the words *a week of matches in Tokyo, against Nekoma, Fukurodani and others, several sets a day*." Ch 30 is Mio's chapter.
  Dates: old numbering.
  Current: ch 35.
  Old: matches ch 30's 1st line and the 4th-line clause
  New: matches ch 35's 1st line and the 4th-line clause
  Pattern: P22
  Status: applied (Dec 12)
- R144 | Dead weight | Low
  File: arc2.md, Continuity (ch 36), after-dinner bullet, "New lines, under the box around *Kenma* (ch 18; a3 L423, L2093, L5682)"
  Conflicts with: arc3.md line 423 is now "*So Kenma will.*", line 2093 "Mio put her spoon down." and line 5682 sits in a Continuity block. The callbacks to this page are in ch 37 ("He thought about the Nekoma page in his notebook. *What does he see now?*") and ch 38 ("found the Nekoma page from May, under *What does he see now?*").
  Dates: line numbers drift with every edit (Dec 12 apply).
  Current: chapter numbers.
  Old: (ch 18; a3 L423, L2093, L5682)
  New: (ch 18; called back in ch 37 and ch 38)
  Status: applied (Dec 12)
- R145 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 36), Cultural references bullet, "Saitama ("just north of Tokyo"), Dec 11 (reader batch 7): the Tale of Genji is now "a thousand-year-old novel";"
  Conflicts with: ch 36: "a full week's training camp at Shinzen High School, in Saitama" (no "just north of Tokyo") and Tanaka's "Who cares what some guy in a hat wrote a thousand years ago?" (no Tale of Genji and no "thousand-year-old novel" anywhere in the chapter). The same bullet goes on: "Classical Japanese is carried by Tanaka's "some guy in a hat ... a thousand years ago"".
  Dates: Dec 11.
  Current: the page.
  Old: Saitama ("just north of Tokyo"), Dec 11 (reader batch 7): the Tale of Genji is now "a thousand-year-old novel";
  New: Saitama (named plainly, no gloss on the page), Dec 11 (reader batch 7): the Tale of Genji is gone from the page (it was "a thousand-year-old novel" for a time);
  Status: applied (Dec 12)
- R146 | Continuity block wrong | Low
  File: arc2.md, Continuity (ch 36), Friday 4:55 bullet, "(Satoshi forgot it; math and English came back, English better from eight years of scouting reports; the Tale of Genji explained at first use)"
  Conflicts with: ch 36 never names the Tale of Genji; Classical Japanese is "Who cares what some guy in a hat wrote a thousand years ago?" and "I can't read it. The grammar goes backward."
  Dates: Dec 11.
  Current: the page.
  Old: English better from eight years of scouting reports; the Tale of Genji explained at first use)
  New: English better from eight years of scouting reports; Classical Japanese is carried by Tanaka's "some guy in a hat" line, and the Tale of Genji is not named)
  Status: applied (Dec 12)

## arc3.md, Continuity blocks

- R147 | Continuity block wrong | Medium
  File: arc3.md, Continuity (ch 37), "**Ukai to Takeda:** "Kid reads servers like a book." "Is that good?" "It's IQ. You can't teach it.""
  Conflicts with: ch 37: "Takeda-sensei had come in during the drill with a stack of papers, and Ukai said to him, not quietly, "He's guessing from the sound, and he's right more than he's wrong." Takeda-sensei said, "Is that good?" and Ukai said, "It's IQ. Volleyball sense. You can't teach it," and blew his whistle."
  Dates: chapter line rewritten Dec 12 (D037-01: adults say it openly); the block was not updated.
  Current: the chapter. "Kid reads servers like a book" is not in the book; an editor trusting the block could put it back, and ch 42 ("You said it to Takeda-sensei. In the gym. Before exams.") and ch 45 ("You said IQ, before exams") both lean on the open version.
  Old: **Ukai to Takeda:** "Kid reads servers like a book." "Is that good?" "It's IQ. You can't teach it."
  New: **Ukai to Takeda, not quietly (Dec 12):** "He's guessing from the sound, and he's right more than he's wrong." "Is that good?" "It's IQ. Volleyball sense. You can't teach it."
  Status: applied (Dec 12)
- R148 | Continuity block wrong | Low
  File: arc3.md, Continuity (ch 37), "Suga 5 of 6. "I watch a lot of movies.""
  Conflicts with: ch 37: "Suga wrote it in the margin. *Although = however.* He did six more and got three right, then four of the next six."
  Dates: none.
  Current: the chapter (3 of 6, then 4 of 6). No "5 of 6" anywhere in the chapter.
  Old: Suga 5 of 6. "I watch a lot of movies."
  New: Suga 3 of 6, then 4 of the next 6. "I watch a lot of movies."
  Status: applied (Dec 12)
- R149 | Continuity block wrong | Low
  File: arc3.md, Continuity (ch 37), "Suga's Classical: the polite verb endings tell you who ("You just have to hear it."); *Ima wa mukashi* ("the old way of saying *long ago*");"
  Conflicts with: ch 37: "Sho looked at the sentence. It began *Ima wa mukashi*. He read it again under his breath, listening to the endings." (No gloss: "long ago" appears nowhere in ch 37.)
  Dates: none.
  Current: the chapter. The quoted gloss is not on the page.
  Old: Suga's Classical: the polite verb endings tell you who ("You just have to hear it."); *Ima wa mukashi* ("the old way of saying *long ago*");
  New: Suga's Classical: the polite verb endings tell you who ("You just have to hear it."); *Ima wa mukashi* (not glossed on the page);
  Note: whether the chapter should gloss it is a Part A call; this only makes the block true.
  Status: applied (Dec 12)
- R150 | Continuity block wrong | Low
  File: arc3.md, Continuity (ch 37), "down-balls ("the kind you hit standing flat-footed") and *Ima wa mukashi* ("the old way of saying *long ago*") explained here."
  Conflicts with: ch 37: "Sho looked at the sentence. It began *Ima wa mukashi*. He read it again under his breath, listening to the endings."
  Dates: none.
  Current: the chapter. Only the down-ball gloss is on the page ("slow down-balls, the kind you hit standing flat-footed"). A first-use check that trusts this line will think the phrase is already glossed.
  Old: down-balls ("the kind you hit standing flat-footed") and *Ima wa mukashi* ("the old way of saying *long ago*") explained here.
  New: down-balls ("the kind you hit standing flat-footed") explained here. *Ima wa mukashi* is used without a gloss (the sentence that follows shows it is Classical).
  Status: applied (Dec 12)
- R151 | Continuity block wrong | Medium
  File: arc3.md, Continuity (ch 38), "Sho heard 1 word, "*VILLAGER!*", "Sho knew it from games and school plays, where the extras at the back had letters for names, Villager A, Villager B, and one line each.", and went to the library."
  Conflicts with: ch 38: "Once Hinata shouted, and a whole line came through clearly." / ""*I was a VILLAGER too! At my junior high it was just me for ages!*"" / "*Villager B,* thought Sho. The extra at the back of the school play, with no name and one line. He'd been one himself for eight years, in a dark room, watching other people's matches."
  Dates: the block's own cultural line already says Dec 11 (reader batch 7) moved Villager B into Hinata's shout and Sho's thought; Dec 12 added the eight years. The main bullet still quotes the old text.
  Current: the chapter. The quoted sentence is not in the book, and the new line carries a Dec 12 fact (eight years) the block should protect.
  Old: Sho heard 1 word, "*VILLAGER!*", "Sho knew it from games and school plays, where the extras at the back had letters for names, Villager A, Villager B, and one line each.", and went to the library.
  New: Sho heard one whole line, "*I was a VILLAGER too! At my junior high it was just me for ages!*" (then "*So you GO anyway!*"); Sho's thought: "*Villager B,* ... The extra at the back of the school play, with no name and one line. He'd been one himself for eight years, in a dark room, watching other people's matches." (eight years, Dec 12); then he went to the library.
  Status: applied (Dec 12)
- R152 | Continuity block wrong | Medium
  File: arc3.md, Continuity (ch 38), "still stands in 10_ledger l.265 (old ch 20 = new 24) and planning/arc3 08_training l.240, whose "ch 36" is OLD numbering (old 36 = new 41, Saitama);"
  Conflicts with: planning/revision/CHAPTER_MAP.md rows "| 20 | 24 | 26 | Scouting Seijoh | arc2.md |" and "| 36 | 41 | 43 | Saitama | arc3.md |"; the line itself is now at 10_ledger.md l.267 ("KEEP-WORDING: Ukai on a setter: "Not at him. At them...") and 08_training.md l.242 ("- **Chapters:** ch 36. Sho goes 6/20..."). Ch 26: "Ukai looked at him sideways. "At the hitters. When all of them look good, that's him.""
  Dates: CHAPTER_MAP renumbering Dec 11 (current numbers are the "Dec 11" column).
  Current: CHAPTER_MAP. "new 24" and "new 41" are the Nov 14 numbers; under the current numbering old 20 is ch 26 (where Ukai's line now stands) and old 36 is ch 43, Saitama. Both line numbers are off by two.
  Old: still stands in 10_ledger l.265 (old ch 20 = new 24) and planning/arc3 08_training l.240, whose "ch 36" is OLD numbering (old 36 = new 41, Saitama);
  New: still stands in planning/revision/10_ledger.md l.267 (old ch 20 = ch 26, where the line is now "At the hitters.") and planning/arc3/08_training.md l.242, whose "ch 36" is OLD numbering (old 36 = ch 43, Saitama);
  Status: applied (Dec 12)
- R153 | Continuity block wrong | Low
  File: arc3.md, Continuity (ch 39), "on a university team bus north to Sendai past Koriyama;"
  Conflicts with: ch 39: "Somewhere south of Fukushima he realized he knew this road. Satoshi had done it at twenty, on a university team bus going the other way, north, to a tournament in Sendai, the spring before the knee went."
  Dates: none.
  Current: the chapter. Koriyama is not named in ch 39.
  Old: on a university team bus north to Sendai past Koriyama;
  New: on a university team bus north to a tournament in Sendai (Sho places it "south of Fukushima");
  Status: applied (Dec 12)
- R154 | Continuity block wrong | Low
  File: arc3.md, Continuity (ch 39), "Koriyama and Utsunomiya are towns on the road, clear from the sentence."
  Conflicts with: ch 39: "Somewhere south of Fukushima he realized he knew this road." (Neither Koriyama nor Utsunomiya appears in ch 39.)
  Dates: none.
  Current: the chapter.
  Old: Koriyama and Utsunomiya are towns on the road, clear from the sentence.
  New: Fukushima is the only town named on the road, clear from the sentence.
  Status: applied (Dec 12)
- R155 | Continuity block wrong | Medium
  File: arc3.md, Continuity (ch 40), ""The stillness was what let him move early. He couldn't throw away one without the other.""
  Conflicts with: ch 40: "But you couldn't see what 13 saw and move like a guesser at the same time. When Tora hit a plain cross straight at him, no trick at all, 13 was rocking back on his heels as the ball came, and got to it a beat late, and it went off his arms into the bench. 19-10."
  Dates: the Dec 5 log says "the stillness line reworded"; the bullet still quotes the old wording, and the Dec 10 note claims "every quoted line above" untouched.
  Current: the chapter.
  Old: "The stillness was what let him move early. He couldn't throw away one without the other."
  New: "But you couldn't see what 13 saw and move like a guesser at the same time." (Dec 5 wording)
  Status: applied (Dec 12)
- R156 | Continuity block wrong | Low
  File: arc3.md, Continuity (ch 41), "The rocking: "a boy outside the headmaster's office who needed the toilet.""
  Conflicts with: ch 41: "On the tiny screen the figure with 13 on its back bounced heel to toe, heel to toe, knees going, hands going, all the way through the rally, and never once stood still."
  Dates: none (the simile was cut in a later pass; no note).
  Current: the chapter. "headmaster" is not in ch 41.
  Old: The rocking: "a boy outside the headmaster's office who needed the toilet."
  New: The rocking: the figure "bounced heel to toe, heel to toe, knees going, hands going, all the way through the rally, and never once stood still."
  Status: applied (Dec 12)
- R157 | Continuity block wrong | Low
  File: arc3.md, Continuity (ch 42), "(canon: Oikawa picking up his nephew; their talk is Kageyama's, offstage)."
  Conflicts with: ch 42: ""He said the setter doesn't decide. The hitter does. The setter just gets it there." Kageyama said it like something that had been stuck in his teeth for two days. "I asked what that means. He said, 'Work it out, Tobio-chan.' Then he asked about you.""
  Dates: Dec 12 (D042-01, "Kageyama bringing back Oikawa's lesson", design.md D7).
  Current: the chapter. Oikawa's canon lesson is now on the page in Kageyama's words; the block does not list it, so a later trim could cut it as unprotected.
  Old: (canon: Oikawa picking up his nephew; their talk is Kageyama's, offstage).
  New: (canon: Oikawa picking up his nephew; their talk is offstage, and Kageyama brings back Oikawa's canon lesson in his own words, Dec 12: "He said the setter doesn't decide. The hitter does. The setter just gets it there." "...He said, 'Work it out, Tobio-chan.'").
  Status: applied (Dec 12)
- R158 | Continuity block wrong | Medium
  File: arc3.md, Continuity (ch 44), "(the dig, the block that waits, a 2nd-ball set, the serve at the right man, standing at the edge of the block's shadow)"
  Conflicts with: ch 45 has no set by Sho; its block says "(11-13 setting beat cut, Dec 12, Ganesh: Sho doesn't set in this game.)", and design.md "Sho's player identity" says "**He never sets.**"
  Dates: Ganesh, Dec 12.
  Current: Dec 12. The "Next" line still plans a set by Sho, against a hard rule.
  Old: (the dig, the block that waits, a 2nd-ball set, the serve at the right man, standing at the edge of the block's shadow)
  New: (the dig, the block that waits, the serve at the right man, standing at the edge of the block's shadow; no set: Sho never sets, Ganesh Dec 12)
  Status: applied (Dec 12)
- R159 | Continuity block wrong | Low
  File: arc3.md, Continuity (ch 44), ""First tempo" is ch 45's (arc3 l.3331), not this chapter."
  Conflicts with: ch 45 no longer contains "first tempo"; Ukai's timeout now reads ""Listen. The new quick. The one where he's got his eyes open and you're trying to stop it at the top." ... "It's not ready. You both know it's not ready."" (arc3.md line 3331 is now "Kageyama was coming the other way, and Tanaka caught him by the sleeve...").
  Dates: ch 45 timeout replaced Dec 12 (Ganesh, "replaces the old ban").
  Current: the chapter. The term and the line number are both stale.
  Old: "First tempo" is ch 45's (arc3 l.3331), not this chapter.
  New: "First tempo" is not in this chapter, and since Dec 12 it is not in ch 45 either (Ukai's timeout there talks about "the new quick").
  Status: applied (Dec 12)
- R160 | Continuity block wrong | Medium
  File: arc3.md, Continuity (ch 45), "- Cultural and volleyball first uses: "first tempo" explained here by Ukai's own line ("Hinata, you jump when the ball's in Kageyama's hands"). Everything else"
  Conflicts with: ch 45: ""Listen. The new quick. The one where he's got his eyes open and you're trying to stop it at the top." He looked at Kageyama, then at Hinata. "It's not ready. You both know it's not ready."" (No "first tempo" and no "you jump when" anywhere in ch 37 to 52.)
  Dates: the block's own game 2 bullet says the timeout was rewritten Dec 12; this line still describes the old timeout.
  Current: the chapter. A later chapter that uses "first tempo" would skip its gloss on the strength of this line.
  Old: - Cultural and volleyball first uses: "first tempo" explained here by Ukai's own line ("Hinata, you jump when the ball's in Kageyama's hands"). Everything else
  New: - Cultural and volleyball first uses: "first tempo" is not used (the Dec 12 timeout says "the new quick"; Ukai's old explaining line went with it). Everything else
  Note: the attempt 2 log line that mentions "first tempo" records a past edit and stays.
  Status: applied (Dec 12)
- R161 | Continuity block wrong | Medium
  File: arc3.md, Continuity (ch 45), "Nekomata's tape after lunch ("You'd make a fine analyst." "I'd rather play."); Akaashi teaches him hands;"
  Conflicts with: ch 46: ""You know how to hit," said Akaashi. "I watched yesterday. Today, against us, you'd picked the line before you jumped. I saw it in your hips." He held the ball up above his forehead. "So I'll set you, and when you're at the top I'll say one word..."" The ch 46 block: "(Dec 12, Ganesh: Sho never sets; the old setting lesson is gone.)"
  Dates: Ganesh, Dec 12.
  Current: Dec 12. Akaashi sets for Sho and teaches him to hit late; nobody teaches Sho hands.
  Old: Nekomata's tape after lunch ("You'd make a fine analyst." "I'd rather play."); Akaashi teaches him hands;
  New: Nekomata's tape after lunch ("You'd make a fine analyst." "I'd rather play."); Akaashi sets for him and teaches him to decide late at the top (hitting, not setting; Sho never sets, Dec 12);
  Status: applied (Dec 12)
- R162 | Continuity block wrong | Medium
  File: arc3.md, Continuity (ch 45), "- **Game 2 vs Shinzen: at 8-12,"
  Conflicts with: ch 45: ""Coach. What do I need to do?"" / ""I'm getting it back, Coach. One step at a time."" / "Ukai wrote *Tanaka: line* on the clipboard, under the lineup, where he'd see it every morning." / ""You're my ace, Asahi. Whatever else happens this year. An ace serves like that."" / ""Sensei," said Ukai. "Where was Tsukishima last night?""
  Dates: Dec 12 (Question 20, "a third of ch 45 for the team and Ukai's first-time-coach dilemmas"; D045-02, D045-03).
  Current: the chapter. The block lists every beat of the old ch 45 and none of the three new team scenes, so nothing protects them (Tanaka's line goal, Asahi named the ace, Tsukishima learning from Kuroo).
  Old: - **Game 2 vs Shinzen: at 8-12,
  New:
  ```
  - **Between the games (Dec 12, the team's third of the chapter):** Tanaka came up the hill last, legs gone, and asked Ukai: "Coach. What do I need to do?" Ukai: "Your cross is the best on this team... Give me a line they have to respect, and they can't sit on your cross any more." "One a game, to start. A real one, hit hard. A tip doesn't count." Tanaka: "I'm getting it back, Coach. One step at a time." Ukai wrote *Tanaka: line* on the clipboard. **Asahi's jump serve:** about 1 in 3 went where he meant; Ubugawa's coach told Ukai to make him toss with his hitting hand only, a bit lower, with spin; the 11th went in hard and flat; Ukai: "You're my ace, Asahi. Whatever else happens this year. An ace serves like that." **Tsukishima** waited and went late in game 2; Takeda: he was with Kuroo in the old gym until late; Ukai wrote *Tsukishima* under *Tanaka*.
  - **Game 2 vs Shinzen: at 8-12,
  ```
  Status: applied (Dec 12)
- R163 | Continuity block wrong | Medium
  File: arc3.md, Continuity (ch 49), "Daichi: "He's looking at our back row. That's you, me and Noya. Nobody do anything clever for a bit.""
  Conflicts with: ch 49: ""Huh," said Daichi, beside him, quietly. "He's looking at our back row. Whatever he's planning, it's coming at the three of us.""
  Dates: none recorded; the Dec 10 note claims every dialogue line untouched.
  Current: the chapter.
  Old: Daichi: "He's looking at our back row. That's you, me and Noya. Nobody do anything clever for a bit."
  New: Daichi: "He's looking at our back row. Whatever he's planning, it's coming at the three of us."
  Status: applied (Dec 12)
- R164 | Continuity block wrong | Medium
  File: arc3.md, Continuity (ch 50), "**Ukai standing, arms at his sides, looking at Sho.**"
  Conflicts with: ch 50: "And Ukai was standing. He'd stood up off the bench at some point and stayed up. His arms hung at his sides. He was looking at the pile on the floor, at all of them in it."
  Dates: Dec 12 (design.md D4, the spotlight: looks that take a moment from the team are given back).
  Current: the chapter. The block still records the cut look at Sho; an editor following it would put the spotlight back.
  Old: **Ukai standing, arms at his sides, looking at Sho.**
  New: **Ukai standing, arms at his sides, looking at the pile on the floor, "at all of them in it" (Dec 12).**
  Status: applied (Dec 12)
- R165 | Continuity block wrong | Low
  File: arc3.md, Continuity (ch 51), "(Pays Arc 2's "can he play all 3 sets?": Kageyama saw him go off after set 2 at Seijoh.)"
  Conflicts with: ch 32: ""Next time, Tall-kun, play all three sets. I want to see what you look like when you can see."" and ch 35: "*Play all 3 sets.*" ("can he play all 3 sets?" is not in any chapter.)
  Dates: none.
  Current: ch 32 and ch 35. The callback is Oikawa's line and Sho's notebook rule.
  Old: (Pays Arc 2's "can he play all 3 sets?": Kageyama saw him go off after set 2 at Seijoh.)
  New: (Pays Oikawa's "Next time, Tall-kun, play all three sets." (ch 32) and Sho's notebook line *Play all 3 sets.* (ch 35): Kageyama saw him go off after set 2 at Seijoh.)
  Status: applied (Dec 12)

## Decisions checked and found sound

### Rule files and the bible (reader 7a)

- Golden rule (slow, never lag, soul, hook from soul): the chapters keep it; no damage found.
- The eye is grounded (Dec 4) with the Dec 12 additions in the bible: matches E1 to E6; "Observation Haki" appears only in ch 5:106 and ch 52:276, :282.
- Bible hard rule 4 and Noun KB position row (subs for Asahi or Tanaka, sometimes Tsukishima or Hinata, never Daichi or Kageyama): consistent with design.md and the ch 51 match point.
- Asahi is the ace in Sho's first year (Ganesh's decision): bible, ace path and Arc 3 ch 45 row agree.
- Satoshi 198 cm, reach about 330, eight years as analyst (Dec 12): bible past-life row agrees.
- Arc 2 ch 29 row (Sho in for Asahi at 17-20, kept on at 21-20): matches the chapter's score path.
- One nosebleed, ch 29 (Dec 12): no rule file plans another.
- Calendar, "Monday Ukai names in ch 52": ch 52:180 "Monday. Seven in the morning" agrees.
- Exam pass line 30, Nekoma practice match of 3 games, Inter-High final 22-25, 23-25, Sho on the wing never a hidden opposite (Nov 13): no conflicts found.
- No status cards, letter grades or named stages (Nov 22): rule files agree; only handofff's "Serve still D." (R028) and the ch 17 card kept as history remain.
- Takeda-sensei in all narration (Dec 10), "around" for direction (Dec 7), numbers as words (Dec 4), Japanese words in the glossary (Dec 11): consistent across CLAUDE.md, NEW_CHAT_PROMPT.md, PROJECT_INSTRUCTIONS.md and editorial-review.
- How these people talk, rules 1 to 10 (Oct 30): sound; the problems come from outline rows and thread lists that quote lines (P20), and from the missing volume rule (P02).
- Fix with a story beat, not a patch (Dec 12): present in CLAUDE.md, NEW_CHAT_PROMPT.md, PROJECT_INSTRUCTIONS.md, loop-constraints, GOAL.md and both skills.
- Book and Webnovel stay in step (Dec 12): present in CLAUDE.md, handofff.md, loop-constraints.
- Conditioned stage "Tired eyes after a long day, like tired legs. Nothing more": design item 3 keeps it, and it fits the stamina rule.
- POV rules (one character, close third, never two in a row, no interludes, Dec 11): sound; only the "first POV" pointers are stale (R010, R036, R006, R016).
- Protected canon moments with their owners (Dec 10): the bible's Guardrails and Who reads Sho agree with design.md.

### Arc plans (reader 7b)

- Arc 4's first real "1 more" at Seijoh set 3, about 21-22: pays SHO 2's page (ch 52, "*The bad ball. Ask for it.*" / "*1 more.*") and Oikawa's ch 32 dare.
- Arc 4 calendar (bible, Dec 10): weight room Mon Aug 5 fits ch 52 ("the first few days of August" crossed out, "Monday. Seven in the morning", Mio's "Measure Monday"); "start at the end of this month" fits the Aug 24 first stage.
- Weight room location and finder (10_structure ch 53): ch 45 (Takeda: "Under the old gym. The baseball club used it") and ch 51 ("Takeda-sensei found one") agree.
- Ch 73's "*Correct read, correct position, platform held.*" mirrors ch 51's line word for word.
- Ch 67's Oikawa beat ("I fixed it") rests on ch 32's sink scene, which is on the page: "So I'll fix the looking thing tonight."
- Asahi's back (ch 50, ice in ch 52) is resolved in ch 54, and his "I nearly said I was fine" fits ch 52's "I'm telling you now. Before."
- Satoshi's home in Osaka with every gym memory in Sendai (bible, Dec 12): ch 60's Osaka stairwell is a dormitory, not a gym, so it can stay.
- The knee told before practice (ch 60) pays SHO 2's "*Knees: anything hurts, hand up. Tell Coach 1st. Same day.*" and ch 33's hand-up rule.
- The eye never reads a blocker in Arc 4: fits E1 and E4 (one body, a blink early) and ch 51, where Sho leaves the eye alone at match point.
- Washijo's hook (ch 72 nod, ch 74 letter): matches design.md's "Washijo and Sho" without changing it.
- Arc 4 minutes table: every Sho entry has a reason a reader can repeat, and Tanaka gets his answer each time (fits Q21's "reason on the page"); only the "some matches with none" part is open (R045).
- Arc 3 outline rows 44, 45, 48, 51 and 52 match the chapters after the Dec 12 apply (first invite in ch 44, Ukai's "Burning?" in ch 45 and 46, Daichi's set in ch 48, Tanaka at match point in ch 51, "It's not really that" in ch 52).
- Meat bun price in ch 74's plan (120 yen) matches ch 8 and ch 12.
- Ch 64's thumb on the rewind, stopped at 9:00, is a ritual image used once; it isn't the "catch" design.md retires from 06_soul.
- LONG_TERM_DIRECTION sections A and B and C items 1 to 6, 8 to 10: no clash with ch 1 to 52 (ch 29 to 32's breakdown, which item 7 cites, is on the page).
- Dec 4 grounded-eye banners: every arc3 and arc4 file without one (arc3/03, 08; arc4/01, 02, 06, 07) has no ghost, skeleton or light text to retire.

## Questions for Ganesh

### Rule files and the bible (reader 7a)

1. Weapons names: design item 7 recommends "planning labels only, never in prose" for the Arc 3 and Arc 4 weapons lists. The chapters already never use them. Make it the rule (R013)?
2. Who reads Sho: design item 10 recommends a column "What they still look at first" and one special read per person per arc. Add it to the bible table?
3. Design item 11 recommends a line "Ukai is right first at least as often as Sho." Add it to the bible's "Sho's place on the team"?
4. Design item 17 recommends giving Bokuto's loudest attention back to Hinata (the ace path line "with Sho it's just "1 more!""). Yes or no?
5. Tanaka's face lie: keep "Tanaka owns the face lie" in the weapons table as his beat, with the ch 49 row trimmed to one claim in his own words (R012)? Or drop the claim from ch 49 entirely?
6. NEW_CHAT_PROMPT.md "The heart of it (my words)" holds the pointer "(the 1st is ch 15, Suga)". Did you write it, or may the editor fix the pointer (R024)?

### Arc plans (reader 7b)

1. Kageyama's ch 58 beat (R052, R050): rebase it on ch 51's decoy run ("They believed it." "Next time I'm setting it."), on ch 50's kill, or add a back-row swing to Arc 3?
2. The bible's Arc 4 rule "The eye loses on the page in every match after Ougiminami" (R044): add a one-line pointer to your Dec 12 answer now, or leave it until the Arc 4 pass?
3. Which prelim match passes with no Sho at all (R045)? Recommended: Kakugawa.
4. Ch 57's Shimada Sunday (R057): an ordinary short Sunday where the new thing is the jump, or the first Sunday back after a lapse?
5. Ikkei's "old teammate on a broken ankle" (R054): drop the claim, or plant it in Arc 4 first?
6. Map stages: the banners retire "Field map Lv1", and LONG_TERM C5 says the levels are gone, but the bible's "Eyes as a weapon" still has a named Meta Vision ladder (Scanning, Sound layer, Wide gaze, Half map, Full map) and the Arc 4 spine says "**Field map forms (Kagura Shingan)**" and "Field map down to Half map". Are "Half map" and "Field map" retired stage names, or planning labels that may stay?
7. The weapon-name tables (R038, R043): planning labels only, or keep the one-use licence?

### Continuity blocks (readers 7c)

- Ch 17 and ch 49: is "the Little Giant's team never beat Nekoma" canon? Ch 49 (Dec 12) says it isn't, ch 17 still says it. The ch 17 block findings wait on this (R098, R099).
- Ch 2 and ch 52: the door-frame mark reads "Sho four." in ch 2 and "Sho 4" in ch 52 and the block. R078 goes with the digit; say so if you prefer the word.
