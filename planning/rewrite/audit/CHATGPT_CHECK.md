# ChatGPT review check (prompt 03, Step 1)

1. 108 claims checked: SS-001 to SS-070 and 38 unnumbered ones from the arc reports and ledgers (U-01 to U-17, U-30 to U-50).
2. Confirmed hole: 35. Unexplained: 12. Together 47: Major 1, Minor 36, Cosmetic 10.
3. Already fixed by prompt 02: 3 (SS-006 dig and set = B10, 3c3231f; SS-025 Ukai's reason at 17-20 = B17, e2f8d90; U-39 the sink trade = B16, 7e11b07).
4. Not a hole: 43 (the text already explains it, or ChatGPT misread a scene).
5. Preference: 15 (taste, not logic). ChatGPT's own labels ("Major", "Strongly supported") were ignored; every verdict rests on the current text, quoted with line numbers.

Every quote below was checked against the book by script (284 quotes, 0 misses). Score logs: `planning/rewrite/audit/logs/`. Webnovel numbers are the current files on duet/webnovel; ChatGPT's "Sho" is Nagi.

## Part 1: SS-001 to SS-035, U-01 to U-17

Checked against the current book (arc1.md, arc2.md, arc3.md after prompt 02). ChatGPT's labels were ignored. Every verdict below rests on the current text.

### Counts

By verdict (52 items: 35 SS, 17 U):

| verdict | SS | U | total |
|---|---|---|---|
| Confirmed hole | 19 | 1 | 20 |
| Unexplained | 5 | 2 | 7 |
| Already fixed | 2 | 0 | 2 |
| Not a hole | 4 | 14 | 18 |
| Preference | 5 | 0 | 5 |

By severity (Confirmed hole and Unexplained only, 27 items): Major 1, Minor 18, Cosmetic 8.

U-02 is the same problem as SS-002, found by ChatGPT a second time in its ledger. Counted once in each list.

### Root causes (grouped)

- RC1 Prop continuity after a trim: SS-001, SS-012.
- RC2 The 2012 re-dating changed anchor dates, but relative counts ("a week", "three weeks", "last week") were not rechecked: SS-002, SS-021, SS-033, U-02.
- RC3 A character states knowledge the page never gave him, or the timing of the knowledge drifts between two chapters: SS-005, SS-013, SS-016, SS-023, SS-029, SS-031.
- RC4 Rally and score bookkeeping in prose (who served, who sided out, how many jumps, how many marks): SS-009, SS-010, SS-017, SS-024, SS-026, SS-035.
- RC5 Manga slow motion made literal in prose time or distance: SS-007, SS-015, SS-027.
- RC6 Canon beat copied without adjusting for Nagi's presence or for the fic's own setup: SS-019, SS-034.
- RC7 Real-world medical practice: SS-028.
- RC8 A quoted message drifts from its full text: SS-030.
- RC9 A planted follow-up never paid off: U-11.
- RC10 Rule research gap (roster size): U-17.

### Table

| ID | Webnovel file | book ch | ChatGPT's claim in one line | verdict | evidence (line refs) | root cause | severity | fix idea (touches) |
|---|---|---|---|---|---|---|---|---|
| SS-001 | 003 | 1 | The ball is in the hedge, then under his arm, then picked out of the hedge again. | Confirmed hole | arc1.md:461, 473, 477 | RC1 | Cosmetic | Cut "and the ball under one of them" from the Mio window beat (ch1, WN 003). |
| SS-002 | 001, 004, 013, 036 | 1, 2, 6, 21 | Ch1 "first week of the new school year" clashes with the form coming home "on Friday" and other relative dates. | Confirmed hole | arc1.md:11, 35, 620, 2879; arc2.md:353 | RC2 | Minor | Make ch1 the second week (Mon Apr 9): header says second week of club recruitment, Mio says "Golden Week's in two weeks" (ch1, ch6, WN 001, 013, bible Calendar). |
| SS-003 | 005 | 2 | "Tomorrow, Kageyama was going to ask for his match" repeats a line just said. | Preference | arc1.md:948, 1012 | - | - | - |
| SS-004 | 004, 006 | 2, 3 | Kageyama refuses to toss to Hinata, then tosses to Nagi; motive unclear. | Not a hole | arc1.md:1122, 1140 | - | - | - |
| SS-005 | 006, 007 | 3 | Suga says "I watched you see them, this morning" but arrived after the only Kageyama toss. | Confirmed hole | arc1.md:1180, 1246, 1170, 1340 | RC3 | Minor | Suga is at the door earlier and sees the one toss, or he cites what he did see (ch3, WN 006, 007). |
| SS-006 | 009 | 4 | Kageyama digs and then sets the same ball (double contact). | Already fixed | B10, commit 3c3231f; arc1.md:1944 | - | - | - |
| SS-007 | 010 | 5 | Nagi covers half the back court from a frozen start before the ball lands. | Confirmed hole | arc1.md:2216, 2220, 2226 | RC5 | Minor | He gets two or three steps and the ball lands well beyond him; keep the miss (ch5, WN 010). |
| SS-008 | 010 | 5 | "He saw it a beat before Kageyama did" claims to read Kageyama's mind. | Preference | arc1.md:2332, 2336 | - | - | - |
| SS-009 | 010 | 5 | Tsukishima's side is receiving, then Nagi's side attacks with no ball sent back. | Unexplained | arc1.md:2330 | RC4 | Minor | One clause: Tsukishima's side sends a free ball back over and Nagi's side passes it (ch5, WN 010). |
| SS-010 | 017 | 9 | The pale boy "went up late", then "hadn't gone up once". | Confirmed hole | arc1.md:3788, 3800 | RC4 | Cosmetic | "and the boy had gone up once, late" (ch9, WN 017). |
| SS-011 | 016 | 8 | Set 1 score path to 10-25 may not fit the serve order. | Not a hole | arc1.md:3581, 3674; rotation.py log | - | - | - |
| SS-012 | 020 | 10 | Takeda holds the notebook shut, then "closed the notebook". | Confirmed hole | arc1.md:4303, 4313 | RC1 | Cosmetic | Takeda opens the notebook mid-speech to check a word (ch10, WN 020). |
| SS-013 | 026 | 13 | Hinata learns of "ACE" from Tanaka, but he heard Daichi read it in ch2. | Confirmed hole | arc1.md:552, 554, 5786 | RC3 | Minor | Hinata shouts it for Noya: "Noya-senpai! Kiyose wrote ACE!" (ch13, WN 026). |
| SS-014 | 026 | 13 | The cart wheel catches so Nagi can overhear: contrived. | Preference | arc1.md:5836, 5852 | - | - | - |
| SS-015 | 028, 029 | 14, 15 | Suga holds the ball at the top of the set while people shout: a catch. | Confirmed hole | arc1.md:6332, 6359, 6371, 6373, 6379, 6383, 7518; arc2.md:6292 | RC5 | Minor | Shouts land while the ball is falling and Suga's hands wait under it; Kenma waits under the ball longer, never holds it (ch14, ch15, ch18, ch36, WN 028, 029, 033, 064, Continuity notes). |
| SS-016 | 029 | 15 | Kageyama says Hinata has "never been blocked" on his sets; Tsukishima blocked him three times in ch4. | Confirmed hole | arc1.md:6511, 1942, 1960, 1980 | RC3 | Minor | "Not once since the quick." (ch15, WN 029). |
| SS-017 | 027 | 14 | Noya's place in the Neighborhood rotation may break libero rules. | Confirmed hole | arc1.md:6018, 6080, 6082, 6084, 6128; rotation.py log | RC4 | Cosmetic | Put Nagi's second roll and Noya's dig in the rally that ends 1-3, before the rotation (ch14, Continuity, WN 027). |
| SS-018 | 029 | 15 | "In set 2, at 2-2" is unclear about which rally. | Not a hole | arc1.md:6485, 6523 | - | - | - |
| SS-019 | 032 | 17 | Noya makes Asahi apologize "for taking his spot", but the spot was Nagi's against Seijoh. | Unexplained | arc1.md:7101, 7105, 7117, 7153 | RC6 | Minor | Asahi bows to Ennoshita, then turns to Nagi; Nagi: "It was Ennoshita-san's first." (ch17, WN 032). |
| SS-020 | 034 | 19 | "That one was theirs" labels whose moment it is again; repeated pattern. | Preference | arc1.md:7929 | - | - | - |
| SS-021 | 036 | 21 | Shimada saw Nagi skip warm-up "last week", but last Sunday was the camp. | Confirmed hole | arc2.md:353, 413, 531 | RC2 | Cosmetic | "I saw you skip it last time." (ch21, WN 036). |
| SS-022 | 040 | 23 | Set 2 sub and rotation at 22-13 may not fit. | Not a hole | arc2.md:1503; rotation.py log | - | - | - |
| SS-023 | 042 | 24 | Nagi says he saw the late blocker "twice upstairs", but the upstairs scene shows no such thing. | Unexplained | arc2.md:1807, 1403 | RC3 | Minor | One upstairs line where the outside blocker lags when the middle runs right (ch23, WN 040). |
| SS-024 | 046, 049 | 26, 28 | Kageyama's serve goes out, then "Seijoh sided out"; Karasuno wins on Hanamaki's serve, then "kept the serve". | Confirmed hole | arc2.md:2745, 2749, 3412, 3416 | RC4 | Cosmetic | "Seijoh scored on the next rally" and "Karasuno won the serve back" (ch26, ch28, WN 046, 049). |
| SS-025 | 050 | 28 | Ukai's reason for putting Nagi on is thin. | Already fixed | B17, commit e2f8d90 (plus 575f705); arc2.md:3506, 3518, 3520 | - | - | - |
| SS-026 | 050 | 28 | "I need your arm in two rotations", but he reaches the front row after one. | Confirmed hole | arc2.md:3506, 3605, 3896 | RC4 | Minor | "I need your arm next rotation" (ch28, WN 050). |
| SS-027 | 052 | 29 | Seeing double, he hits the outer fingertips of a hand. | Unexplained | arc2.md:3749, 3765, 3767, 3783 | RC5 | Minor | One beat where he shuts one eye at the top, or the two hands come together as he jumps (ch29, WN 052). |
| SS-028 | 052, 055, 059 | 29, 30, 32 | Head forward, then "Lie down"; a bad headache and they wait three hours instead of going to a hospital. | Confirmed hole | arc2.md:3833, 4259, 4285, 4257, 5032 | RC7 | Minor | Nurse: "Sit up. Lean forward. Keep pinching." Then he lies with the cold pack after the bleed stops; one line that the nurse phoned the Sunday duty eye clinic (ch30, ch32, WN 055, 059). |
| SS-029 | 057, 060 | 31, 33 | In ch31 Nagi sees the blockers watch Hinata's feet before the serve, but in ch33 he says he saw it "one second before. Too late to say." | Confirmed hole | arc2.md:4804, 4806, 4812, 4816, 5318, 5324 | RC3 | Major | In ch31 the eyes switch to the feet as the pass goes up (Oikawa's talk stays before the serve), so ch31 matches ch33 (ch31, ch33, Continuity, WN 057, 060). |
| SS-030 | 063, 064 | 35, 36 | The message mentions exams but Nagi says it didn't; ch35's quoted words are missing from the message. | Confirmed hole | arc2.md:6239, 6272, 6274, 6316 | RC8 | Minor | Ch35 gives the gist without italics; Nagi: "Only that it's after exams." (ch35, ch36, WN 063, 064). |
| SS-031 | 004, 064 | 2, 36 | "The math had come back with everything else", but in ch2 he couldn't solve it. | Confirmed hole | arc1.md:624; arc2.md:6346 | RC3 | Minor | "The math he'd fought back into since April" (ch36, WN 064). |
| SS-032 | 053 | 30 | A spectator reads the hand feint after it was already explained. | Preference | arc2.md:4037 | - | - | - |
| SS-033 | 066 | 37 | "Three weeks after Seijoh" clashes with the Monday deadlines that lead into ch37. | Confirmed hole | arc3.md:5, 17, 19, 49; arc2.md:6037, 6416, 6436 | RC2 | Minor | Make ch36's deadline "the Monday before exam week", keep Nagi on light work two more weeks, "for two weeks the net had stayed rolled up" (ch35, ch36, ch37, WN 063 to 066, bible Calendar). |
| SS-034 | 064 | 36 | "If you fail ... you don't come to Tokyo", yet Hinata and Kageyama fail and come. | Unexplained | arc2.md:6394; arc3.md:595, 866 | RC6 | Minor | Takeda wins a softer condition: a passed make-up counts if a family drives them down (ch36 or ch38, WN 064, 068, 069). |
| SS-035 | 067, 069 | 37, 38 | 38 minus eight is 30, still a pass; Yachi joins at practice on a week the gym is locked. | Confirmed hole | arc2.md:6400; arc3.md:263, 269, 455, 465, 485 | RC4 | Cosmetic | "Nine more marks wrong"; "the gym was locked from Tuesday" (ch37, ch38, WN 067, 069). |
| U-01 | 001 | 1 | Satoshi's death scene may be treated as witnessed. | Not a hole | arc1.md:107, 111 | - | - | - |
| U-02 | 001 | 1 | The form came home "Friday" before the first week of school. | Confirmed hole | see SS-002 | RC2 | Minor | Same fix as SS-002. |
| U-03 | 001, 004 | 1, 2 | Gym access before he has joined. | Not a hole | arc1.md:257, 530 | - | - | - |
| U-04 | 002, 003 | 1 | Which ball he trains with at night (a second ball?). | Not a hole | arc1.md:261, 433 | - | - | - |
| U-05 | 002 | 1 | Home in twelve minutes is fast. | Not a hole | arc1.md:267 | - | - | - |
| U-06 | 005 | 2 | Evening clock: 6:00 plus extra passing, mopping and watching by 7 is tight. | Not a hole | arc1.md:870, 920, 968, 974 | - | - | - |
| U-07 | 002, 005 | 1, 2 | Hinata's whole head above the net may be impossible. | Not a hole | arc1.md:241, 962 | - | - | - |
| U-08 | 013, 020, 034 | 6, 10, 19 | Track Mio's pudding bet inventory. | Not a hole | arc1.md:2855, 4521, 4525, 8003 | - | - | - |
| U-09 | 001, 013, 022 | 1, 6, 11 | Knee: "two months later" versus "three months of a sore knee". | Not a hole | arc1.md:83, 2921, 4987 | - | - | - |
| U-10 | 022, 023 | 11, 12 | Daichi drill counts 4 of 10, then 11 of 30, are not comparable. | Not a hole | arc1.md:4865, 5114, 5116 | - | - | - |
| U-11 | 026 | 13 | Ukai's "Ask me again Wednesday" is never followed up. | Unexplained | arc1.md:5772, 5778, 5963 | RC9 | Cosmetic | One line on that Wednesday where Ukai checks the landings (ch15 or ch16, WN 030 or 031). |
| U-12 | 036 | 21 | Sunday sessions with Yamaguchi clash with Nagi's Sunday rest. | Not a hole | arc2.md:353 | - | - | - |
| U-13 | 034 | 19 | The Nekoma eye firing in ch19 shows no cost. | Not a hole | arc1.md:7837, 7572; arc2.md:5098 | - | - | - |
| U-14 | 029, 035 | 15, 20 | Asahi bun count: two by ch15, then "That's three". | Not a hole | arc1.md:6701; arc2.md:263 | - | - | - |
| U-15 | 054, 058 | 30, 32 | Mio counts six more points, Nagi says eleven rallies. | Not a hole | arc2.md:3587, 4079, 4950, 4952 | - | - | - |
| U-16 | 059 | 32 | "Four times since April" versus the number of eye firings on the page. | Not a hole | arc2.md:5098, 1715; arc1.md:2368, 7542, 7837 | - | - | - |
| U-17 | 032 | 17 | Thirteen jerseys, but a tournament roster may allow only twelve. | Unexplained | arc1.md:7175, 7197; RULES_2012.md:51 | RC10 | Minor | [unsure of the 2012 Miyagi rule] One line before the prelims that Takeda registered twelve and Narita sits in the stands in his jersey, or confirm the rule allows thirteen (ch22 or ch23, WN 037 or 038). |

