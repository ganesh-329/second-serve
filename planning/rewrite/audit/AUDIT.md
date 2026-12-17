# Plot-hole audit: master list (prompt 03, Step 3)

Report only. No chapter, note or plan was changed. Every row below points to its source rows in the category files beside this one; the quoted line evidence and the score logs are there.

## Summary for Ganesh

- 108 open findings after merging duplicates: 69 confirmed holes (7 Major, 41 Minor, 21 Cosmetic) and 39 unexplained gaps (25 Minor, 14 Cosmetic).
- The seven Majors: Suga holds the ball at the Neighborhood climax (H-018); Nagi's foot lesson takes Tanaka's own canon line shot (H-027); Nagi takes Kageyama's set-point read in ch 29 (H-047); the ch 29 pull works, against Arc 3's "no ask ever worked" (H-048); the ch 31 read before the serve against ch 33's "too late to say" (H-054); two weeks vanish before ch 37 (H-059); trip 1 drops canon's Shinzen win and the notes call the loss canon (H-068).
- Five root causes give 84 of the 108: match bookkeeping never run (26), retellings written from memory (24), canon and rule facts changed without a mark (16), calendar edits left half done (9), too much inside one moment (9). The other 24 are one-offs.
- ChatGPT held up on 47 of its 108 claims (35 confirmed, 12 unexplained); 3 were already fixed by prompt 02 (the dig-and-set, the ch 4 score, the sink trade), 43 are not holes and 15 are taste. Its one Major (ch 31 against ch 33) holds.
- One ChatGPT item rated as taste turned out real: the Shinzen loss (SS-054) breaks canon's result, now H-068.
- 64 of the 108 are new from the category passes, mostly opponent rotations in Arc 2 and 3 and the canon check.
- Most fixes are one or two lines. Six items are left for Ganesh (list below). None of the passes found a typo.

## Root causes

### R1. Match bookkeeping never run (26)

Opponent rotations were never tracked, servers were named for colour, "At X-Y" is used both as the score before and after a rally, passing counts ("ahead by three", "two rotations") and the Continuity score paths were never put through rotation.py.

- H-005 (ch 5): Tsukishima's side is receiving, then Nagi's side attacks with no ball sent back.
- H-006 (ch 8): Kindaichi blocks in two Seijoh rotations that can't both have him in the front row.
- H-007 (ch 8): "At X-Y" read as the score before the rally makes Hinata's error 11-25, not 10-25.
- H-010 (ch 10): Seijoh's number 4 hits from the net at 23-20 and 24-20, when the rotation puts him in the back row.
- H-017 (ch 14): Noya's place in the Neighborhood rotation may break the libero rules.
- H-020 (ch 15): Read as the score before the rally, the face ball makes 2-3 and the next point 3-3.
- H-026 (ch 19): Nekoma won the rally, so Nekoma serve, yet Nagi walks to "the end line" as if he were serving.
- H-032 (ch 24): Aone blocks in Date Tech rotations where he has to be in the back row; the 10-5 time-out can't fall where it does.
- H-033 (ch 25): Date Tech's number 1 is front row at his quick and at the last rally, four rotations apart.
- H-034 (ch 24, 25): The Continuity notes say every rally is legal, but they were checked for Karasuno only.
- H-036 (ch 26, 28): Kageyama's serve goes out, then "Seijoh sided out"; Karasuno win on Hanamaki's serve, then "kept the serve".
- H-037 (ch 27): "Ahead by three" can't reach 20-11 with the page's servers; the notes' 3-3 time-out fails too.
- H-038 (ch 28): Hanamaki serves first in set 2; the rotation says it must be Oikawa.
- H-039 (ch 28): Kunimi tips past Tanaka when both are in the back row.
- H-040 (ch 28, 29): The notes and the page disagree on who served first, and set 2's first serve depends on it.
- H-041 (ch 28): "I need your arm in two rotations", but Asahi reaches the front row after one.
- H-044 (ch 29): "Three in a row" from 18-20 to 21-20 is four.
- H-052 (ch 31): Kunimi's tip has to be a back-row attack; he can't reach the front row in two rallies.
- H-053 (ch 31): Kindaichi is at the net at 31-31, when the rotation has him in the back row.
- H-067 (ch 39): Only Bokuto's first swing at Nagi can come from the front row; the next five must be back-row swings, and the text never says so.
- H-069 (ch 40): Tora is in the back row for all four swings from 12-8 to 14-10, yet hits like a front-row wing.
- H-087 (ch 48): Shinzen are in the same rotation each time Nagi serves, so their right-side hitter can't be front row at 6-7 and back row at 24-23.
- H-093 (ch 49): No return is shown between Nagi's dig and Tsukishima's block.
- H-095 (ch 49): The ch 49 Continuity note's own rotation path fails (wrong server at 24-23, Kenma back row at 14-15).
- H-097 (ch 50): "At 14-13" only works as a result score, and then the note's rotation order fails.
- H-098 (ch 51): Score labels 7-9 and 7-10 don't add up to 8-10.

### R3. Retellings written from memory (24)

A recap, a later line of dialogue or a plan table says what an earlier scene showed, and the earlier scene shows something else.

