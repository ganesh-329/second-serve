# Dec 17 maintenance: starting point

Written Dec 17, 2026 at the start of the Dec 17 task list (`planning/publishing/DUET_DEC17_TASKS_PROMPT.md`).

## Latest commit on each branch (before this run)

- `claude/ecstatic-sagan-930qnw`: eae4c98 2026-12-17 04:54:51 +0000 Claude: Dec 17 Duet prompt: Duet decides and logs every call; backups before cleanup (Ganesh)
- `duet/webnovel`: f77aefb 2026-12-16 11:55:17 +0530 Ganesh Krishna: Record independent reading checkpoint for CONSOLIDATED.md

## Ganesh's own commits since Dec 12 (read in full)

- `49a0925` (main) / `b8eef03` (duet/webnovel), Dec 16, "Align active instructions with December 14 CORE": `planning/PROJECT_INSTRUCTIONS.md`. Startup reading now says completed review batches are history, not required reading, and points to `REPO_CLEANUP_AUDIT.md`; THE EYE IS GROUNDED rule now gives the CORE origin (came with Satoshi's memories in ch 1, Satoshi never had it, unexplained, draws on IQ, vision, talent and eight analyst years); the old "partial awakening... when he asks for it, it comes... cost lessens through Arc 3" decision is replaced by a CORE summary (freeze on first use, unreliable before nationals, control at nationals, stamina and mental pressure, ch 29 the only nosebleed, ration praise, private talks without him); "What to work on" says CORE beats older eye rules.
- `1841b64` (main) / `1139b83` (duet/webnovel), Dec 16, same title: `NEW_CHAT_PROMPT.md`. Startup reading no longer requires the planning/revision audits; removed "In Arcs 1 and 2 his eyes also burn and lose depth while his body adjusts" from the eye rule; workflow step 1 now reads the current chapter and active plan instead of the old audits; step 7 says "the appropriate arc manuscript" instead of arc1.md or arc2.md.
- `faeec2b` (main) / `33e8fb8` (duet/webnovel), Dec 16, "Add repository cleanup audit": new file `REPO_CLEANUP_AUDIT.md` (ChatGPT's audit; checked in `CLEANUP_CHECK.md`).
- duet/webnovel only, Dec 16: thirteen commits under `reviews/chatgpt/` ("Initialize independent manuscript review records", "Record independent reading checkpoint for ...", "Reconcile rotation and evidence in ARC_1.md / ARC_3.md"). They touch only `reviews/chatgpt/`; left alone, as asked.

## Every commit since Dec 12

### `claude/ecstatic-sagan-930qnw` (122 commits)

```
eae4c98 2026-12-17 Claude Dec 17 Duet prompt: Duet decides and logs every call; backups before cleanup (Ganesh)
0cf2cd9 2026-12-17 Claude Dec 17 Duet prompt: expected branch difference
854b245 2026-12-17 Claude Add Duet prompt for the Dec 17 task list
faeec2b 2026-12-16 Ganesh Krishna Add repository cleanup audit
1841b64 2026-12-16 Ganesh Krishna Align active instructions with December 14 CORE
49a0925 2026-12-16 Ganesh Krishna Align active instructions with December 14 CORE
c393ec6 2026-12-15 Claude Sho's house is a twenty-minute walk from school (ch 1, 9, 33)
de16f9c 2026-12-14 Claude Stronger chapter endings: cut six bedtime and notebook lines
26884d1 2026-12-14 Claude Arc 3 summer on canon dates; Satoshi's jump 86 cm; family at the final only
c2bfb4e 2026-12-14 Claude Story year to canon's 2012; reach on canon's scale; Washijo and Ikkei beats 1, 3, 4
431ef9a 2026-12-14 Claude CORE (Dec 14) at the top of the upstream files; plan files brought in line: no eye images, reach rechecked at 188 cm, Arc 4 calendar matches the bible
9452824 2026-12-14 Claude Ganesh's answers to the fix-list questions: Japanese-words rule worded around culture (Golden Week, katsu pun) vs honorifics and set phrases; three small clock cuts (ch 5 Yamaguchi's question, ch 6 Daichi's long look, ch 44 Kuroo turning)
f973282 2026-12-14 Claude Editor review fixes (Dec 14): eye per CORE (ch 5 freeze, ch 43-44 stamina cost, ch 51 failed ask, ch 52 Mio's note), five last lines back to their owners, ch 49 nod cut, ch 9 score, slips, glossary (decoy, freak quick, V.League), Japanese-words rule: keep a balance
a3abdfa 2026-12-14 Claude Light check after the Duet reviews: Dec 12 rules (chained sentences, shouting) in every rule file, handoff and prompt point to Arc 4, review trackers closed, ch 52 'around', ch 44 Continuity note settled
b74b69c 2026-12-12 Claude Sho 187 cm (1 under Tsukishima): heights in ch 1-52, Tsukishima looks down by manner, Dad's June door-frame mark in ch 35, Aug mark 188
c524760 2026-12-12 Claude Arc 4 food plan beat: Sho knows the plan and politely asks Mom for help with it; plan itself left open
18cd739 2026-12-12 Claude Log Arc 4 food plan beat: Sho asks Mom for a months-long food plan after the Tokyo camp
2ed73a5 2026-12-12 Claude Bible and plans: Sho's height plan (187 in April, 190 at nationals), Arc 4 home and health notes, training research to-do
e734df2 2026-12-12 Claude Chapter pass: reader recheck fixes and Nekomata's wish closer to canon
98b6830 2026-12-12 Claude Bible: player height log (start, after Arc 3, nationals) and Karasuno roster heights checked against the wiki
688fe5d 2026-12-12 Claude Full review chapter pass: tracker, statuses, loop state, bible note
c9aa298 2026-12-12 Claude Full review chapter pass: Ganesh's calls, Continuity quote updates, bible moonrise line
7607ad0 2026-12-12 Claude Full review chapter pass: apply the drafted V and R077-R165 fixes
02e41f3 2026-12-12 Claude Rule and plan files: apply full review findings R001-R018, R046-R076 and Ganesh's Dec 12 calls
f81f55b 2026-12-12 Claude Story bible: apply full review findings and Ganesh's Dec 12 answers
c276f8d 2026-12-12 Claude Full review: summary, readme, loop state done
62f29bd 2026-12-12 Claude Full review: patterns
9bd9796 2026-12-12 Claude Full review: rules audit and audit
1038204 2026-12-12 Claude Full review: merged findings, by_chapter, tracker, webnovel map
1bbbdaa 2026-12-12 Claude Full review: loop state, merge in progress
7fbb1ce 2026-12-12 Claude Full review: loop state, wave 2 started
1bbde45 2026-12-12 Claude Full review: loop state
7772004 2026-12-12 Claude Full review: reader 4 cards and findings
fcdcedb 2026-12-12 Claude Full review: reader 1 cards and findings
4ab416d 2026-12-12 Claude Full review: reader 5 cards and findings
5e66b85 2026-12-12 Claude Full review: reader 3 cards and findings
5e109b2 2026-12-12 Claude Full review: reader 2 cards and findings
3c5c433 2026-12-12 Claude Full review: record the commits the review is made against
b28d5c6 2026-12-12 Claude Apply eye and Sho review to chapters 1-52
4faa822 2026-12-12 Claude Eye and Sho review: PROMPT.md, expected Webnovel file count
9cde0af 2026-12-12 Claude Eye and Sho review: remove a stray Python cache file
268647a 2026-12-12 Claude Eye and Sho review: re-check leftovers, Satoshi's eight analyst years, Webnovel 095 title (253 fixes)
714ee5e 2026-12-12 Claude Eye and Sho review: D029-08, Takeda-sensei names Kiyose in the front row
71e6839 2026-12-12 Claude Eye and Sho review: fold in Ganesh's Dec 12 calls and the independent review's flags (223 fixes)
2b9f65d 2026-12-12 Claude Eye and Sho review: mark everything after Arc 3 as future, take the future bible lines out of the apply (199 fixes), rework the Washijo and Ikkei beats
01b37db 2026-12-12 Claude Eye and Sho review: Ikkei and Washijo are not rivals; beats now show each adding to Sho's growth
44247ed 2026-12-12 Claude Eye and Sho review: Washijo as Sho's power coach after the camp, and proposed beats for the Ikkei and Washijo rivalry
11ae826 2026-12-12 Claude Eye and Sho review: Sho is the main character; reword the spotlight findings to who loses what
bf25644 2026-12-12 Claude Eye and Sho review: answers to questions 1, 2 and 21, the Dec 12 decisions log, and the apply script and prompt
a66b36e 2026-12-12 Claude Eye and Sho review: fold in Ganesh's answers to questions 3 to 20
200d2eb 2026-12-12 Claude Eye and Sho review: revise the eye rule to Ganesh's Dec 12 notes, add Sho's player identity
d0cf584 2026-12-12 Claude Eye and Sho review: design, findings by chapter, tracker, summary
a9b516e 2026-12-12 Claude Eye and Sho review: reader file skeptical_fan.md
23403a9 2026-12-12 Claude Eye and Sho review: reader file sho_depth.md
32ab620 2026-12-12 Claude Eye and Sho review: reader file eye_tracker.md
c43e6fa 2026-12-12 Claude Eye and Sho review: reader file past_life.md
536a085 2026-12-12 Claude Eye and Sho review: start folder, note base commits
a582d53 2026-12-12 Claude PENDING_PASSES: add final Duet reader notes
ae9ce48 2026-12-12 Claude Merge branch 'claude/ecstatic-sagan-930qnw' of https://github.com/ganesh-329/second-serve into claude/ecstatic-sagan-930qnw
ac911b2 2026-12-12 Claude Ch 36: final reader notes (invitation reprint, Suga setup, Hanamaki tag)
bf98865 2026-12-12 Claude Ch 28: final reader notes (invitation reprint, Suga setup, Hanamaki tag)
6dbf37a 2026-12-12 Claude Ch 25: final reader notes (invitation reprint, Suga setup, Hanamaki tag)
dbb29d4 2026-12-12 Claude Add Duet prompt for the eye and Sho depth passes (Ganesh, Dec 12)
41dfebd 2026-12-12 Claude Ch 23: Sendai City Gymnasium line (Ganesh)
d65e17d 2026-12-12 Claude Ch 51: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
5c8de86 2026-12-12 Claude Ch 46: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
29b24be 2026-12-12 Claude Ch 33: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
9698adf 2026-12-12 Claude Ch 32: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
0ea37e8 2026-12-12 Claude Ch 29: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
46f8476 2026-12-12 Claude Ch 19: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
ae4077a 2026-12-12 Claude Ch 16: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
4807e53 2026-12-12 Claude Ch 15: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
05a3d29 2026-12-12 Claude Ch 13: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
92bf1d2 2026-12-12 Claude Ch 11: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
052e96f 2026-12-12 Claude Ch 4: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
84ae5ed 2026-12-12 Claude Ch 1: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
afeb03f 2026-12-12 Claude Ch 50: Kageyama at the set break, the quick that stopped (Ganesh)
8030cdb 2026-12-12 Claude Ch 51: plainer line on Bokuto's last ball (Ganesh)
dcc1bd9 2026-12-12 Claude Ch 50: Kageyama tries to praise Sho at the set break (Ganesh)
289384a 2026-12-12 Claude Ch 50: Kageyama gives Sho a note at the set break (Ganesh)
4410b14 2026-12-12 Claude Ch 51: Bokuto's shout shown by the gym turning (Ganesh)
64a583e 2026-12-12 Claude Ch 49: set-point thought, positive and canon-safe (Ganesh)
f542381 2026-12-12 Claude Remove settings box copies (not wanted in repo)
9cc64e8 2026-12-12 Claude Settings box text, Dec 12 (Instructions + What to work on)
60e00ff 2026-12-12 Claude Rule: fix with a story beat, not a patch (Ganesh, Dec 12); Arc 4 brief: Sho never sets
5f05159 2026-12-12 Claude Ch 48: clearer line from the pile (Ganesh)
40dfc93 2026-12-12 Claude Ch 49: Sho's opener to Ukai in plain words (Ganesh)
9d7ee29 2026-12-12 Claude PENDING_PASSES: add Duet batch 10 deferred notes
2b8330e 2026-12-12 Claude Ch 52: Duet reader batch 10 fixes
acac206 2026-12-12 Claude Ch 51: Duet reader batch 10 fixes
5d0da45 2026-12-12 Claude Ch 50: Duet reader batch 10 fixes
a1e6b78 2026-12-12 Claude Ch 49: Duet reader batch 10 fixes
7dd26e2 2026-12-12 Claude Ch 48: Duet reader batch 10 fixes
e603e5c 2026-12-12 Claude Duet review prompt: past decisions are evaluated, not exempt (Ganesh, Dec 12)
7b8704f 2026-12-12 Claude Duet review prompt: second risk review (git safety, decided items, Sho POV, Ganesh approves rule fixes) (Dec 12)
74f665f 2026-12-12 Claude webnovel.py is report-only: it lists differences for Claude Code to copy and never writes Webnovel files (Ganesh, Dec 12)
568a44c 2026-12-12 Claude webnovel.py: protect both ends of every Webnovel cut; build stops when an edit touches one (Ganesh, Dec 12)
fe64907 2026-12-12 Claude webnovel.py: warn when a Webnovel chapter falls outside 1,200 to 2,600 words
c63325e 2026-12-12 Claude Build Webnovel files from the book: webnovel.py (map/build/check) and sync rule (Ganesh, Dec 12)
9688566 2026-12-12 Claude WN: new quick kept in games (no ban)
6cec5f9 2026-12-12 Claude Ch 45: "screen time" (Ganesh)
3209406 2026-12-12 Claude Ch 43: "screen time" (Ganesh)
b5b8f33 2026-12-12 Claude Ch 45: cut the till comparison (Ganesh)
c358689 2026-12-12 Claude Ch 45: Ukai's rule no longer quoted (Ganesh)
d412869 2026-12-12 Claude Merge branch 'claude/ecstatic-sagan-930qnw' of https://github.com/ganesh-329/second-serve into claude/ecstatic-sagan-930qnw
f0c88ea 2026-12-12 Claude Ch 45: cut Ukai's rule backstory to one line (Ganesh)
cad2df8 2026-12-12 Claude Duet review prompt: note ch 48 line already fixed, recount caps (Dec 12)
997284e 2026-12-12 Claude Duet review prompt: fixes from a risk review (merge step, version stamp, no padding, history files, push failure) (Dec 12)
932c705 2026-12-12 Claude Duet review prompt: judge sentences by how easily they read, not length (Ganesh, Dec 12)
9f00d78 2026-12-12 Claude Merge branch 'claude/ecstatic-sagan-930qnw' of https://github.com/ganesh-329/second-serve into claude/ecstatic-sagan-930qnw
2047e2f 2026-12-12 Claude Ch 45: split Ukai's long rule sentence (Ganesh)
12f01d5 2026-12-12 Claude Duet review prompt: flag and split overlong chained sentences (Ganesh, Dec 12)
df68a59 2026-12-12 Claude Duet review prompt: fix must read better aloud; hunt recurring cringe patterns (Ganesh, Dec 12)
cb3ed96 2026-12-12 Claude Duet review prompt: remove style scoring (Part C), back to 8dc3362 (Ganesh, Dec 12)
dab3a01 2026-12-12 Claude Duet review prompt: style bands not 0-100, score never a target, rule changes only as proposals (Ganesh, Dec 12)
8382ce3 2026-12-12 Claude Duet review prompt: style and AI-pattern score per chapter (Ganesh, Dec 12)
8dc3362 2026-12-12 Claude Duet review prompt: Duet drafts every fix, maps findings to Webnovel files (Ganesh, Dec 12)
04e7a03 2026-12-12 Claude Duet review prompt: add original characters and a bible/rules audit; rename to DUET_FULL_REVIEW_PROMPT.md (Ganesh, Dec 12)
b8b46da 2026-12-12 Claude Character-voice prompt: per-chapter work lists, patterns and tracker so every finding is handled (Ganesh, Dec 12)
7c09cfe 2026-12-12 Claude Character-voice prompt: protect Sho and original characters (Ganesh, Dec 12)
360c753 2026-12-12 Claude Ch 48: Tanaka's hug line, quiet instead of shouted (Ganesh)
1bd9463 2026-12-12 Claude Add Duet character-voice review prompt (Ganesh, Dec 12)
```

### `duet/webnovel` (191 commits)

```
f77aefb 2026-12-16 Ganesh Krishna Record independent reading checkpoint for CONSOLIDATED.md
cb5087e 2026-12-16 Ganesh Krishna Reconcile rotation and evidence in ARC_3.md
17e71b0 2026-12-16 Ganesh Krishna Reconcile rotation and evidence in ARC_3.md
11dbe4c 2026-12-16 Ganesh Krishna Reconcile rotation and evidence in ARC_1.md
182210c 2026-12-16 Ganesh Krishna Record independent reading checkpoint for ARC_3.md
337b7b3 2026-12-16 Ganesh Krishna Record independent reading checkpoint for ARC_2.md
146d992 2026-12-16 Ganesh Krishna Reconcile rotation and evidence in ARC_1.md
adfcd1c 2026-12-16 Ganesh Krishna Record independent reading checkpoint for ARC_1.md
fc952fd 2026-12-16 Ganesh Krishna Record independent reading checkpoint for ARC1_007_015.md
193aecf 2026-12-16 Ganesh Krishna Record independent reading checkpoint for OPENING_001_006.md
3e0a17c 2026-12-16 Ganesh Krishna Record independent reading checkpoint for SOURCE_MAP.md
39cca16 2026-12-16 Ganesh Krishna Record independent reading checkpoint for INDEPENDENT_LEDGER.md
9f64d36 2026-12-16 Ganesh Krishna Initialize independent manuscript review records
33e8fb8 2026-12-16 Ganesh Krishna Add repository cleanup audit
1139b83 2026-12-16 Ganesh Krishna Align active instructions with December 14 CORE
b8eef03 2026-12-16 Ganesh Krishna Align active instructions with December 14 CORE
3341fd5 2026-12-15 Claude Webnovel: Sho's house is a twenty-minute walk (WN 001, 002, 020, 061)
9cb1f46 2026-12-15 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
c393ec6 2026-12-15 Claude Sho's house is a twenty-minute walk from school (ch 1, 9, 33)
1eee308 2026-12-14 Claude Merge branch 'claude/ecstatic-sagan-930qnw' into duet/webnovel
8ab9bef 2026-12-14 Claude Stronger chapter endings: cut six bedtime and notebook lines
de16f9c 2026-12-14 Claude Stronger chapter endings: cut six bedtime and notebook lines
7cdd62e 2026-12-14 Claude Merge branch 'claude/ecstatic-sagan-930qnw' into duet/webnovel
26884d1 2026-12-14 Claude Arc 3 summer on canon dates; Satoshi's jump 86 cm; family at the final only
da9f6fd 2026-12-14 Claude Arc 3 summer on canon dates; Satoshi's jump 86 cm
3e6fd50 2026-12-14 Claude Merge branch 'claude/ecstatic-sagan-930qnw' into duet/webnovel
381c80b 2026-12-14 Claude Story year to canon's 2012: ch 20 dateline, ch 52 fridge, July pencil mark, prelims in two weeks
c2bfb4e 2026-12-14 Claude Story year to canon's 2012; reach on canon's scale; Washijo and Ikkei beats 1, 3, 4
431ef9a 2026-12-14 Claude CORE (Dec 14) at the top of the upstream files; plan files brought in line: no eye images, reach rechecked at 188 cm, Arc 4 calendar matches the bible
3068f00 2026-12-14 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
81b4e16 2026-12-14 Claude Webnovel: copy the three clock cuts (WN 011, 012, 083)
9452824 2026-12-14 Claude Ganesh's answers to the fix-list questions: Japanese-words rule worded around culture (Golden Week, katsu pun) vs honorifics and set phrases; three small clock cuts (ch 5 Yamaguchi's question, ch 6 Daichi's long look, ch 44 Kuroo turning)
a1e2e13 2026-12-14 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
ad0432a 2026-12-14 Claude Webnovel: copy the Dec 14 editor review fixes (WN 010, 013, 017, 018, 023, 041, 044, 046, 052, 066, 077, 081, 082, 083, 088, 089, 092, 096, 099; glossary: decoy, freak quick, V.League)
f973282 2026-12-14 Claude Editor review fixes (Dec 14): eye per CORE (ch 5 freeze, ch 43-44 stamina cost, ch 51 failed ask, ch 52 Mio's note), five last lines back to their owners, ch 49 nod cut, ch 9 score, slips, glossary (decoy, freak quick, V.League), Japanese-words rule: keep a balance
aec5b2a 2026-12-14 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
2a1fab4 2026-12-14 Claude Mirror ch 52 'came around' fix to webnovel
a3abdfa 2026-12-14 Claude Light check after the Duet reviews: Dec 12 rules (chained sentences, shouting) in every rule file, handoff and prompt point to Arc 4, review trackers closed, ch 52 'around', ch 44 Continuity note settled
0627366 2026-12-12 Claude Mirror Sho 187 cm height pass and the June door-frame mark to webnovel
b74b69c 2026-12-12 Claude Sho 187 cm (1 under Tsukishima): heights in ch 1-52, Tsukishima looks down by manner, Dad's June door-frame mark in ch 35, Aug mark 188
c524760 2026-12-12 Claude Arc 4 food plan beat: Sho knows the plan and politely asks Mom for help with it; plan itself left open
18cd739 2026-12-12 Claude Log Arc 4 food plan beat: Sho asks Mom for a months-long food plan after the Tokyo camp
2ed73a5 2026-12-12 Claude Bible and plans: Sho's height plan (187 in April, 190 at nationals), Arc 4 home and health notes, training research to-do
eb4e18d 2026-12-12 Claude Mirror the reader recheck fixes and Nekomata's wish from the book
e734df2 2026-12-12 Claude Chapter pass: reader recheck fixes and Nekomata's wish closer to canon
98b6830 2026-12-12 Claude Bible: player height log (start, after Arc 3, nationals) and Karasuno roster heights checked against the wiki
688fe5d 2026-12-12 Claude Full review chapter pass: tracker, statuses, loop state, bible note
b8f1134 2026-12-12 Claude Full review chapter pass: mirror Ganesh's calls
c9aa298 2026-12-12 Claude Full review chapter pass: Ganesh's calls, Continuity quote updates, bible moonrise line
c421ba2 2026-12-12 Claude Full review chapter pass: mirror the drafted fixes
7607ad0 2026-12-12 Claude Full review chapter pass: apply the drafted V and R077-R165 fixes
02e41f3 2026-12-12 Claude Rule and plan files: apply full review findings R001-R018, R046-R076 and Ganesh's Dec 12 calls
f81f55b 2026-12-12 Claude Story bible: apply full review findings and Ganesh's Dec 12 answers
c276f8d 2026-12-12 Claude Full review: summary, readme, loop state done
62f29bd 2026-12-12 Claude Full review: patterns
9bd9796 2026-12-12 Claude Full review: rules audit and audit
1038204 2026-12-12 Claude Full review: merged findings, by_chapter, tracker, webnovel map
1bbbdaa 2026-12-12 Claude Full review: loop state, merge in progress
7fbb1ce 2026-12-12 Claude Full review: loop state, wave 2 started
1bbde45 2026-12-12 Claude Full review: loop state
7772004 2026-12-12 Claude Full review: reader 4 cards and findings
fcdcedb 2026-12-12 Claude Full review: reader 1 cards and findings
4ab416d 2026-12-12 Claude Full review: reader 5 cards and findings
5e66b85 2026-12-12 Claude Full review: reader 3 cards and findings
5e109b2 2026-12-12 Claude Full review: reader 2 cards and findings
3c5c433 2026-12-12 Claude Full review: record the commits the review is made against
d79734a 2026-12-12 Claude Apply eye and Sho review to the webnovel chapters
b28d5c6 2026-12-12 Claude Apply eye and Sho review to chapters 1-52
4faa822 2026-12-12 Claude Eye and Sho review: PROMPT.md, expected Webnovel file count
9cde0af 2026-12-12 Claude Eye and Sho review: remove a stray Python cache file
268647a 2026-12-12 Claude Eye and Sho review: re-check leftovers, Satoshi's eight analyst years, Webnovel 095 title (253 fixes)
714ee5e 2026-12-12 Claude Eye and Sho review: D029-08, Takeda-sensei names Kiyose in the front row
71e6839 2026-12-12 Claude Eye and Sho review: fold in Ganesh's Dec 12 calls and the independent review's flags (223 fixes)
2b9f65d 2026-12-12 Claude Eye and Sho review: mark everything after Arc 3 as future, take the future bible lines out of the apply (199 fixes), rework the Washijo and Ikkei beats
01b37db 2026-12-12 Claude Eye and Sho review: Ikkei and Washijo are not rivals; beats now show each adding to Sho's growth
44247ed 2026-12-12 Claude Eye and Sho review: Washijo as Sho's power coach after the camp, and proposed beats for the Ikkei and Washijo rivalry
11ae826 2026-12-12 Claude Eye and Sho review: Sho is the main character; reword the spotlight findings to who loses what
bf25644 2026-12-12 Claude Eye and Sho review: answers to questions 1, 2 and 21, the Dec 12 decisions log, and the apply script and prompt
a66b36e 2026-12-12 Claude Eye and Sho review: fold in Ganesh's answers to questions 3 to 20
200d2eb 2026-12-12 Claude Eye and Sho review: revise the eye rule to Ganesh's Dec 12 notes, add Sho's player identity
d0cf584 2026-12-12 Claude Eye and Sho review: design, findings by chapter, tracker, summary
a9b516e 2026-12-12 Claude Eye and Sho review: reader file skeptical_fan.md
23403a9 2026-12-12 Claude Eye and Sho review: reader file sho_depth.md
32ab620 2026-12-12 Claude Eye and Sho review: reader file eye_tracker.md
c43e6fa 2026-12-12 Claude Eye and Sho review: reader file past_life.md
536a085 2026-12-12 Claude Eye and Sho review: start folder, note base commits
a582d53 2026-12-12 Claude PENDING_PASSES: add final Duet reader notes
8814da2 2026-12-12 Claude WN: final reader notes (invitation reprint, Suga setup, Hanamaki tag)
fbb955f 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
ae9ce48 2026-12-12 Claude Merge branch 'claude/ecstatic-sagan-930qnw' of https://github.com/ganesh-329/second-serve into claude/ecstatic-sagan-930qnw
ac911b2 2026-12-12 Claude Ch 36: final reader notes (invitation reprint, Suga setup, Hanamaki tag)
bf98865 2026-12-12 Claude Ch 28: final reader notes (invitation reprint, Suga setup, Hanamaki tag)
6dbf37a 2026-12-12 Claude Ch 25: final reader notes (invitation reprint, Suga setup, Hanamaki tag)
dbb29d4 2026-12-12 Claude Add Duet prompt for the eye and Sho depth passes (Ganesh, Dec 12)
7b9d458 2026-12-12 Claude WN: Sendai City Gymnasium line
f8e673c 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
41dfebd 2026-12-12 Claude Ch 23: Sendai City Gymnasium line (Ganesh)
f75e2e7 2026-12-12 Claude WN: Satoshi's gym memories in Sendai
4025bad 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
d65e17d 2026-12-12 Claude Ch 51: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
5c8de86 2026-12-12 Claude Ch 46: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
29b24be 2026-12-12 Claude Ch 33: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
9698adf 2026-12-12 Claude Ch 32: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
0ea37e8 2026-12-12 Claude Ch 29: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
46f8476 2026-12-12 Claude Ch 19: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
ae4077a 2026-12-12 Claude Ch 16: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
4807e53 2026-12-12 Claude Ch 15: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
05a3d29 2026-12-12 Claude Ch 13: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
92bf1d2 2026-12-12 Claude Ch 11: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
052e96f 2026-12-12 Claude Ch 4: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
84ae5ed 2026-12-12 Claude Ch 1: Satoshi's gym memories in Sendai, Osaka only his home (Ganesh)
01ba8f8 2026-12-12 Claude WN 095: Kageyama at the set break
ea94ba9 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
afeb03f 2026-12-12 Claude Ch 50: Kageyama at the set break, the quick that stopped (Ganesh)
994610e 2026-12-12 Claude WN: Bokuto's last ball line
79bceb7 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
8030cdb 2026-12-12 Claude Ch 51: plainer line on Bokuto's last ball (Ganesh)
3de6790 2026-12-12 Claude WN 095: Kageyama's 'fine'
aef1bc7 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
dcc1bd9 2026-12-12 Claude Ch 50: Kageyama tries to praise Sho at the set break (Ganesh)
0e6c665 2026-12-12 Claude WN: Kageyama's note at the set break
aaf727a 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
289384a 2026-12-12 Claude Ch 50: Kageyama gives Sho a note at the set break (Ganesh)
d67b34b 2026-12-12 Claude WN: Bokuto's shout
760e35f 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
4410b14 2026-12-12 Claude Ch 51: Bokuto's shout shown by the gym turning (Ganesh)
07160e4 2026-12-12 Claude WN 093: set-point thought
19d7c0b 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
64a583e 2026-12-12 Claude Ch 49: set-point thought, positive and canon-safe (Ganesh)
f542381 2026-12-12 Claude Remove settings box copies (not wanted in repo)
9cc64e8 2026-12-12 Claude Settings box text, Dec 12 (Instructions + What to work on)
60e00ff 2026-12-12 Claude Rule: fix with a story beat, not a patch (Ganesh, Dec 12); Arc 4 brief: Sho never sets
f841f2a 2026-12-12 Claude WN 091: line from the pile
6a52587 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
5f05159 2026-12-12 Claude Ch 48: clearer line from the pile (Ganesh)
e82b6a7 2026-12-12 Claude WN 092: Sho's opener to Ukai
0cf9abe 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
40dfc93 2026-12-12 Claude Ch 49: Sho's opener to Ukai in plain words (Ganesh)
9d7ee29 2026-12-12 Claude PENDING_PASSES: add Duet batch 10 deferred notes
24c6cc9 2026-12-12 Claude WN 091-099: Duet reader batch 10 fixes
e0a2790 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
2b8330e 2026-12-12 Claude Ch 52: Duet reader batch 10 fixes
acac206 2026-12-12 Claude Ch 51: Duet reader batch 10 fixes
5d0da45 2026-12-12 Claude Ch 50: Duet reader batch 10 fixes
a1e6b78 2026-12-12 Claude Ch 49: Duet reader batch 10 fixes
7dd26e2 2026-12-12 Claude Ch 48: Duet reader batch 10 fixes
e603e5c 2026-12-12 Claude Duet review prompt: past decisions are evaluated, not exempt (Ganesh, Dec 12)
7b8704f 2026-12-12 Claude Duet review prompt: second risk review (git safety, decided items, Sho POV, Ganesh approves rule fixes) (Dec 12)
74f665f 2026-12-12 Claude webnovel.py is report-only: it lists differences for Claude Code to copy and never writes Webnovel files (Ganesh, Dec 12)
568a44c 2026-12-12 Claude webnovel.py: protect both ends of every Webnovel cut; build stops when an edit touches one (Ganesh, Dec 12)
fe64907 2026-12-12 Claude webnovel.py: warn when a Webnovel chapter falls outside 1,200 to 2,600 words
12eb124 2026-12-12 Claude WN: rebuilt from the book with webnovel.py
4eeaf0a 2026-12-12 Claude Merge branch 'claude/ecstatic-sagan-930qnw' of https://github.com/ganesh-329/second-serve into duet/webnovel
c63325e 2026-12-12 Claude Build Webnovel files from the book: webnovel.py (map/build/check) and sync rule (Ganesh, Dec 12)
c58790d 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
7d6d7be 2026-12-12 Claude WN: new quick kept in games (no ban)
9688566 2026-12-12 Claude WN: new quick kept in games (no ban)
92f745b 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
948ff7a 2026-12-12 Claude WN: screen time
6cec5f9 2026-12-12 Claude Ch 45: "screen time" (Ganesh)
3209406 2026-12-12 Claude Ch 43: "screen time" (Ganesh)
21a286f 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
b6e9fed 2026-12-12 Claude WN 085: till comparison cut
b5b8f33 2026-12-12 Claude Ch 45: cut the till comparison (Ganesh)
98f9bb0 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
230f42b 2026-12-12 Claude WN 085: Ukai's rule line
c358689 2026-12-12 Claude Ch 45: Ukai's rule no longer quoted (Ganesh)
0cb9241 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
1d546bc 2026-12-12 Claude WN 085: Ukai's rule line
d412869 2026-12-12 Claude Merge branch 'claude/ecstatic-sagan-930qnw' of https://github.com/ganesh-329/second-serve into claude/ecstatic-sagan-930qnw
f0c88ea 2026-12-12 Claude Ch 45: cut Ukai's rule backstory to one line (Ganesh)
cad2df8 2026-12-12 Claude Duet review prompt: note ch 48 line already fixed, recount caps (Dec 12)
997284e 2026-12-12 Claude Duet review prompt: fixes from a risk review (merge step, version stamp, no padding, history files, push failure) (Dec 12)
932c705 2026-12-12 Claude Duet review prompt: judge sentences by how easily they read, not length (Ganesh, Dec 12)
75eb5e2 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
7b68175 2026-12-12 Claude WN: Ukai's rule sentence split
9f00d78 2026-12-12 Claude Merge branch 'claude/ecstatic-sagan-930qnw' of https://github.com/ganesh-329/second-serve into claude/ecstatic-sagan-930qnw
2047e2f 2026-12-12 Claude Ch 45: split Ukai's long rule sentence (Ganesh)
12f01d5 2026-12-12 Claude Duet review prompt: flag and split overlong chained sentences (Ganesh, Dec 12)
df68a59 2026-12-12 Claude Duet review prompt: fix must read better aloud; hunt recurring cringe patterns (Ganesh, Dec 12)
cb3ed96 2026-12-12 Claude Duet review prompt: remove style scoring (Part C), back to 8dc3362 (Ganesh, Dec 12)
dab3a01 2026-12-12 Claude Duet review prompt: style bands not 0-100, score never a target, rule changes only as proposals (Ganesh, Dec 12)
8382ce3 2026-12-12 Claude Duet review prompt: style and AI-pattern score per chapter (Ganesh, Dec 12)
8dc3362 2026-12-12 Claude Duet review prompt: Duet drafts every fix, maps findings to Webnovel files (Ganesh, Dec 12)
04e7a03 2026-12-12 Claude Duet review prompt: add original characters and a bible/rules audit; rename to DUET_FULL_REVIEW_PROMPT.md (Ganesh, Dec 12)
b8b46da 2026-12-12 Claude Character-voice prompt: per-chapter work lists, patterns and tracker so every finding is handled (Ganesh, Dec 12)
7c09cfe 2026-12-12 Claude Character-voice prompt: protect Sho and original characters (Ganesh, Dec 12)
c4e0e44 2026-12-12 Claude Merge remote-tracking branch 'origin/claude/ecstatic-sagan-930qnw' into duet/webnovel
e523e9e 2026-12-12 Claude WN 091: Tanaka's hug line
360c753 2026-12-12 Claude Ch 48: Tanaka's hug line, quiet instead of shouted (Ganesh)
1bd9463 2026-12-12 Claude Add Duet character-voice review prompt (Ganesh, Dec 12)
```

## Files outside webnovel/ and reviews/ that differ between the branches

```
planning/publishing/DUET_DEC17_TASKS_PROMPT.md | 182 -------------------------
 1 file changed, 182 deletions(-)
```

Result: as expected. The only difference is this run's prompt, `planning/publishing/DUET_DEC17_TASKS_PROMPT.md`, which is only on main. No other file differs.