### Details

### SS-001
arc1.md:461 "when he turned to pick up the ball from the hedge, the window above his mother's was open too."
arc1.md:473 "with his red arms and the ball under one of them"
arc1.md:477 "He picked the ball out of the hedge and went in by the back door."
He turns to pick it up, Mio speaks, and the ball is already under his arm, then it is back in the hedge. Small prop slip.

### SS-002
arc1.md:11 "Club recruitment week, the first week of the new school year."
arc1.md:35 "The entry form had come home in his bag on Friday"
arc1.md:620 "It was the same school as yesterday"
arc1.md:2879 "Golden Week's in three weeks," (Saturday of the 3v3, ch6)
arc2.md:353 "at the end of the Neighborhood Association match, the week before Golden Week."
School starts Monday Apr 2, 2012 (bible Calendar; planning/arc4/10_structure.md:39) and Golden Week starts Sat Apr 28. If ch1 is Apr 2, the form cannot have come home "on Friday" (no school yet), and the Neighborhood match two weeks after ch1 (arc1.md:6206 "You've been here two weeks.") falls on Apr 16, which is not "the week before Golden Week". If ch1 is Apr 9, the header's "first week" and Mio's "three weeks" (from Apr 14, it is two weeks) fail. One anchor has to move.

### SS-003
arc1.md:948 "We're going to ask for a match," Kageyama said. "Tomorrow."
arc1.md:1012 "Tomorrow, Kageyama was going to ask for his match."
The second line closes the chapter as Nagi's thought. Repetition by design. Taste call.