- H-003 (ch 3): Suga says he watched Nagi read "this morning", but he arrived after the only toss.
- H-008 (ch 9): The pale boy "went up late", then "hadn't gone up once".
- H-015 (ch 13): Hinata learns "ACE" from Tanaka, but he heard Daichi read it out in ch 2.
- H-019 (ch 15): Kageyama says Hinata has "never been blocked" on his sets; Tsukishima blocked him three times in ch 4.
- H-029 (ch 23, 24): Nagi says he saw the late blocker "twice upstairs", but the upstairs scene never shows it.
- H-031 (ch 23, Arc 4 plan): The Arc 4 tables call the Date Tech rematch unpaid, but Karasuno win it in ch 24 to 25.
- H-043 (ch 28, 29, 32): Ch 29 says the serve notes were written, but the ch 28 page shows none about Oikawa's serve.
- H-048 (ch 29, 44, 49): In ch 29 Nagi pulls the eye and it comes; Arc 3 says no request ever worked.
- H-050 (ch 30): Mio's retelling contradicts set 2's own bench at 18-20.
- H-054 (ch 31, 33): In ch 31 Nagi reads the whole plan before the serve and stays silent after Ukai's "you tell me right then"; ch 33 says he saw it "one second before. Too late to say."
- H-056 (ch 35, 36): Takeda's message reads differently in ch 35 and ch 36: exams, and "a week of matches" against "a weekend, then a camp".
- H-057 (ch 2, 36): "The math had come back with everything else", but in ch 2 he couldn't solve it.
- H-070 (ch 40, 41): Nagi tells Mio the exact sign Kenma reads before he has seen the tape that shows it.
- H-071 (ch 41): A small camcorder screen from one angle can't show Nagi's eye movement.
- H-073 (ch 43): "It hasn't burned since Tokyo" admits a burn in Tokyo that never happened, and Ukai never asks.
- H-079 (ch 45): Ukai watched Asahi go small "for a whole year", but he started coaching in April.
- H-080 (ch 18, 45): Ukai remembers Nagi pointing from the bench in ch 18; ch 18 only has the notebook.
- H-082 (ch 46, 48, 49): "Second whole set of his life on the wing" forgets ch 39 and ch 45 (and Satoshi); ch 48 and 49 count one short too.
- H-085 (ch 47): The recap merges the ch 5 freeze with the later dig.
- H-091 (ch 49): "My feet, probably" forgets that Kenma already reads his heels.
- H-094 (ch 49): From the deep back corner (the text says Kenma is six meters away; it is nine or more) he picks out Kenma's word, though ch 43 says he can only pick out one sound sitting still with his eyes shut.
- H-096 (ch 50): They shout "every evening of the camp", but they were silent until day 6.
- H-099 (ch 51): "His legs were always fine" contradicts the heavy legs after the eye.
- H-100 (ch 52): "It only lasts a second, and only on one person" contradicts the two-rally and setter-then-ace firings at camp.

### R5. Canon and rule facts changed without a mark (16)

Canon results, places, ages and turning points moved, or a canon trigger was handed to Nagi, and the Continuity notes either say nothing or say the wrong thing.

- H-021 (ch 15): Yamaguchi's canon trip to Shimada now follows Nagi's pitch, and no note says why.
- H-023 (ch 17): Noya makes Asahi apologize "for taking his spot", but against Seijoh the spot was Nagi's.
- H-024 (ch 17): **Not a hole (settled Dec 17).** High school federation score sheets allowed up to 14 players (Yamagata notice, April 2013; see RULES_2012.md, Players). Ganesh: thirteen is legal everywhere in the book, nationals included. Jersey 13 stays.
- H-027 (ch 20, 27, 34): Nagi teaches Tanaka "Foot says cross. Hand says line.", and Tanaka later says "You taught me the foot thing"; Tanaka's straight is his own canon weapon, found much later.
- H-035 (ch 25): The ch 25 Continuity block calls the 25-22 score invented; it is canon.
- H-042 (ch 28): Kageyama's set-2 change comes from his own questions to Suga, where canon has Suga's advice.
- H-047 (ch 29): At 24 Nagi reads the set to Iwaizumi and wins set 2; canon gives that read to Kageyama, who pulls Tsukishima into the block.
- H-055 (ch 33, 34): Nagi's dinner observation becomes the trigger for Hinata's canon eyes-open decision.
- H-058 (ch 36): "If you fail, you don't come to Tokyo", yet Hinata and Kageyama fail and come.
- H-060 (ch 37, 38, 40): Kageyama fails English; in canon he fails Japanese.
- H-061 (ch 37 to 52): Hinata and Kageyama's run to Shiratorizawa and their meeting with Ushijima never happens, on or off the page.
- H-065 (ch 38 to 40): Trip 1 is at Fukurodani; in canon Kuroo and Kai meet the bus at Nekoma High.
- H-068 (ch 39, 41, 48): Karasuno lose every trip 1 game and the Continuity says canon does too; canon has them beat Shinzen 25-21.
- H-072 (ch 42): Ikkei is seventy-one; canon makes him sixty-nine.
- H-078 (ch 45): The book says a libero may only finger-set from behind the line; the real rule only limits the attack above the net.
- H-089 (ch 49): Ukai talks about Yaku's serve, but Yaku is the libero and can't serve.

### R4. Calendar edits left half done (9)

The 2012 re-dating and commit 26884d1 ("three weeks after Seijoh") changed datelines and notes, while the prose around them kept the old chain.

- H-002 (ch 1, 2, 6, 21): Ch 1's "first week" of school clashes with the form home "on Friday", ch 6's Golden Week count and ch 21's "week before Golden Week".
- H-022 (ch 16): Golden Week is written as one block; in 2012 May 1 and 2 were school days [memory].
- H-028 (ch 21): Shimada saw Nagi skip warm-up "last week", but last Sunday was the camp.
- H-059 (ch 36, 37, 38): Ch 37's dateline says three weeks after Seijoh, but the prose is still the first Monday back; two weeks (Jun 11 to 24) vanish.
- H-063 (ch 38): Results day count is left from the old one-week chain.
- H-064 (ch 38): Term ends Fri Jul 6, but Saitama is "when the summer holidays start" and Jul 9 to 20 are school days.
- H-086 (ch 47): The fight is 18 days before camp day 7; prose and its own Continuity disagree.
- H-092 (ch 49): Tokyo is "nearly four weeks ago" in ch 49; it is three weeks (20 days), and the chapter's own two counts disagree.
- H-105 (ch 43 to 52): The bible's camp is Sun Jul 22 to Sat Jul 28; the book's runs eight days from Sat Jul 21.

### R2. Too much inside one moment (9)

A held ball or a long airtime is used to slow time for talk or a read, which breaks the catch rule or the clock of the rally.

- H-004 (ch 5): The first eye moment freezes him, yet he covers half the back court before the ball lands.
- H-018 (ch 14, 15): At the Neighborhood climax Suga holds the ball at the top of the set through four shouted lines and Asahi's approach: a catch.
- H-025 (ch 18): In the Nekoma match Kenma catches and holds the ball, again and again, and the notebook says so.
- H-030 (ch 23): The setter "caught" the ball and pushed it; read literally that's a held ball with no whistle.
- H-045 (ch 29): Five words are spoken inside one tip's flight.
- H-046 (ch 29): Seeing double, he hits the outer fingertips of one hand.
- H-076 (ch 44): Three steps back, a turn and a wait can't fit between Bokuto's arm going back and the block touch.
- H-083 (ch 46): Akaashi's call at the top of Bokuto's jump leaves no time to hear it and change the hit.
- H-090 (ch 49): Yaku digs, stands, looks and speaks while Nagi is still in the air and the rally is live.

### R6. One-offs (24)

Everything else: props, places, sky, medical handling, dropped promises, thin side characters, and the Dec 17 Satoshi rule not yet carried through.

- H-001 (ch 1): The ball is in the hedge, then under his arm, then picked out of the hedge again.
- H-009 (ch 10): Takeda holds the notebook shut, then "closed the notebook".
- H-011 (ch 10, 11): Mom promises a celebration meal for the next day; ch 11 never has it.
- H-012 (ch 2, 11): Tanaka holds the only key, but Daichi waits to lock up after Tanaka has gone.
- H-013 (ch 11, 37): Nagi's offer of exam help to Kageyama is forgotten when the exams come.
- H-014 (ch 12, 13): The "on your tab" debt to Ukai is never mentioned again, not even in ch 52 at his counter.
- H-016 (ch 13): Ukai's "Ask me again Wednesday" is never followed up; the ch 13 Continuity note says it must be.
- H-049 (ch 29, 30, 32): The nurse says head forward, then "Lie down"; a bad headache and they wait three hours instead of going to a hospital.
- H-051 (ch 31): A low voice from the rail is heard "in the quiet" while the Seijoh girls scream.
- H-062 (ch 37, 38): 38 minus eight is 30, still a pass; Monday practice sits beside "the gym was locked all week".
- H-066 (ch 39): At 5:40 a.m. in July Sendai is in full daylight, not dawn.
- H-074 (ch 43, 45): Ukai quotes the doctor's screen rule, but Nagi only gave him the number 120.
- H-075 (ch 43): After the ch 33 promise Nagi serves at a weakness without telling Ukai first.
- H-077 (ch 44): The moon on Jul 25 at 9:20 p.m. is a half moon in the south-west, not a huge orange one.
- H-081 (ch 45): Half a step wide resets the count, though Yaku's own rule allows one step.
- H-084 (ch 42 to 51): Six clever people clock Nagi in five camp chapters, and the camp guests mostly appear inside his lessons.
- H-088 (ch 48 to 50): Asahi, the ace, sits three straight games while Nagi plays his spot, on the same stiff-back reason each time.
- H-101 (ch 52): Mio says he called on the bus, but the nightly 9:30 call is missing on the barbecue night.
- H-102 (ch 52, Arc 4 plan): Hinata now has Satoshi's name, number, position, injury and city, and the Arc 4 plan has him ask about Tokyo, against the rule that nobody from Satoshi's life exists.
- H-103 (ch 1, 6, 10): Satoshi worked eight years in the V.League; Nagi watches V.League tape and never notices that none of those clubs or players exist.
- H-104 (ch Arc 4 plan): The Arc 4 plan's "Osaka image" breaks the plan's own Sendai rule.
- H-106 (ch 1 to 41): The shrine sits near the top of Nagi's hill, and also one block from the school's back gate.
- H-107 (ch 2 to 48): Narita and Kinoshita never choose anything; they count and nod.
- H-108 (ch 4 to 52): Kiyoko is in 23 chapters with one choice of her own (recruiting Yachi).

## Left for Ganesh

- H-068: trip 1 game 4. Keep canon's win over Shinzen (the rule since Dec 17 is canon results fixed), or keep the loss and log it as a vertical change. The notes are wrong either way.
- H-047: ch 29 set point. The bible marks Nagi's carry of set 2 as deliberate; the read at 24 is still Kageyama's canon turn. Give it back, or confirm the carry includes it.
- H-027: Tanaka's foot lesson (ch 20, 27, 34). Cut it, or shrink it to Nagi watching Tanaka's feet, so the line shot stays Tanaka's own.
- H-055: Hinata's eyes-open ask. Keep Nagi's dinner line as the trigger and mark it, or let Hinata's own memory carry it.
- H-102 to H-104: how far the Dec 17 rule (nobody from Satoshi's life exists in Nagi's world) reaches: the ch 52 "Sendai" and number details, the V.League tape, the Arc 4 plan hooks.
- H-024 and H-105: two facts to settle. H-024 is settled: not a hole (up to 14 on a high school score sheet; RULES_2012.md). Still open: whether the bible or the book has the camp dates right.

## Every open finding

Severity: Major / Minor / Cosmetic. Root: see the sections above. Sources: rows in CHATGPT_CHECK (SS-, U-), CLOCK, KNOWLEDGE, PLACES, MATCHES (MAT), CANON, NAGI, THREADS and PEOPLE (PPL), all in this folder.