### SS-004
arc1.md:1122 "In a match, I toss to whoever's going to win us the point. That's not you. Not till you can receive."
arc1.md:1140 "Fine. Watch, Hinata."
Kageyama's rule is about matches. The toss to Nagi is a demonstration aimed at Hinata. Motive is on the page.

### SS-005
arc1.md:1180 "It's only 5:15. Practice doesn't start till seven."
arc1.md:1170 "He took Hinata to the far court and started hitting balls at him, hard, one after another."
arc1.md:1246 "Sugawara found them at 5:40."
arc1.md:1340 "You saw them. I watched you see them, this morning."
The only Kageyama set to Nagi comes before 5:15. After it Kageyama only hits receives at Hinata. Suga arrives at 5:40 and morning practice is "the four of them" (arc1.md:1322). Suga has no vantage for the claim.

### SS-006
Already fixed in prompt 02, B10, commit 3c3231f. Now:
arc1.md:1944 "where Tanaka dug it to the net. Kageyama set Hinata."

### SS-007
arc1.md:2216 "Nagi was in the back right corner" ... "For a long second his legs didn't move." ... "sprinting left along the back line toward the empty corner."
arc1.md:2220 "and hit the floor two meters short of Nagi's arms."
arc1.md:2226 "halfway across the back court, a long way from where he'd started."
[estimate] A back court is 9 m wide. From the back right corner to "two meters short" of the back left corner is about 5 m, from a standstill, after a frozen beat, during a quick set (the ball is in the air for well under a second after the hit). The freeze is slowed time in narration; the distance is real time.

### SS-008
arc1.md:2332 "He saw it a beat before Kageyama did."
arc1.md:2336 "Kageyama saw it too."
Close third person with an inference from Kageyama's set. Taste call.

### SS-009
arc1.md:2330 "Tanaka served it in, and Nagi, from the back, watched Tsukishima's feet at the net while the ball was in the air." ... "Then, as the pass came up, a whole step, toward wherever Hinata was going to be."
Tanaka serves to Tsukishima's side, so Tsukishima's side passes. Then Nagi's side (Kageyama, Tanaka) attacks into "the open court where Tsukishima wasn't" (arc1.md:2336). The ball never crosses back. Nagi is also on Tsukishima's side in this 3v3 set; the text reads as if he is watching Tsukishima's feet "at the net" while his own team passes. [unsure] whether the sides were swapped for set 2; either way the return is missing.

### SS-010
arc1.md:3788 "The pale boy went up late, and not very high"
arc1.md:3800 "He'd gone up three times in that rally, and the boy hadn't gone up once"

### SS-011
arc1.md:3581 "At 10-24, Karasuno got the serve back on a Tanaka spike off the block"
arc1.md:3674 Continuity gives the order "Kageyama, Tanaka, Tsukishima, Daichi, Nagi, Hinata."
rotation.py, log planning/rewrite/audit/logs/ss011_ch8_set1.log, with the unknown rallies filled: "1 order(s) of the unknown rallies fit every check." Last rally: " 35. A Hinata       serves, B wins   10-25  side out", "set to Seijoh at 10-25". The path fits.

### SS-012
arc1.md:4303 "He was holding his notebook shut against his chest."
arc1.md:4313 "Before Takeda-sensei closed the notebook, Nagi saw a word on the open page"

### SS-013
arc1.md:552 "'Ace.'"
arc1.md:554 "Hinata spun around. "ACE?""
arc1.md:5786 "Kiyose! Tanaka-senpai said you wrote ACE on your form!"
Hinata heard it himself in ch2. Hearing it again from Tanaka as news reads as a slip.

### SS-014
arc1.md:5836 "and the bad wheel caught and swung the cart back against the post"
arc1.md:5852 "and work out what he'd heard, and then remember the extra sets on Wednesday."
Physically possible, the wheel is established, and Suga notices him. Taste call.

### SS-015
arc1.md:6332 "and Nagi saw them stop at the top and hold on to the ball, the way they had on Wednesday."
arc1.md:6359 "Sugawara's hands paused at the top."
arc1.md:6371 "KEEP SETTING HIM! UNTIL IT GOES THROUGH!"
arc1.md:6373 "Sugawara's hands were still up."
arc1.md:6379 "SUGA!"
arc1.md:6383 "ONE MORE!"
Rule 9.2.2 (RULES_2012.md:109): a ball caught or thrown is a fault. A setter's hands may not "hold on to the ball" or pause at the top while three people shout. Canon has the same beat [wiki: Setting for the Ace], but there it is manga time stretch; in prose it reads as literal clock time. Same issue in ch18:
arc1.md:7518 "He'd catch the ball in his hands and hold it just a little longer than he needed to"
and the ch36 memory arc2.md:6292 "holding the ball one beat longer than any setter needed to".

### SS-016
arc1.md:6511 "But you've never been blocked," said Kageyama. "Not once. Not on my sets."
arc1.md:1942 "Tsukishima's first block on Hinata came at 2-6."
arc1.md:1960 "He did it again at 6-7"
arc1.md:1980 "Tsukishima blocked Hinata a third time at 9-7"
Kageyama was Hinata's setter in that 3v3. He was there.

### SS-017
arc1.md:6018 "Asahi stood in the back row and looked at the floor. Nishinoya had moved up beside him, low and ready."
arc1.md:6080 "and Takinoue sided out off the block. 1-3."
arc1.md:6082 "At 1-3, with Uchizawa serving, Kageyama set Nagi on the left again"
arc1.md:6084 "Nishinoya's step had got smaller. He took it"
arc1.md:6128 "Sugawara went back to serve. Asahi came around to the front row on the left."
Neighborhood order from the page: Alum4, Uchizawa, Suga, Takinoue, Shimada, Asahi; Noya starts in for Shimada. At the 1-3 side out the team rotates and Shimada reaches the front row, so Shimada must come back. For Noya to dig in the Uchizawa rally he must go straight in for Asahi in the same dead ball. rotation.py, planning/rewrite/audit/logs/ss017_ch14.log: "1 error(s):" "  - line 12 (at 1-3): two libero replacements need a completed rally between them". With the dig moved to an earlier rally and no new libero entry before 1-4 (planning/rewrite/audit/logs/ss017_ch14_noentry.log): "No errors. Final score 7-8." Suga's serve at 3-5 and Asahi to front left (arc1.md:6128) fit. ChatGPT's own suspicion (Suga and Asahi) is fine; the real problem is the libero swap.

### SS-018
arc1.md:6485 "In set 2, at 2-2, Hinata got hit in the face."
arc1.md:6523 "3-2."
Readable as the score when it happened; the next point follows. Clear enough.

### SS-019
arc1.md:7101 "Sawamura. Azumane. Tanaka. Tsukishima. Hinata. Kageyama. Nishinoya, libero."
arc1.md:7105 "Kiyose." ... "Bench."
arc1.md:7117 "For taking his spot! Against Nekoma!"
arc1.md:7153 "But he'd taken Ennoshita's place on the court against Seijoh."
In canon Asahi takes Ennoshita's spot. Here Nagi started on the wing against Seijoh and Asahi now takes Nagi's spot, so the apology aims at the wrong person or needs a line.

### SS-020
arc1.md:7929 "That one was theirs."
Pattern noted by ChatGPT across several chapters. Taste call.

### SS-021
arc2.md:353 "every Sunday since, except the one that fell during the training camp."
arc2.md:413 "I saw you skip it last week."
The camp ran May 2 to 6 and the Nekoma match was Sunday May 6, so the last Sunday before this scene was the skipped one. Also arc2.md:531 "the other Sundays" assumes several; [unsure] how many Sundays fall between the Neighborhood match and this scene once SS-002 is settled.

### SS-022
arc2.md:1503 Continuity: set orders, Nagi in for Tanaka at 22-13.
rotation.py, planning/rewrite/audit/logs/ss022_ch23_set2.log: "No errors. Final score 25-14." The rally at 24-14 shows Nagi serving with Daichi, Tsukishima and Hinata in front, so the quick off Tsukishima's left hand fits.

### SS-023
arc2.md:1807 "I saw it twice upstairs. Once in this set."
arc2.md:1403 "They wait for the set, then slide in together and close like a door."
The upstairs scene describes Date Tech's outside blockers as closing together. Nothing upstairs shows a blocker closing late.