| ID | Severity | Verdict | Chapters | Root | What breaks | Fix idea | Sources |
|---|---|---|---|---|---|---|---|
| H-001 | Cosmetic | Confirmed | 1 | R6 | The ball is in the hedge, then under his arm, then picked out of the hedge again. | Cut "and the ball under one of them" from the Mio window beat. | SS-001 |
| H-002 | Minor | Confirmed | 1, 2, 6, 21 | R4 | Ch 1's "first week" of school clashes with the form home "on Friday", ch 6's Golden Week count and ch 21's "week before Golden Week". | Pick one anchor and line ch 1, 6 and 21 up to it: ChatGPT proposes the second week (Mon Apr 9); the clock audit keeps Apr 2 and makes ch 21 "two weeks before Golden Week". Either way the form can't come home on a Friday before school starts; bible Calendar. | SS-002, U-02, CLK-01 |
| H-003 | Minor | Confirmed | 3 | R3 | Suga says he watched Nagi read "this morning", but he arrived after the only toss. | Suga is at the door earlier and sees the one toss, or he cites what he did see. | SS-005 |
| H-004 | Minor | Confirmed | 5 | R2 | The first eye moment freezes him, yet he covers half the back court before the ball lands. | He gets two or three steps and the ball lands well beyond him; keep the miss. | SS-007 |
| H-005 | Minor | Unexplained | 5 | R1 | Tsukishima's side is receiving, then Nagi's side attacks with no ball sent back. | One clause: Tsukishima's side sends a free ball back over and Nagi's side passes it. | SS-009 |
| H-006 | Minor | Confirmed | 8 | R1 | Kindaichi blocks in two Seijoh rotations that can't both have him in the front row. | Make the 4-9 and 5-10 blocker Seijoh's other middle (or the end blocker) and keep Kindaichi's stare. | MAT1-03 |
| H-007 | Cosmetic | Unexplained | 8 | R1 | "At X-Y" read as the score before the rally makes Hinata's error 11-25, not 10-25. | "At 9-24" or "A Tanaka spike off the block made it 10-24". | MAT1-10 |
| H-008 | Cosmetic | Confirmed | 9 | R3 | The pale boy "went up late", then "hadn't gone up once". | "and the boy had gone up once, late". | SS-010, MAT1-07 |
| H-009 | Cosmetic | Confirmed | 10 | R6 | Takeda holds the notebook shut, then "closed the notebook". | Takeda opens the notebook mid-speech to check a word. | SS-012 |
| H-010 | Minor | Unexplained | 10 | R1 | Seijoh's number 4 hits from the net at 23-20 and 24-20, when the rotation puts him in the back row. | Say number 4 came "from behind the line" at 23-20 and 24-20 (legal back-row attack), or give one of the two balls to Seijoh's other outside hitter. | MAT1-08 |
| H-011 | Cosmetic | Unexplained | 10, 11 | R6 | Mom promises a celebration meal for the next day; ch 11 never has it. | One clause in ch 11's home beat, or let it go. | THR-03 |
| H-012 | Cosmetic | Unexplained | 2, 11 | R6 | Tanaka holds the only key, but Daichi waits to lock up after Tanaka has gone. | "Daichi, who was waiting by the door for Tanaka to bring back the key" or "who had the captain's spare". | PLC-02 |
| H-013 | Cosmetic | Unexplained | 11, 37 | R6 | Nagi's offer of exam help to Kageyama is forgotten when the exams come. | In ch 37 Nagi is on Classical with Suga, so one line: Kageyama glances at Nagi, Nagi lifts his Classical book, Kageyama goes to Tsukishima. | THR-04 |
| H-014 | Cosmetic | Unexplained | 12, 13 | R6 | The "on your tab" debt to Ukai is never mentioned again, not even in ch 52 at his counter. | Ch 52 at the Sakanoshita counter: Nagi puts down 40 yen with the puddings; Ukai pushes it back, "Tab." (ch 52, WN 099). Or leave and add to 10s section 9. | THR-01 |
| H-015 | Minor | Confirmed | 13 | R3 | Hinata learns "ACE" from Tanaka, but he heard Daichi read it out in ch 2. | Hinata shouts it for Noya: "Noya-senpai! Kiyose wrote ACE!" | SS-013 |
| H-016 | Minor | Confirmed | 13 | R6 | Ukai's "Ask me again Wednesday" is never followed up; the ch 13 Continuity note says it must be. | Cut "Ask me again Wednesday." (ch 13), or add one line in ch 15 to 17 where Ukai checks the landings. | U-11, THR-02 |
| H-017 | Cosmetic | Confirmed | 14 | R1 | Noya's place in the Neighborhood rotation may break the libero rules. | Put Nagi's second roll and Noya's dig in the rally that ends 1-3, before the rotation. | SS-017 |
| H-018 | Major | Confirmed | 14, 15 | R2 | At the Neighborhood climax Suga holds the ball at the top of the set through four shouted lines and Asahi's approach: a catch. | Put the shouts in the flight of Noya's high save, with Suga's feet turning under the falling ball, then the set with no pause (ch 14 end, ch 15 opening, both Continuity blocks). | SS-015, MAT1-04 |
| H-019 | Minor | Confirmed | 15 | R3 | Kageyama says Hinata has "never been blocked" on his sets; Tsukishima blocked him three times in ch 4. | "Not once since the quick." | SS-016, MAT1-06 |
| H-020 | Cosmetic | Unexplained | 15 | R1 | Read as the score before the rally, the face ball makes 2-3 and the next point 3-3. | "at 2-1" (the face ball makes 2-2), or say the rally was replayed. | MAT1-09 |
| H-021 | Minor | Unexplained | 15 | R5 | Yamaguchi's canon trip to Shimada now follows Nagi's pitch, and no note says why. | Yamaguchi goes to Shimada alone first; Nagi finds out later and asks to join (or asks to learn only the toss from Yamaguchi). | CAN-09 |
| H-022 | Cosmetic | Unexplained | 16 | R4 | Golden Week is written as one block; in 2012 May 1 and 2 were school days [memory]. | "the gap day in Golden Week, with school let out for the club camp" or drop "most of Japan". | CLK-10 |
| H-023 | Minor | Unexplained | 17 | R5 | Noya makes Asahi apologize "for taking his spot", but against Seijoh the spot was Nagi's. | Asahi bows to Ennoshita, then turns to Nagi; Nagi: "It was Ennoshita-san's first." | SS-019 |
| H-024 | None | Not a hole (settled Dec 17) | 17 | R5 | Thirteen jerseys, but a 2012 tournament roster may allow only twelve. | No change: high school federation score sheets allowed up to 14 players (Yamagata notice, April 2013, rule 7.3.5.4 note; RULES_2012.md, Players). Jersey 13 stays. | U-17 |
| H-025 | Minor | Confirmed | 18 | R2 | In the Nekoma match Kenma catches and holds the ball, again and again, and the notebook says so. | Kenma gets under the ball late and keeps his hands up an extra beat before it arrives, so the delay is before contact; notebook line to "He waits 1 beat to make me look." | MAT1-05 |
| H-026 | Cosmetic | Unexplained | 19 | R1 | Nekoma won the rally, so Nekoma serve, yet Nagi walks to "the end line" as if he were serving. | "Nagi went back to his spot on the left". | MAT1-11 |
| H-027 | Major | Confirmed | 20, 27, 34 | R5 | Nagi teaches Tanaka "Foot says cross. Hand says line.", and Tanaka later says "You taught me the foot thing"; Tanaka's straight is his own canon weapon, found much later. | Tanaka's comeback point is his own hard spike (canon); the ch 20 lesson goes or becomes Tanaka asking Nagi only to watch his feet; the line shot stays a camp goal Ukai sets. | CAN-01 |
| H-028 | Cosmetic | Confirmed | 21 | R4 | Shimada saw Nagi skip warm-up "last week", but last Sunday was the camp. | "I saw you skip it last time." | SS-021 |
| H-029 | Minor | Unexplained | 23, 24 | R3 | Nagi says he saw the late blocker "twice upstairs", but the upstairs scene never shows it. | One upstairs line where the outside blocker lags when the middle runs right. | SS-023 |
| H-030 | Cosmetic | Confirmed | 23 | R2 | The setter "caught" the ball and pushed it; read literally that's a held ball with no whistle. | "took it at the top of his reach" or "met it". | MAT2A-04 |
| H-031 | Cosmetic | Confirmed | 23, Arc 4 plan | R3 | The Arc 4 tables call the Date Tech rematch unpaid, but Karasuno win it in ch 24 to 25. | Give Futakuchi a new line after the ch 25 loss, or retitle 10s row 29 as a new Date Tech beat (planning/arc4/08_continuity.md row 29, 10_structure.md row 29). | THR-05 |
| H-032 | Minor | Confirmed | 24 | R1 | Aone blocks in Date Tech rotations where he has to be in the back row; the 10-5 time-out can't fall where it does. | Give the big one his three back-row rotations on the page (Hinata's quicks land against the other middle while he's out), and move the 10-5 time-out to a score where Date Tech has sided out six times (e.g. 10-6). | MAT2A-01 |
| H-033 | Minor | Confirmed | 25 | R1 | Date Tech's number 1 is front row at his quick and at the last rally, four rotations apart. | Make the stuff "the captain with the band and the big one" (the number 6 needles the captain), or have the number 1's answering quick come after the stuff. | MAT2A-02 |
| H-034 | Cosmetic | Confirmed | 24, 25 | R1 | The Continuity notes say every rally is legal, but they were checked for Karasuno only. | When the notes are redone, add a Date Tech rotation line per set (front-row stints for the big one and the number 1). | MAT2A-03 |
| H-035 | Cosmetic | Confirmed | 25 | R5 | The ch 25 Continuity block calls the 25-22 score invented; it is canon. | Move 25-22 to "Canon covered" in the ch 25 Continuity block. | MAT2A-05 |
| H-036 | Cosmetic | Confirmed | 26, 28 | R1 | Kageyama's serve goes out, then "Seijoh sided out"; Karasuno win on Hanamaki's serve, then "kept the serve". | "Seijoh scored on the next rally" and "Karasuno won the serve back". | SS-024, MAT2B-02 |
| H-037 | Minor | Confirmed | 27 | R1 | "Ahead by three" can't reach 20-11 with the page's servers; the notes' 3-3 time-out fails too. | "ahead by four"; notes: timeout at 3-4, then 8 and 16 rallies to 20-11. | MAT2B-01 |
| H-038 | Minor | Confirmed | 28 | R1 | Hanamaki serves first in set 2; the rotation says it must be Oikawa. | Oikawa serves there, a quiet first serve Daichi passes; 3410 and 3412 follow. | MAT2B-03 |
| H-039 | Minor | Confirmed | 28 | R1 | Kunimi tips past Tanaka when both are in the back row. | Kunimi's tip and Ennoshita's line move to an earlier Seijoh point; 15-15 goes to a front-row hitter. | MAT2B-04 |
| H-040 | Cosmetic | Confirmed | 28, 29 | R1 | The notes and the page disagree on who served first, and set 2's first serve depends on it. | Notes only: Seijoh served first in set 1 (the page allows it; the log runs clean). | MAT2B-05 |
| H-041 | Minor | Confirmed | 28 | R1 | "I need your arm in two rotations", but Asahi reaches the front row after one. | "I need your arm next rotation". | SS-026, MAT2B-06 |
| H-042 | Minor | Confirmed | 28 | R5 | Kageyama's set-2 change comes from his own questions to Suga, where canon has Suga's advice. | Give the two questions to Suga (or cut them and let Kageyama go to Tsukishima after watching Suga). | CAN-03 |
| H-043 | Minor | Confirmed | 28, 29, 32 | R3 | Ch 29 says the serve notes were written, but the ch 28 page shows none about Oikawa's serve. | Ch 29: "He'd watched for them yesterday from the rail, and again this morning". | KNW-04 |
| H-044 | Cosmetic | Confirmed | 29 | R1 | "Three in a row" from 18-20 to 21-20 is four. | "four in a row". | MAT2B-07 |
| H-045 | Cosmetic | Confirmed | 29 | R2 | Five words are spoken inside one tip's flight. | Keep "TIP!" alone; Noya reads the rest. | MAT2B-08 |
| H-046 | Minor | Unexplained | 29 | R2 | Seeing double, he hits the outer fingertips of one hand. | One beat where he shuts one eye at the top, or the two hands come together as he jumps. | SS-027, MAT2B-09 |
| H-047 | Major | Confirmed | 29 | R5 | At 24 Nagi reads the set to Iwaizumi and wins set 2; canon gives that read to Kageyama, who pulls Tsukishima into the block. | Nagi carries the run to 24-23, then at set point Kageyama pulls Tsukishima onto Iwaizumi and they block it; Nagi sees it from the back row with the nosebleed starting. | CAN-02 |
| H-048 | Major | Confirmed | 29, 44, 49 | R3 | In ch 29 Nagi pulls the eye and it comes; Arc 3 says no request ever worked. | Ch 44: one line that the Seijoh pull worked once and cost the nosebleed, and tonight he asks without pulling. | NAG-01 |
| H-049 | Minor | Confirmed | 29, 30, 32 | R6 | The nurse says head forward, then "Lie down"; a bad headache and they wait three hours instead of going to a hospital. | Nurse: "Sit up. Lean forward. Keep pinching." Then he lies with the cold pack after the bleed stops; one line that the nurse phoned the Sunday duty eye clinic. | SS-028 |
| H-050 | Cosmetic | Confirmed | 30 | R3 | Mio's retelling contradicts set 2's own bench at 18-20. | Mio: "had had his arms crossed since Nagi went on". | MAT2B-10 |
| H-051 | Minor | Unexplained | 31 | R6 | A low voice from the rail is heard "in the quiet" while the Seijoh girls scream. | Put Shimada's line a beat later: "When the screaming died, Nagi heard ...", or make it not low: "Shimada's voice, loud in the gap". | PLC-03 |
| H-052 | Minor | Confirmed | 31 | R1 | Kunimi's tip has to be a back-row attack; he can't reach the front row in two rallies. | Make both tells back-row ones: a half-speed dig, a ball he lets go. | MAT2B-11 |
| H-053 | Minor | Confirmed | 31 | R1 | Kindaichi is at the net at 31-31, when the rotation has him in the back row. | "gone before the block had left the floor". | MAT2B-12 |
| H-054 | Major | Confirmed | 31, 33 | R3 | In ch 31 Nagi reads the whole plan before the serve and stays silent after Ukai's "you tell me right then"; ch 33 says he saw it "one second before. Too late to say." | In ch31 the eyes switch to the feet as the pass goes up (Oikawa's talk stays before the serve), so ch31 matches ch33. | SS-029, MAT2B-13, NAG-04 |
| H-055 | Minor | Confirmed | 33, 34 | R5 | Nagi's dinner observation becomes the trigger for Hinata's canon eyes-open decision. | Hinata's own memory of the block is the only trigger (Nagi says nothing at dinner, or only "I saw it too late"); either move the ask to trip 1 day 2 after Lev's touches, or keep the date and mark it deliberate without Nagi's credit. | CAN-04, NAG-05 |
| H-056 | Minor | Confirmed | 35, 36 | R3 | Takeda's message reads differently in ch 35 and ch 36: exams, and "a week of matches" against "a weekend, then a camp". | Ch 35 gives the gist without italics ("practice matches in Tokyo"); Nagi: "Only that it's after exams." | SS-030, CLK-05 |
| H-057 | Minor | Confirmed | 2, 36 | R3 | "The math had come back with everything else", but in ch 2 he couldn't solve it. | "The math he'd fought back into since April". | SS-031 |
| H-058 | Minor | Unexplained | 36 | R5 | "If you fail, you don't come to Tokyo", yet Hinata and Kageyama fail and come. | Takeda wins a softer condition: a passed make-up counts if a family drives them down. | SS-034 |
| H-059 | Major | Confirmed | 36, 37, 38 | R4 | Ch 37's dateline says three weeks after Seijoh, but the prose is still the first Monday back; two weeks (Jun 11 to 24) vanish. | Make ch36's deadline "the Monday before exam week", keep Nagi on light work two more weeks, "for two weeks the net had stayed rolled up". | SS-033, U-30, CLK-02 |
| H-060 | Minor | Confirmed | 37, 38, 40 | R5 | Kageyama fails English; in canon he fails Japanese. | Kageyama says "Japanese. Reading." in ch 37 and ch 38; Kenma's line says "failing a test". | CAN-07 |
| H-061 | Minor | Unexplained | 37 to 52 | R5 | Hinata and Kageyama's run to Shiratorizawa and their meeting with Ushijima never happens, on or off the page. | One line in ch 37 or 38 (the two come back late from a run, "We saw Ushiwaka"), or a Continuity note that it happens off page before trip 1. | CAN-10 |
| H-062 | Cosmetic | Confirmed | 37, 38 | R6 | 38 minus eight is 30, still a pass; Monday practice sits beside "the gym was locked all week". | "Nine more marks wrong"; "the gym was locked from Tuesday". | SS-035, U-35 |
| H-063 | Cosmetic | Confirmed | 38 | R4 | Results day count is left from the old one-week chain. | "nearly a month ago". | CLK-03 |
| H-064 | Minor | Confirmed | 38 | R4 | Term ends Fri Jul 6, but Saitama is "when the summer holidays start" and Jul 9 to 20 are school days. | "the last day of exams week"; keep "the day before the bus". | CLK-04 |
| H-065 | Minor | Confirmed | 38 to 40 | R5 | Trip 1 is at Fukurodani; in canon Kuroo and Kai meet the bus at Nekoma High. | Trip 1 is at Nekoma High: Kuroo and Kai meet the bus. | CAN-06 |
| H-066 | Cosmetic | Confirmed | 39 | R6 | At 5:40 a.m. in July Sendai is in full daylight, not dawn. | "It was already light. The street lamps along the school wall had just gone off". | CLK-06 |
| H-067 | Minor | Unexplained | 39 | R1 | Only Bokuto's first swing at Nagi can come from the front row; the next five must be back-row swings, and the text never says so. | Spread the three tries over two front-row turns, or name the pipe. | MAT3-01 |
| H-068 | Major | Confirmed | 39, 41, 48 | R5 | Karasuno lose every trip 1 game and the Continuity says canon does too; canon has them beat Shinzen 25-21. | Left for Ganesh: keep the canon win (game 4, Hinata's eyes-shut quick ends it; Mio's count and Tanaka's camp line follow) or log the loss as a vertical change; either way fix the notes at arc3.md:977, 1886, 4423. | CAN-05, MAT3-02 |
| H-069 | Minor | Unexplained | 40 | R1 | Tora is in the back row for all four swings from 12-8 to 14-10, yet hits like a front-row wing. | Give those balls to Fukunaga or Kuroo, or move Tora's swings after 15-10. | MAT3-03 |
| H-070 | Minor | Unexplained | 40, 41 | R3 | Nagi tells Mio the exact sign Kenma reads before he has seen the tape that shows it. | Make it a guess: "I think it's my feet." The tape then confirms it. | KNW-05 |
| H-071 | Minor | Unexplained | 41 | R3 | A small camcorder screen from one angle can't show Nagi's eye movement. | Make the eye flick his memory; the tape shows only heels and timing. | SS-038 |
| H-072 | Cosmetic | Confirmed | 42 | R5 | Ikkei is seventy-one; canon makes him sixty-nine. | Make it "sixty-eight" (collapsed last year). | CAN-08 |
| H-073 | Minor | Confirmed | 43 | R3 | "It hasn't burned since Tokyo" admits a burn in Tokyo that never happened, and Ukai never asks. | "It hasn't burned at all. Tokyo only stung." | SS-039, KNW-02 |
| H-074 | Cosmetic | Unexplained | 43, 45 | R6 | Ukai quotes the doctor's screen rule, but Nagi only gave him the number 120. | At arc3.md:2427 add "And two hours of screens." | KNW-03 |
| H-075 | Minor | Unexplained | 43 | R6 | After the ch 33 promise Nagi serves at a weakness without telling Ukai first. | One line: Nagi tells Ukai before he goes in at 14-17, or Ukai adds "Next time, before you serve it." | KNW-06 |
| H-076 | Minor | Confirmed | 44 | R2 | Three steps back, a turn and a wait can't fit between Bokuto's arm going back and the block touch. | Start the retreat on the earlier pattern, finish under the high deflection, Kuroo landed before he catches it. | SS-041, MAT3-04 |
| H-077 | Cosmetic | Confirmed | 44 | R6 | The moon on Jul 25 at 9:20 p.m. is a half moon in the south-west, not a huge orange one. | A half moon "low over the penalty hill, going down" and white or yellow, not "huge ... orange". | CLK-07 |
| H-078 | Minor | Confirmed | 45 | R5 | The book says a libero may only finger-set from behind the line; the real rule only limits the attack above the net. | "which a libero has to do from back there if Tanaka is going to hit it above the net". | SS-042, MAT3-05 |
| H-079 | Minor | Confirmed | 45 | R3 | Ukai watched Asahi go small "for a whole year", but he started coaching in April. | "since April". | SS-052 |
| H-080 | Minor | Confirmed | 18, 45 | R3 | Ukai remembers Nagi pointing from the bench in ch 18; ch 18 only has the notebook. | Ukai first saw it written in the notebook. | SS-053, KNW-01 |
| H-081 | Minor | Confirmed | 45 | R6 | Half a step wide resets the count, though Yaku's own rule allows one step. | "a step and a half wide". | SS-060 |
| H-082 | Minor | Confirmed | 46, 48, 49 | R3 | "Second whole set of his life on the wing" forgets ch 39 and ch 45 (and Satoshi); ch 48 and 49 count one short too. | "second whole set at this camp", and same in the third and fourth counts. | SS-051, MAT3-06 |
| H-083 | Minor | Unexplained | 46 | R2 | Akaashi's call at the top of Bokuto's jump leaves no time to hear it and change the hit. | Akaashi calls it at the plant or take-off. | MAT3-07 |
| H-084 | Minor | Unexplained | 42 to 51 | R6 | Six clever people clock Nagi in five camp chapters, and the camp guests mostly appear inside his lessons. | Cut Lev's line or Nekomata's "fine analyst", and give one of the slots to Tsukishima's dryness or to nobody. | NAG-09, PPL-03 |
| H-085 | Minor | Confirmed | 47 | R3 | The recap merges the ch 5 freeze with the later dig. | Split into two beats: froze on the first quick, dug the cut-across. | NAG-02 |
| H-086 | Cosmetic | Confirmed | 47 | R4 | The fight is 18 days before camp day 7; prose and its own Continuity disagree. | "two and a half weeks ago" or "before the camp". | CLK-08 |
| H-087 | Minor | Confirmed | 48 | R1 | Shinzen are in the same rotation each time Nagi serves, so their right-side hitter can't be front row at 6-7 and back row at 24-23. | Serve the outside hitter at 6-7, or at 24-23 put the right-side hitter at the net. | MAT3-08 |
| H-088 | Minor | Unexplained | 48 to 50 | R6 | Asahi, the ace, sits three straight games while Nagi plays his spot, on the same stiff-back reason each time. | Keep ch 48 and 50; in ch 49 let Asahi start and Nagi come in for a rotation only, or give Asahi a point he wins from the bench role. | PPL-04 |
| H-089 | Minor | Confirmed | 49 | R5 | Ukai talks about Yaku's serve, but Yaku is the libero and can't serve. | Name a Nekoma server who serves, e.g. Kai. | SS-043, MAT3-09 |
| H-090 | Minor | Confirmed | 49 | R2 | Yaku digs, stands, looks and speaks while Nagi is still in the air and the rally is live. | Nagi laughs after landing; Yaku speaks after the rally. | SS-056, MAT3-11 |
| H-091 | Minor | Unexplained | 49 | R3 | "My feet, probably" forgets that Kenma already reads his heels. | "Where my weight sits. The front of my feet." | SS-062 |
| H-092 | Minor | Confirmed | 49 | R4 | Tokyo is "nearly four weeks ago" in ch 49; it is three weeks (20 days), and the chapter's own two counts disagree. | "three weeks ago". | U-31, CLK-09 |
| H-093 | Cosmetic | Unexplained | 49 | R1 | No return is shown between Nagi's dig and Tsukishima's block. | One clause naming who put the ball back over. | U-38 |
| H-094 | Minor | Unexplained | 49 | R3 | From the deep back corner (the text says Kenma is six meters away; it is nine or more) he picks out Kenma's word, though ch 43 says he can only pick out one sound sitting still with his eyes shut. | Fix the distance and show the week of listening has sharpened it. | MAT3-10 |
| H-095 | Cosmetic | Confirmed | 49 | R1 | The ch 49 Continuity note's own rotation path fails (wrong server at 24-23, Kenma back row at 14-15). | Replace with a fitting order (log below). | MAT3-12 |
| H-096 | Minor | Confirmed | 50 | R3 | They shout "every evening of the camp", but they were silent until day 6. | "every evening since they'd started shouting again". | SS-055 |
| H-097 | Cosmetic | Unexplained | 50 | R1 | "At 14-13" only works as a result score, and then the note's rotation order fails. | "at 13-13", and give the 14-17 block to Hinata (then the note's order fits). | MAT3-13 |
| H-098 | Minor | Confirmed | 51 | R1 | Score labels 7-9 and 7-10 don't add up to 8-10. | Word the labels as results: "Konoha's line made it 7-9", "Sarukui's made it 7-10". | SS-044, MAT3-14 |
| H-099 | Minor | Confirmed | 51 | R3 | "His legs were always fine" contradicts the heavy legs after the eye. | Legs heavy and he laughs anyway. | SS-066 |
| H-100 | Minor | Confirmed | 52 | R3 | "It only lasts a second, and only on one person" contradicts the two-rally and setter-then-ace firings at camp. | "Usually a second" and Mio reminds him of Ubugawa's two rallies. | SS-046, NAG-03 |
| H-101 | Minor | Unexplained | 52 | R6 | Mio says he called on the bus, but the nightly 9:30 call is missing on the barbecue night. | One line at the barbecue: he skips or cuts short the 9:30 call. | SS-048 |
| H-102 | Minor | Unexplained | 52, Arc 4 plan | R6 | Hinata now has Satoshi's name, number, position, injury and city, and the Arc 4 plan has him ask about Tokyo, against the rule that nobody from Satoshi's life exists. | Drop "Sendai" (keep "A long time ago."), and cut the Tokyo hook from planning/arc4/06_soul.md; add to 08_continuity.md "nobody looks him up". | NAG-06 |
| H-103 | Minor | Unexplained | 1, 6, 10 | R6 | Satoshi worked eight years in the V.League; Nagi watches V.League tape and never notices that none of those clubs or players exist. | One line in ch 6 or ch 14: the tape is full of strangers, no club he knew, and he stops looking for them. | NAG-07 |
| H-104 | Cosmetic | Unexplained | Arc 4 plan | R6 | The Arc 4 plan's "Osaka image" breaks the plan's own Sendai rule. | Change "Osaka image" to "Sendai image". | NAG-08 |
| H-105 | Cosmetic | Unexplained | 43 to 52 | R4 | The bible's camp is Sun Jul 22 to Sat Jul 28; the book's runs eight days from Sat Jul 21. | Bible line: "the midnight bus leaves Fri Jul 20; the camp runs Sat Jul 21 to Sat Jul 28 (eight days counting arrival)". | CLK-11 |
| H-106 | Minor | Unexplained | 1 to 41 | R6 | The shrine sits near the top of Nagi's hill, and also one block from the school's back gate. | Keep the shrine near home (ch 1, ch 6, ch 11, ch 33, ch 41) and give the school path its own landmark: ch 34 "where the path came around by the bike sheds" / ch 37 "When Nagi came past the gate" / ch 4 "from the side path". | PLC-01 |
| H-107 | Cosmetic | Unexplained | 2 to 48 | R6 | Narita and Kinoshita never choose anything; they count and nod. | One small beat each, e.g. Kinoshita asks Nagi for the same 20-minute feeds in ch 37 or 48. | PPL-01 |
| H-108 | Minor | Unexplained | 4 to 52 | R6 | Kiyoko is in 23 chapters with one choice of her own (recruiting Yachi). | Give her one decision at camp (she sets the camcorder plan with Yachi, or overrules Nagi on ice). | PPL-02 |