### SS-024
arc2.md:2745 "It went long by a meter."
arc2.md:2749 "Seijoh sided out on the next rally"
Seijoh got the serve from Kageyama's error, so Seijoh is serving; it cannot side out.
arc2.md:3412 "Hanamaki's serve was deep." (Hinata's plain quick then scores for Karasuno)
arc2.md:3416 "Karasuno kept the serve."
Karasuno won the serve back; it did not keep it.

### SS-025
Already fixed in prompt 02, B17, commit e2f8d90 (bible and plans 575f705). Now:
arc2.md:3506 "he's spent three balls getting into your head."
arc2.md:3518 "If I put you on, he serves you. Every ball."
arc2.md:3520 "you've got their end blocker's hand."

### SS-026
arc2.md:3506 "I need your arm in two rotations"
arc2.md:3605 "Karasuno rotated. Kageyama went back to serve, and Nagi moved up to the front row on the left."
arc2.md:3896 Continuity: Nagi at 5 at 17-20. From 5 he goes to 4 on the first Karasuno side out. One rotation.

### SS-027
arc2.md:3749 "Kageyama's face was flat, and Nagi was seeing him double."
arc2.md:3765 "Nagi hit the hand."
arc2.md:3767 "He hit the outer edge of it, the fingertips nearest the antenna"
arc2.md:3783 "The end line was a white stripe with another, fainter stripe beside it"
He is still seeing double after the point, so the precise fingertip shot needs one beat of how.

### SS-028
(a) arc2.md:3833 "and tipped his head forward, the way his mother had taught him"
arc2.md:4259 "Lie down. Keep pinching."
arc2.md:4285 "he lay down on the paper sheet with it over his eyes, still pinching his nose"
[memory] Standard first aid for a nosebleed is sit up and lean forward; lying down sends blood down the throat. A school or venue nurse saying "Lie down" during an active bleed is a slip. Ch29 has it right; ch30 contradicts it.
(b) arc2.md:4257 "...More than a little," (headache)
arc2.md:4259 "If you feel sick, or it gets worse, your father takes you to the hospital."
arc2.md:5032 "They'd waited three hours for it to open, on a bench in the station."
A boy with double vision and a bad headache after a ball to the face in April. The family waits three hours for a private clinic and the page gives no reason a hospital or a duty clinic was not used. Part (b) alone would be Unexplained; part (a) is a confirmed error.

### SS-029
arc2.md:4804 "Nagi saw his head go left and right, and saw him say something short to each of his blockers"
arc2.md:4806 "Now all three pairs were on Hinata's feet."
arc2.md:4812 "Seijoh served. Daichi passed it, high and soft and perfect."
arc2.md:4816 ""Coach...""
arc2.md:5318 "One second before. Too late to say."
arc2.md:5324 "Then when the pass went up, they stopped watching your hands."
In ch31 he sees the blockers' eyes on Hinata's feet before the serve. That gives him the whole serve and pass to shout. In ch33 he says it came one second before and only after the pass went up. This is the match's final point, and the timing of what he knew decides whether he failed his team. Major because the reader judges Nagi on it.

### SS-030
arc2.md:6239 "*a week of matches in Tokyo, against Nekoma, Fukurodani and others, several sets a day*"
arc2.md:6272 to 6274, the full message: "*First a weekend of practice matches at Fukurodani Academy, after end-of-term exams. Then, a couple of weeks later, a full week's training camp at Shinzen High School, in Saitama"
arc2.md:6316 "There wasn't a part about exams."
The italic words in ch35 are not in the full message in ch36, and the full message does mention exams.

### SS-031
arc1.md:624 "had no idea how to solve it." (the quadratic, ch2)
arc2.md:6346 "The math had come back with everything else."
Ch2 says the school math did not come back with the memories.

### SS-032
arc2.md:4037 "He looked at it," said the ponytail girl. "He looked at Iwaizumi-san's hand. And then he hit somewhere else."
A Seijoh fan who watches Iwaizumi closely could see this. Taste call on repetition.

### SS-033
arc2.md:6037 "Light practice from Monday. Nothing hard till the end of next week." (doctor, Wednesday after the Sunday loss)
arc2.md:6416 "I want to know by Monday. First thing Monday."
arc2.md:6436 "Monday, light practice. Back of the court."
arc3.md:5 "*Late June, three weeks after Seijoh. End-of-term exams next week, and then Tokyo.*"
arc3.md:17 "for a week the net had stayed rolled up on its pole in the corner"
arc3.md:19 "Coach said light."
arc3.md:49 "I said Monday. It's Monday. Who's in trouble."
Ch35 and ch36 point at the Monday eight days after Seijoh (about Jun 11). Ch37's header puts that Monday three weeks after Seijoh (about Jun 25), which canon needs (exams the week of Jul 2, Tokyo Jul 7). Two weeks are missing between the deadline and the scene that keeps it.

### SS-034
arc2.md:6394 "Anybody who fails a subject has to sit a make-up test, and the make-up tests are on the Saturday."
arc2.md:6394 "If you fail, you sit the make-up, and you don't come to Tokyo."
arc3.md:595 "Tomorrow at nine, in this building, Hinata and Kageyama would be sitting a make-up test."
arc3.md:866 "Saeko's car arrived at 3:10."
The stated rule bars them from Tokyo. They go anyway. Canon has the same gap [wiki: Let's Go To Tokyo!! (Episode)], but the fic states the rule more sharply.

### SS-035
arc2.md:6400 "Below 30," said Takeda-sensei. "In any subject."
arc3.md:263 "*38*, in red, circled."
arc3.md:269 "Eight more marks wrong, and he'd be sitting a make-up test"
38 minus 8 is 30, which is not below 30. He needs nine more wrong.
arc3.md:455 "On Monday morning there was a poster on the noticeboard"
arc3.md:465 "At practice that afternoon she came in with Kiyoko"
arc3.md:485 "The exams started on Tuesday" ... "and the gym was locked all week."
Monday has practice, so the gym is locked from Tuesday, not all week.

### U-01
INDEPENDENT_LEDGER: track whether later narration treats the death as witnessed.
arc1.md:107 "and then he'd been sitting at his desk at 3:14 in the morning"
arc1.md:111 "He knew what had happened in that room. Nobody would have been there."
His own last memory plus his inference. Not a hole.

### U-02
INDEPENDENT_LEDGER: "Earlier Friday versus school start." Same problem as SS-002. See SS-002.

### U-03
INDEPENDENT_LEDGER: gym access before admission.
arc1.md:257 "Can I keep the ball?"
arc1.md:530 "Nagi got to the second gym at 6:50 a.m. with his form"
In ch1 he is at the gym door during club recruitment week, when visitors are normal; in ch2 he comes with his form. Not a hole.

### U-04
INDEPENDENT_LEDGER and OPENING: ball identity, a possible second ball.
arc1.md:261 "Then he gave it back."
arc1.md:433 "A volleyball, an old soft one, from a beach trip when he was seven."
The club ball goes back to Suga; the night ball is the old one from the cupboard. Not a hole.

### U-05
OPENING ledger: home in twelve minutes.
arc1.md:267 "Home was a twenty-minute walk. He ran it in twelve."
Running a 20 minute walk in 12 is easy. Not a hole.

### U-06
OPENING ledger: "Tight but possible."
arc1.md:870 "At six, while everyone was pulling down the net"
arc1.md:920 "He threw for the full twenty minutes and then five more"
arc1.md:968 "Nagi stood by the wall and watched them for twenty minutes."
arc1.md:974 ""Oi," said Kageyama, at seven"
6:00 plus 25 minutes is 6:25, two mops about 10 minutes, 20 minutes watching ends near 6:55. Fits.

### U-07
OPENING ledger: Hinata's whole head clearing the tape.
arc1.md:241 "A hundred and sixty-three centimeters of kid, maybe." ... "until his whole head was above the net"
arc1.md:962 "His whole head went over the height where a net would be."
[memory] Canon gives Hinata a jump reach around 327 cm; a 243 cm net plus head height fits that. ChatGPT reached the same answer. Not a hole.

### U-08
ARC1_007_015 ledger: "Mio eats a pudding, track inventory."
arc1.md:2855 "with a pudding cup she was clearly planning to eat in front of him."
arc1.md:4521 "Fine. New bet. Two puddings says you quit by summer."
arc1.md:4525 "I'm extending it."
arc1.md:8003 "This one's free," she said.
Her own pudding, the bet extended, a free one later. No broken count. Not a hole.

### U-09
ARC1_007_015 ledger: "Knee at 20 after three months pain."
arc1.md:83 "Two months later, in another gym, a sound came from his left knee"
arc1.md:2921 "He'd trained through three months of a sore knee, told nobody"
arc1.md:4987 "two months before the knee went."
The pain started a month before Sendai; the knee went two months after. Consistent. Not a hole.

### U-10
ARC_1 ledger: "Daichi drill last 4/10 then 11/30 not equivalent samples."
arc1.md:4865 "Out of the last ten, four went up"
arc1.md:5114 "Out of thirty balls off Daichi's hand, eleven went up."
arc1.md:5116 "Better than yesterday."
Daichi judges the day, not a ratio. Not a hole.

### U-11
ARC_1 ledger: "Check Wednesday follow-up."
arc1.md:5772 "Ask me again Wednesday."
arc1.md:5778 "*Hill. Slow down. Both feet. Sleep. Wednesday.*"
arc1.md:5963 Continuity: "Later chapters must show this work and the Wednesday follow-up."
I found no Wednesday scene in ch14 to ch16 where Nagi asks again or Ukai checks. [unsure] whether a later chapter mentions it in passing; a grep for "Wednesday" with Ukai in ch14 to ch19 found nothing.

### U-12
ARC_1 ledger: "Sunday invitation conflicts with rest aspiration, track."
arc2.md:353 "Sunday was his rest day, Kiyose said, and two hours behind a shop was as much of it as he'd give away."
The text names the trade-off itself. Not a hole.

### U-13
ARC_1 eye section: "034 ... No explicit cost or recovery there."
arc1.md:7837 "it fired on its own. The noise dropped away."
arc1.md:7572 "Nagi's eyes stung at the corners, less than they had in the three on three, and he blinked it away."
arc2.md:5098 "Nekoma, at the end of the camp, twice, and a sting he'd blinked away."
The book counts one sting for the two Nekoma firings and later sums it up. A small cost fits CORE (cost grows with overuse). Not a hole.

### U-14
ARC_1 ledger "Two buns to Asahi in total" and ARC_2 ledger "Third Asahi bun".
arc1.md:6701 "You owe me two meat buns now," said Nagi.
arc2.md:263 "When he got up to go, Asahi said, "That's three.""
Bun one ch12, bun two ch15, bun three ch20. Consistent. Not a hole.

### U-15
ARC_2 ledger: "Eleven points through 25-23, six after 21-21 as Mio counts."
arc2.md:3587 "18-20." (the rally where the eye fires on its own and the strain begins)
arc2.md:4079 "He played six more points after that."
arc2.md:4950 "How many rallies? Ten?"
arc2.md:4952 ""Eleven.""
From the 18-20 rally to 25-23 is eleven rallies. From Mio's dropped free ball (21-21) to 25-23 is six. Both counts fit. Not a hole.

### U-16
ARC_2 eye section: "Four days in 059 tally, not four activations."
arc2.md:5098 "So the eye had come on four days."
arc1.md:2368 "The gym went quiet, and it came again, all at once" (3v3, second firing)
arc1.md:7542 "for one long second Nagi saw all of Kenma at once." (Nekoma)
arc1.md:7837 "it fired on its own." (Nekoma)
arc2.md:1715 "The eye fired." (Date Tech)
Four days, six firings before ch29; Nagi's tally says days and the doctor's "four times" follows his spoken count. Not a hole.

### U-17
ARC_2 notes: "local roster eligibility unverified."
arc1.md:7175 "Daichi, 1. Sugawara, 2. Asahi, 3. Nishinoya, 4"
arc1.md:7197 "and a big white 13 on the back."
RULES_2012.md:51 says up to 12 players on the score sheet (FIVB 4.1.1), and that high school tournaments register up to 12 [unsure for 2012]. Karasuno now has thirteen numbered players (canon's twelve plus Nagi). The book never says who is left off the prelim sheet. If the 2012 Miyagi prelims allowed only twelve, someone is missing on paper. Needs a rule check before any text change.


## Part 2: SS-036 to SS-070, U-30 to U-50

Checked against the current book (after prompt 02) on the book branch. Old name "Sho" in ChatGPT's records is Nagi now. Every ChatGPT claim was treated as unproven; its labels ("Confirmed", "Major") count for nothing here. Scores were run through rotation.py; logs are in planning/rewrite/audit/logs/ (not in the repo).

### Counts

By verdict (56 items: 35 numbered, 21 unnumbered):

- Confirmed hole: 15 (SS: 12, U: 3)
- Unexplained: 5 (SS: 4, U: 1)
- Already fixed: 1 (U: 1)
- Not a hole: 25 (SS: 10, U: 15)
- Preference: 10 (SS: 9, U: 1)

By severity (Confirmed hole and Unexplained only, 20 items):

- Major: 0
- Minor: 18
- Cosmetic: 2

### Table

| ID | Webnovel file | book ch | ChatGPT's claim in one line | verdict | evidence (line refs) | root cause | severity | fix idea (touches) |
|---|---|---|---|---|---|---|---|---|
| SS-036 | WN071 | 39 | Akaashi's one-rally read is unproven, and the ninth rally sends another line into the empty corner | Not a hole | arc3.md:810, arc3.md:944, arc3.md:852 | - | - | - |
| SS-037 | WN075 | 41 | Nagi tells Mio the heel order before he has seen the tape | Not a hole | arc3.md:1512, arc3.md:1277, arc3.md:1283, arc3.md:1604 | - | - | - |
| SS-038 | WN075 | 41 | A tiny screen shot from one angle cannot show Nagi's eye movement | Unexplained | arc3.md:1620, arc3.md:1584, arc3.md:1600, arc3.md:1604 | Narration puts his memory of the moment into what the tape shows | Minor | Make the eye flick his memory; the tape shows only heels and timing (ch41; WN075) |
| SS-039 | WN080 | 43 | "It hasn't burned since Tokyo" admits a burn in Tokyo and Ukai never asks | Confirmed hole | arc3.md:2423, arc3.md:798, arc3.md:2425 | Word choice: "since Tokyo" implies Tokyo burned; ch39 says it only stung | Minor | "It hasn't burned at all. Tokyo only stung." (ch43; WN080) |
| SS-040 | WN080/081 | 43 | Nagi acts on his #9 note before telling the coach | Not a hole | arc3.md:2573, arc3.md:2633 | - | - | - |
| SS-041 | WN083 | 44 | Three steps back, turn and wait cannot fit between Bokuto's arm going back and the block touch | Confirmed hole | arc3.md:2952, arc3.md:2960, arc3.md:2962 | Rally compressed; too many actions inside one blink | Minor | Start the retreat on the earlier pattern, finish under the high deflection, Kuroo landed before he catches it (ch44; WN083) |
| SS-042 | WN085 | 45 | Book says a libero may only finger-set from behind the line; the rule only limits the attack above the net | Confirmed hole | arc3.md:3391, arc3.md:3259 | Rule stated too broadly | Minor | "which a libero has to do from back there if Tanaka is going to hit it above the net" (ch45; WN085) |
| SS-043 | WN092 | 49 | Ukai talks about Yaku's serve, but Yaku is the libero | Confirmed hole | arc3.md:4587, arc3.md:4759 | Wrong player named | Minor | Name a Nekoma server who serves, e.g. Kai (ch49; WN092) |
| SS-044 | WN096 | 51 | Score anchors 7-9 and 7-10 do not add up to 8-10 | Unexplained | arc3.md:5051, arc3.md:5057, arc3.md:5059, arc3.md:5077, arc3.md:5291 | Labels read as result scores pass; read as the score before the rally, they give 8-11 | Minor | Word the labels as results: "Konoha's line made it 7-9", "Sarukui's made it 7-10" (ch51; WN096) |
| SS-045 | WN096/097 | 51 | Three hitters at the net plus Bokuto's pipe needs a legal lineup; check it | Not a hole | arc3.md:5055, arc3.md:5141, arc3.md:5153, arc3.md:5193, arc3.md:5199, arc3.md:5219 | - | - | - |
| SS-046 | WN099 | 52 | "Only lasts a second, and only on one person" contradicts the two-rally and setter-then-ace firings | Confirmed hole | arc3.md:5738, arc3.md:2659, arc3.md:4341, arc3.md:4345 | Nagi states the usual case as a rule; Mio heard the exception from him | Minor | "Usually a second" and Mio reminds him of Ubugawa's two rallies (ch52; WN099) |
| SS-047 | WN093 | 49 | "Never asked for it with this much riding on it" ignores the ch29 pull at match end | Not a hole | arc3.md:4661, arc3.md:2948, arc3.md:2946, arc2.md:3795 | - | - | - |
| SS-048 | WN099 | 52 | Mio says he called on the bus, but the 9:30 call that last night is missing | Unexplained | arc3.md:5692, arc3.md:2651, arc3.md:3742, arc3.md:5622 | Barbecue night drops the nightly call without a word | Minor | One line at the barbecue: he skips or cuts short the 9:30 call (ch52; WN098 or WN099) |
| SS-049 | WN086 | 46 | Too many people diagnose him in a few days; Nekomata repeats ch45 | Preference | arc3.md:3574 | - | - | - |
| SS-050 | WN087 | 46 | No time to hear a word at the top and change the swing | Not a hole | arc3.md:3708, arc3.md:3722 | - | - | - |
| SS-051 | WN086 | 46 | "Second whole set of his life on the wing" miscounts (Tokyo Fukurodani start, Satoshi) | Confirmed hole | arc3.md:3650, arc3.md:776, arc3.md:846, arc3.md:3197, arc3.md:4257, arc3.md:4619 | Count forgot the Tokyo start; "of his life" also counts Satoshi | Minor | "second whole set at this camp", and same in the third and fourth counts (ch46, ch48, ch49; WN086, WN090/091, WN093) |
| SS-052 | WN084 | 45 | Ukai watched Asahi go small "for a whole year" but started coaching in April | Confirmed hole | arc3.md:3273, arc1.md:5572, arc1.md:5582 | Time span too long for Ukai | Minor | "since April" (ch45; WN084) |
| SS-053 | WN084 | 45 | Ukai remembers Nagi pointing from the bench; ch18 only has the notebook | Confirmed hole | arc3.md:3131, arc1.md:7418 | Ukai's memory supplies a scene that never happened | Minor | Ukai first saw it written in the notebook (ch45; WN084) |
| SS-054 | WN071 | 39 | Shinzen win changes canon's first-trip result | Preference | arc3.md:886 | - | - | - |
| SS-055 | WN094 | 50 | "Every evening of the camp" shouting, but they were silent until day 6 | Confirmed hole | arc3.md:4793, arc3.md:2824, arc3.md:3139, arc3.md:3141 | Summary line ignores the feud days | Minor | "every evening since they'd started shouting again" (ch50; WN094) (overlaps U-31) |
| SS-056 | WN093 | 49 | Yaku digs, stands, looks and speaks before Nagi lands | Confirmed hole | arc3.md:4621, arc3.md:4625, arc3.md:4627, arc3.md:4629 | Rally compressed; airtime too long | Minor | Nagi laughs after landing; Yaku speaks after the rally (ch49; WN093) |
| SS-057 | WN095 | 50 | Whole Fukurodani team pulled by Hinata on a setterless ball looks donated | Preference | arc3.md:4909, arc3.md:4925 | - | - | - |
| SS-058 | WN097 | 51 | "Heavier than your arms" diagnosis untested | Preference | arc3.md:5325 | - | - | - |
| SS-059 | WN068 | 38 | Corridor line overreaches into what every first year expected | Preference | arc3.md:313 | - | - | - |
| SS-060 | WN084 | 45 | Half a step wide resets the count, though Yaku's rule allows one step | Confirmed hole | arc3.md:3123, arc3.md:2521, arc3.md:2531 | Distance number breaks the drill's own rule | Minor | "a step and a half wide" (ch45; WN084) |
| SS-061 | WN088 | 47 | The ch47 memory merges the ch5 freeze and the ch5 dig | Not a hole | arc3.md:3937, arc1.md:2220, arc1.md:2398 | - | - | - |
| SS-062 | WN092 | 49 | "My feet, probably" forgets that Kenma already reads his heels | Unexplained | arc3.md:4461, arc3.md:1626, arc3.md:4591 | Line repeats the old cue instead of the new one | Minor | "Where my weight sits. The front of my feet." (ch49; WN092) |
| SS-063 | WN092 | 49 | Nagi hears Kenma's set in a loud gym; ch52 Kenma rebuilds it from a head turn | Not a hole | arc3.md:4565, arc3.md:2567, arc3.md:5550 | - | - | - |
| SS-064 | WN077 | 42 | "Too much" to Kageyama is left unexplored | Preference | arc3.md:1972 | - | - | - |
| SS-065 | WN097 | 51 | "You were there" repeated by too many people | Preference | arc3.md:5353 | - | - | - |
| SS-066 | WN097 | 51 | "His legs were always fine" contradicts heavy legs after the eye | Confirmed hole | arc3.md:5369, arc3.md:2631, arc3.md:2647, arc3.md:5081 | Exuberant line made absolute; CORE says the eye costs stamina | Minor | Legs heavy and he laughs anyway (ch51; WN097) |
| SS-067 | WN069 | 38 | Yachi's side of the villager talk is thin | Preference | - | - | - | - |
| SS-068 | WN084 | 45 | Ukai never asked his middle-school position, though he has seen enough | Not a hole | arc3.md:3181, arc2.md:253, arc2.md:261 | - | - | - |
| SS-069 | WN080 | 43 | Yaku's lesson ignores Noya's earlier feet teaching | Preference | arc3.md:2545, arc1.md:5636 | - | - | - |
| SS-070 | WN078 | 42 | "He can't tip" is taught as fact and later defeated by Hinata | Not a hole | arc3.md:2186, arc3.md:2206, arc3.md:4035 | - | - | - |
| U-30 | WN065-067, 069 | 36-38 | Two weeks go missing between ch36 and ch37 | Confirmed hole | arc3.md:5, arc3.md:49, arc3.md:17, arc3.md:563, arc2.md:6416, arc2.md:6436 | Header moved to late June, scene still reads as the Monday after Seijoh | Minor | Add a time-skip beat or move the header back (ch36, ch37, ch38; WN065-067, WN069) (overlaps SS-033) |
| U-31 | WN092 | 49 | Tokyo "nearly four weeks ago" against "three weeks" elsewhere | Confirmed hole | arc3.md:4487, arc3.md:4521, arc3.md:4645, arc3.md:2311 | Arithmetic slip | Minor | "three weeks ago" (ch49; WN092) (overlaps SS-055) |
| U-32 | WN074 | 40 | Tokyo day 2: read 21-12 as the score after the rally | Not a hole | arc3.md:1285 | - | - | - |
| U-33 | WN075/076 | 41 | 11:04 is four minutes past Mio's cutoff | Not a hole | arc3.md:1586, arc3.md:1640, arc3.md:2152 | - | - | - |
| U-34 | WN075 | 41 | Screen time cannot be added up exactly | Not a hole | arc3.md:1532, arc3.md:1548, arc3.md:1586 | - | - | - |
| U-35 | WN069 | 38 | Monday practice sits beside "the gym was locked all week" | Confirmed hole | arc3.md:465, arc3.md:485 | Loose phrase | Cosmetic | "locked for the exams" (ch38; WN069) |
| U-36 | WN063/064 | 36 | Tanaka's "a week" in Tokyo clashes with the message | Not a hole | arc2.md:6310, arc2.md:6274 | - | - | - |
| U-37 | WN096 | 51 | All sets to 25 need to be stated as a camp format | Not a hole | arc3.md:4781 | - | - | - |
| U-38 | WN092 | 49 | No return shown between Nagi's dig and Tsukishima's block | Unexplained | arc3.md:4573, arc3.md:4575 | One step of the rally skipped | Cosmetic | One clause naming who put the ball back over (ch49; WN092) |
| U-39 | WN058 | 32 | Nagi trades intelligence to Oikawa | Already fixed | B16, commit 7e11b07 | - | - | - |
| U-40 | WN099 | 52 | The room bet lost its premise | Not a hole | arc1.md:373, arc1.md:7997, arc1.md:7999, arc3.md:5762 | - | - | - |
| U-41 | WN099 | 52 | Hinata now has enough to ask again about Matsumoto | Not a hole | arc3.md:5580 | - | - | - |
| U-42 | WN084 | 45 | The 24-23 tool in ch29 names the score after the point | Not a hole | arc3.md:3283, arc2.md:3771 | - | - | - |
| U-43 | WN058 | 32 | Oikawa's serve promise has no payoff | Not a hole | arc1.md:4353, arc1.md:4371, arc2.md:3518 | - | - | - |
| U-44 | WN088 | 47 | ch47 merges two ch5 plays | Not a hole | same as SS-061 | - | - | - |
| U-45 | WN099 | 52 | Open threads at the end of Arc 3 | Not a hole | arc3.md:495, arc3.md:517 | - | - | - |
| U-46 | WN079/080 | 42-43 | Calendar of the camp needs reconstruction | Not a hole | arc3.md:2311, arc3.md:2363, arc3.md:3526, arc3.md:4129, arc3.md:5682 | - | - | - |
| U-47 | WN098 | 52 | Kenma rebuilds the sound trigger from a head turn | Not a hole | arc3.md:5550 | - | - | - |
| U-48 | WN079 | 42 | 120 is a number invented for Mio | Not a hole | arc3.md:2355, arc3.md:3836 | - | - | - |
| U-49 | WN084 | 45 | Eye firing at 21-22 has no shown start | Not a hole | arc3.md:3287 | - | - | - |
| U-50 | WN096-099 | 51-52 | Ending would be better if tiredness changed one ordinary choice | Preference | - | - | - | - |

### Details

### SS-036
ChatGPT says the ninth rally sends another line into the corner, so Akaashi's read is not proven. The book makes the ninth rally Nagi's own cheat: arc3.md:810 "On the ninth Nagi cheated" ... "Bokuto went line after all, with a slow roll shot over the block". A roll over the block into a corner Nagi left is a different ball from the drive Akaashi stopped sending him. Nagi's claim stays his own reading: arc3.md:944 "He watched me dig one ball and then he never sent it to me again." The notebook asks the question honestly: arc3.md:852 "When did he decide?" Kenma's repetition is fine; he watched the game: arc3.md:1045 "Akaashi read him," Kenma said.

### SS-037
Nagi already ran an in-match test of the heel idea before the fountain: arc3.md:1277 "On the next rally 13 never stopped moving" and arc3.md:1283 "13 looked down at his own feet." So arc3.md:1512 "My feet go still first. He watches my feet" is a working guess from that test, and the tape then confirms it: arc3.md:1604 "his heels came down". Borderline, but not a hole.

### SS-038
The screen is tiny: arc3.md:1584 "It was about the size of a business card." The camera sees his back: arc3.md:1600 "the figure in black with 13 on its back stopped." Yet the narration reads gaze from the tape: arc3.md:1620 "Across the net, Nagi watching Kenma's hands, then a flick of his eyes to Yamamoto's arm, then his heels coming down." The same scene says his head did not move, which makes an eye flick even less visible from behind. The tape can show the heels; the gaze must be his memory.

### SS-039
ch39 draws the line: arc3.md:798 "Stinging, he thought. The rule says burning." ch43: arc3.md:2423 "It hasn't burned since Tokyo, Coach." This says it burned in Tokyo, which would have broken the rule. Ukai does not react: arc3.md:2425 "Then it won't cost you anything to keep the rule". The fix keeps Ukai's line and makes Nagi's answer true.

### SS-040
Nagi writes arc3.md:2573 "U #9. Sound wrong. 1 in 3." and serves at #9, but Ukai catches it at once: arc3.md:2633 "Who told you to serve at number 9?" The lapse is shown and handled on the page. Not a hole.

### SS-041
Trigger: arc3.md:2952 "and Bokuto's arm went back." Then arc3.md:2960 "three steps back and to the right" ... "He got there with time to turn around and wait, and look up, and watch the ball come off Kuroo's fingertips". Then arc3.md:2962 "Kuroo, coming down, didn't have to move. He caught it at chest height". Between a hitter's arm going back and the block touch there is well under a second [memory]; three steps, a turn and a wait do not fit, and Kuroo is still coming down when he catches a ball that went high off his own hands.

### SS-042
arc3.md:3391 "setting with his fingers in the air, which a libero may only do from back there". RULES_2012 (19.3.1.4): a libero may set overhead anywhere; the limit is that a teammate cannot complete an attack above the net from a front-zone overhead set by the libero. Noya's blind save in 084 is not a fault on the page: arc3.md:3259 "threw it back over his own shoulder, blind and high" (technique not stated, and that ball is played by others). Only the ch45 sentence needs fixing.

### SS-043
arc3.md:4587 "He talked about Kuroo's quick and Yaku's serve". In this match Yaku is the libero, per the chapter's own notes: arc3.md:4759 "Yaku in for the back-row middle". A libero cannot serve (RULES_2012, 19.3.1.3).

### SS-044
arc3.md:5051 "Bokuto rotated to the back row at 7-8." arc3.md:5057 "At 7-9 he set Konoha a ball" ... "Konoha hit it down the l[ine]". arc3.md:5059 "At 7-10 he did it again, the other way." arc3.md:5077 "8-10." Akaashi later: arc3.md:5291 "At 8-10," said Akaashi. "The line." rotation.py, labels read as the score after each rally (7-9 is Konoha's point, 7-10 is Sarukui's): "No errors. Final score 8-10." (log planning/rewrite/audit/logs/ss044_set3_resultlabels.log). Labels read as the score when the rally started (the usual way "at 7-9 he set" reads): "1 error(s): line 9 (at 8-11): the log expects 8-10 after this rally, the rallies give 8-11" (log ss044_set3_prerallylabels.log). The book can be read legally, but the natural reading breaks. Rewording keeps 8-10 and Akaashi's callback.

### SS-045
Full deciding set run with continuity anchors: "125 order(s) of the unknown rallies fit every check." (log set3_full.log). At 7-8 Bokuto serves from position 1 with Akaashi at 5, so arc3.md:5055 "Three hitters at the net, and Bokuto himself from behind the three-meter line" works with Akaashi penetrating from the back. Endgame positions in the prose match the log: arc3.md:5141 "Nagi was in the front row, on the right, with Tsukishima beside him in the middle and Tanaka on the left." arc3.md:5193 "Washio walked back to serve." Small looseness only: arc3.md:5053 "Akaashi was only a setter at the net with his hands low" is said before a serve while he is a back-row setter; it reads as where he sets from, not an overlap.

### SS-046
arc3.md:5738 "It only lasts a second, and only on one person." Mio heard the exception from Nagi himself at camp: arc3.md:2659 "It stayed for two rallies. On its own." And ch48 moves from one person to another in one firing: arc3.md:4341 "Everything about Shinzen's setter came at him at once" and arc3.md:4345 "Then the eye moved to the ace". Mio of all people would know this line is wrong.

### SS-047
arc3.md:4661 "He'd never asked for it with this much riding on it." The asking here is the new polite kind, begun on night 5: arc3.md:2948 "Tonight he asked differently." ch29 was forcing: arc2.md:3795 "reached for the eye one more time and pulled." Earlier asking is limited to spring: arc3.md:2946 "In April, in May, on courts in Miyagi, he'd stood with his jaw clenched and begged it to come". So the line is true of this kind of asking.

### SS-048
arc3.md:5692 "The last day you didn't. You called on the bus and said we lost, I'll tell you at home." The 9:30 call is a nightly habit at camp: arc3.md:2651 "At 9:30 he called home from the bench outside the dining hall" and arc3.md:3742. The bus leaves next morning: arc3.md:5622 "The bus left Shinzen at nine the next morning". The barbecue night shows no call and no reason for skipping it. Mio's line implies he skipped it; the book never says so.

### SS-049
arc3.md:3574 "I thought, that boy is either stupid or an ace." Whether several adults reading him in a few days is too many is a taste call. No contradiction.

### SS-050
arc3.md:3708 sets up the drill (one word at the top). The book itself softens it: arc3.md:3722 "They did twenty, then twenty more, then a third twenty." with Akaashi noting Bokuto decides at the top or after. Whether a word can change a swing that late is real-world physiology [memory], not a contradiction in the book.

### SS-051
arc3.md:3650 "It was the second whole set of his life on the wing." In Tokyo he started against Fukurodani in Asahi's spot: arc3.md:776 "Nagi started at the back right." and played to the end: arc3.md:846 "They lost 25-17." The ch45 set is called whole: arc3.md:3197 "Kiyose on the wing. Tanaka's spot. Whole set." So ch46 is at least the third, and "of his life" counts Satoshi too, who was a wing. Knock-on counts: arc3.md:4257 "It was his third whole set on the wing" and arc3.md:4619 "It was his fourth whole set on the wing".

### SS-052
arc3.md:3273 "He'd watched Asahi go small for a whole year." Ukai arrives in April: arc1.md:5572 "From today, he'll be coaching us." and arc1.md:5582 "I run a shop." He could have heard about Asahi but did not watch him for a year.

### SS-053
arc3.md:3131 "the kid had pointed from the bench at Nekoma's back row shifting a step every time their setter touched the ball". In ch18 Nagi only writes: arc1.md:7418 "Nagi wrote it down." The ch18 continuity block already flags this as open for Ganesh (arc1.md:7701).

### SS-054
arc3.md:886 "Shinzen won 25-23 on everything else." [wiki: Shinzen High] lists only the summer camp games; canon's first Tokyo trip result is [unsure]. Losing every game fits the arc's plan. Taste.

### SS-055
arc3.md:4793 "the two of them who'd spent every evening of the camp in a corner of the main gym shouting at each other". Day 4: arc3.md:2824 "Hinata and Kageyama weren't speaking." Day 6: arc3.md:3139 "At breakfast Hinata and Kageyama were shouting at each other." and arc3.md:3141 "It was the first time in two weeks he'd heard them do it." The second half of ChatGPT's claim (Tokyo "nearly four weeks") is U-31.

### SS-056
arc3.md:4621 the roll shot at 21-21 "hit a soft roll over Kuroo's fingers into the empty chair." Then arc3.md:4625 "he dug it up off the floor without even getting his knees dirty, and stood up, and looked at Nagi through the net." and arc3.md:4627 "Nekoma doesn't leave holes," said Yaku. Then arc3.md:4629 "Nagi laughed out loud on the way down. Kuroo, landing beside the net, laughed too." All of that cannot happen while the hitter and blocker are still in the air. The 097 decoy and retreat (arc3.md:5219) has a real gap in the rally and is fine.

### SS-057
arc3.md:4909 the bad ball at the right antenna; arc3.md:4925 Hinata "ran straight at the net two meters inside the antenna and went up". The text gives the reason the block jumps (he is the biggest threat in the air). Whether it looks donated is taste.

### SS-058
arc3.md:5325 "The ball was heavier than your arms are. That's it." Ukai's diagnosis is plausible and sets up the weight room. Taste.

### SS-059
arc3.md:313 "Every first year in the school knew Shimizu Kiyoko of the volleyball club by sight". Comic exaggeration in a close voice. Taste.

### SS-060
arc3.md:3123 "On the eighth the ball came off his arms half a step wide" ... "started counting again". Yaku's rule: arc3.md:2521 "Each one passed to within one step of the setter's spot." And half a step counted on day 2: arc3.md:2531 "The second landed half a step to the left." The reset breaks the rule as written.

### SS-061
arc3.md:3937 compresses the ch5 game into one memory. In ch5 the freeze and the dig are separate: arc1.md:2220 "hit the floor two meters short of Nagi's arms." and arc1.md:2398 "He'd dug a ball nobody should have been able to dig". The ch47 line is a summary of the day, not a claim that the first quick was dug. Note for Ganesh: the summary drops the freeze, which CORE treats as the first-use rule.

### SS-062
arc3.md:4461 "Then he has to look at something else. My feet, probably." Nagi already knows Kenma reads his feet: arc3.md:1626 "Kenma waits at the top for my heels." The new cue in ch49 is the front of the foot: arc3.md:4591 "his eyes went across the court and down to Nagi's feet, to the front of them, to the toes." The line should name the new cue.

### SS-063
The sound is one player close by, which the book's own rule allows: arc3.md:2567 "One sound, from one player, was different." and arc3.md:4565 "Kenma was six meters from him". Kenma's later read is from the head turn, which he could see: arc3.md:5550 "You turned your head." Extra point, not ChatGPT's [unsure]: Nagi starts "deep in the back corner" (arc3.md:4561) and gets to the dump in three steps and a dive (arc3.md:4571); for a matches check.

### SS-064
arc3.md:1972 "Too much," said Nagi. The planning notes treat this as a deliberate held line picked up in Arc 4 [unsure which file names it exactly]. Taste.

### SS-065
arc3.md:5353 "You were there." Repetition count is taste.

### SS-066
arc3.md:5369 "his legs were fine, his legs were always fine". After the eye fires his legs go heavy: arc3.md:2631 "his thighs had gone heavy under him" and arc3.md:2647 "with his legs gone heavy". The same chapter ties the eye to leg tiredness: arc3.md:5081 "His eyes felt used, the way his legs did after the hill". CORE says the eye drains stamina.

### SS-067
Yachi's share of the villager scene in WN069 is thin. Taste; no line contradicts anything.

### SS-068
arc3.md:3181 "Ukai had never even asked what position he'd played in middle school." Nagi's one middle-school story was a lie: arc2.md:253 "A kid named Kobayashi." and arc2.md:261 "There was no Kobayashi". Ukai not asking fits a coach who judges by what he sees.

### SS-069
Yaku: arc3.md:2545 "But we stop there" (where to stop). Noya in ch13: arc1.md:5636 "the way Nishinoya had been shouting at him to do for four days" (feet before head). Different lessons; crediting both is fine. Taste.

### SS-070
arc3.md:2186 "He can't tip." is Nagi's mistake, answered in the same scene: arc3.md:2206 "Terrible hitters do things that can't happen. So do good ones, sometimes." Hinata's feint later proves Ikkei right: arc3.md:4035 "At the top, his hand opened." The book shows the revision.

### U-30
ChatGPT ledger: 066 opens on the Monday deadline. ch37 header: arc3.md:5 "Late June, three weeks after Seijoh." Scene: arc3.md:49 "I said Monday. It's Monday." which answers ch36: arc2.md:6416 "I want to know by Monday. First thing Monday." and arc2.md:6436 "Monday, light practice." Also arc3.md:17 "for a week the net had stayed rolled up", and ch38 arc3.md:563 "where Dad had zipped it shut nearly two weeks ago" (form sealed in ch36, arc2.md:6662). The scenes read as the first Monday after Seijoh while the header says three weeks later. Canon calendar (Seijoh Jun 3, Tokyo Jul 7-8) supports the header, so the scenes need the skip.

### U-31
arc3.md:4487 "every set in Tokyo, nearly four weeks ago". Same chapter: arc3.md:4521 "Nagi had seen it thirty times in three weeks" and arc3.md:4645 "three weeks of losing to them". Path: Tokyo Sunday, Ikkei on Thursday, arc3.md:2311 "For nine days Nagi crossed things out.", midnight bus, eight camp days: about three weeks.

### U-32
arc3.md:1285 "Then Karasuno won a rally at 21-12". rotation.py from 12-8 with Nagi serving: "No errors. Final score 21-12." (log u32_nekoma_tokyo_day2.log). Reading it as the score after the rally works.

### U-33
arc3.md:1586 alarm set for 11:00; arc3.md:1640 "11:04."; Ikkei later: arc3.md:2152 "Four minutes late." Deliberate and paid off.

### U-34
arc3.md:1532 "The doctor said an hour of screens." Yachi arrives arc3.md:1548 "about twenty minutes after the bus pulled out again" and he stops past 11 (arc3.md:1586). Exact minutes are not given and need not be.

### U-35
arc3.md:465 "At practice that afternoon" (Monday) and arc3.md:485 "and the gym was locked all week." Small wording clash.

### U-36
arc2.md:6310 "A week! Fukurodani!" is Tanaka misreading; the message is clear: arc2.md:6274 "First a weekend of practice matches at Fukurodani Academy". Character, not error.

### U-37
arc3.md:4781 "Best of three sets." RULES_2012 notes Japanese school play uses a third set to 25 [unsure for 2012, fits canon].

### U-38
arc3.md:4573 Tsukishima "turned back and blocked Yamamoto's next swing" then arc3.md:4575 "15-15." Nagi's dig went up, but no Karasuno return over the net is shown before Yamamoto's next swing.

### U-39
B16 in planning/rewrite/DEC17_NOTES_DONE.md, commit 7e11b07 "Ch 32: Dec 17 notes (Oikawa at the sink, no trade)". ch32 now has no trade.

### U-40
arc1.md:373 "And if you quit, I get your room." ch19: arc1.md:7997 "So the bet's still on." and arc1.md:7999 "It's still on." ch52 moves the magnet past the year: arc3.md:5762. Premise kept.

### U-41
arc3.md:5580 "Matsumoto," said Nagi. "Number 5." Inside Arc 3 nothing breaks. Live risk for Arc 4 with the Dec 17 decision that nobody from Satoshi's life exists in Nagi's world [unsure how Arc 4 handles it].

### U-42
arc3.md:3283 "Off Oikawa's hand, at 24-23 at Seijoh." ch29: the tool, then arc2.md:3771 "24-23." Ukai names the score it made. Fine.

### U-43
arc1.md:4353 "Please teach me your toss" and arc1.md:4371 "I'll show you my serve. From very, very close." Paid when Oikawa targets him: arc2.md:3518 "If I put you on, he serves you."

### U-44
Same evidence as SS-061.

### U-45
Open threads at the end of Arc 3 (Ikkei, Kenma's ears, the magnet, Suga's English, Kageyama's question, the next bad ball) are all picked up in planning/arc4 files. Suga's result is never stated: arc3.md:495 "I go home and cry over English." and arc3.md:517 "Make me pass English." Fine for an arc ending.

### U-46
Prose: arc3.md:2311 "For nine days", arc3.md:2363 "The bus for Saitama left the school gate at midnight.", arc3.md:3526 "the seventh day", arc3.md:4129 "Tomorrow was the last day.", arc3.md:5682 "eight days of hills". Eight camp days fit Jul 21 to 28 and home Jul 29. The bible line (story bible.md line 1125, "Sun Jul 22 to Sat Jul 28") gives seven days: a plan-file miscount, not a book hole. Note for CLOCK.

### U-47
See SS-063. arc3.md:5550 "You turned your head."

### U-48
arc3.md:2355 "Tell her I made that one up for her." Mio uses it later: arc3.md:3836 "The doctor said 120." Deliberate.

### U-49
arc3.md:3287 "Ukai, who'd been watching him all set, saw him stop." ch45 is Ukai's POV; he cannot see how the eye starts. Fine.

### U-50
ChatGPT suggests tiredness should change one ordinary choice before the last ball. Taste.