## Preference (taste, not holes)

- Too many people clock or praise Nagi, and "You were there" repeats (SS-049, SS-065, NAGI P-07; the countable part is H-084).
- Repeated wording: "eight years" 25 times in 18 chapters, Satoshi-scale counts back in Arc 3, the bench simile in four eye digs, "That one was theirs", a repeated "Tomorrow" line (NAGI P-02, P-03, P-06; SS-020, SS-003).
- The eye fires nine times in ch 39 to 51; "used occasionally" holds per match, but the camp feels eye-heavy (NAGI P-01).
- Convenient setups: the cart wheel that lets Nagi overhear, a spectator re-explaining the feint, Nagi reading Kageyama's mind (SS-014, SS-032, SS-008).
- Thin beats: Yachi's side of the villager talk, "too much" to Kageyama left there, the corridor line, "heavier than your arms", tiredness that changes no choice at the end (SS-067 / CAN-12, SS-064, SS-059, SS-058, U-50).
- Match feel: Fukurodani's block looks donated, "threw" reads as a throw, Hinata's ch 50 bad ball, Yamaguchi's ten-toss ask, Yaku's lesson ignores Noya's (SS-057, MAT3-16, NAGI P-04, P-05, SS-069).
- Canon taste: Akaashi is the one who knows Bokuto's weak points; the camp Shinzen 23-25 is marked deliberate and needs a yes under the Dec 17 canon-results rule (CAN-11, CAN-13).
- Cast: Daichi has few choices of his own in Arcs 2 and 3; Shimada and Takinoue vanish after ch 31; Date Tech stay nameless; Noya is flat in Arc 3; Ikkei appears once (PEOPLE P-01 to P-05).
