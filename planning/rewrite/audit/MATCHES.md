# MATCHES audit (prompt 03, category 4)

Every match and set in ch 1 to 52 was rebuilt as a rotation.py log (all in `planning/rewrite/audit/logs/`) and every rally on the page was checked against `RULES_2012.md` and the impossible-plays table in `MATCH_MECHANICS.md`. Prefixes: MAT1 (Arc 1), MAT2A and MAT2B (Arc 2), MAT3 (Arc 3).

## Summary

- 52 findings: Confirmed hole 31, Unexplained 10, Already fixed 2 (B10 dig and set, B19 ch 4 score), Not a hole 12 (counted in the parts), Preference 1.
- Severity of the 41 open ones: Major 2 (MAT1-04, Suga holds the ball at the Neighborhood climax, same as SS-015; MAT2B-13, the ch 31 read said too late, same as SS-029), Minor 24, Cosmetic 15.
- Every Karasuno score path runs clean once its gaps are filled, except where a finding says otherwise. Every canon result and set score matches the wiki, or the book marks the change as its own, with two exceptions found in the canon pass (the trip 1 Shinzen game, CANON.md CAN-05; ch 25's Continuity calling canon's 25-22 invented, MAT2A-05).
- Top root causes:
  1. Opponent rotations were never tracked. The Continuity blocks track Karasuno only, so opponents block from the back row or serve out of turn (Kindaichi, Aone, Date's number 1, Kunimi twice, Kindaichi at 31-31, Hanamaki).
  2. "At X-Y" is used both for the score before a rally and the score it made, sometimes inside one set.
  3. Scores and counts said in passing ("ahead by three", "two rotations", "three in a row") were never run through the tool; some Continuity rotation notes were written to fit the prose without a run.
  4. Drama slows the ball: a setter holds it (a catch), or too many actions fit inside one moment of a rally.
  5. Rules or facts from memory: the libero overhead rule, Yaku serving, a canon result.

"Too little data" sets are listed in each part; they are gaps in what the page says, not findings.


## Arc 1 (ch 1 to 19)

### Summary

Matches checked: the 3 on 3 (ch 4 to 6, two sets), Seijoh practice match (ch 8 to 10, three sets), Neighborhood Association match (ch 14 to 15, two sets), Nekoma practice match (ch 17 to 19, two sets plus two rematch games). No drill game in ch 1 to 19 has a score (the drills in ch 3, 7, 11 and 16 count reps or balls only).

Every log runs clean through rotation.py. Every canon result and set score matches the wiki, or the book marks the change as its own (Seijoh set 1).

Counts by verdict (13 findings):

| Verdict | Major | Minor | Cosmetic | Total |
| --- | --- | --- | --- | --- |
| Confirmed hole | 1 | 3 | 1 | 5 |
| Unexplained | 0 | 1 | 3 | 4 |
| Already fixed | 0 | 2 | 0 | 2 |
| Not a hole | | | | 2 |
| Preference | | | | 0 |

Top root causes:

1. **Opponent rotation never tracked.** The book keeps Karasuno's rotation in each chapter's Continuity block, but never the opponent's. Two sets put an opponent in the front row twice where his rotation puts him in the back (MAT1-03 Kindaichi, MAT1-08 number 4).
2. **Held ball for drama.** Two key moments slow time by having a setter hold the ball, which is a catch (rule 9.2.2): Sugawara at the Neighborhood climax (MAT1-04) and Kenma against Nagi (MAT1-05).
3. **"At X-Y" read two ways.** In ch 4 "at 2-6" is the score before the rally. Twice later the same phrase only works as the score after it (MAT1-09, MAT1-10).

Tools: rotation.py `python3 -I planning/research/volleyball_2012/rotation.py LOG`. Logs in planning/rewrite/audit/logs/ (all named MAT1_*). The tool checks servers, scores, subs and libero changes. It does not check who is front row, so front/back checks below are done by hand from the rotations it prints.

Opponent lineups are never on the page in Arc 1. Where a log needs one, it uses a placeholder marked [unsure], chosen to fit every front/back fact the prose gives. A placeholder proves only that some order fits. A finding is only claimed where NO order fits.

---

### 1. The 3 on 3 (ch 4 to 6)

Canon: Hinata's side wins 25-23, 25-21 [wiki: A Coward's Anxiety (Episode)]. Book: arc1.md:2470 "23-25." and arc1.md:2625 "21-25." (Nagi's side score first). Matches.

#### Set 1 (ch 4 to 5), recheck on the current text

- Lineups: Nagi's side serves first, order Tsukishima, Yamaguchi, Nagi. Hinata's side order Kageyama, Hinata, Tanaka (Tanaka, Kageyama, Hinata in the log because the receiving side's first server stands at position 2).
- Log: planning/rewrite/audit/logs/MAT1_ch04_05_3on3_set1.log (a copy of planning/research/volleyball_2012/logs/ch04_05_3on3_set1.log, which already carries B19). Every score in it was checked against the current text of ch 4 and ch 5: arc1.md:1962 "At 7-7, while Yamaguchi chased a stray ball into the corner" and arc1.md:1980 "Tsukishima blocked Hinata a third time at 9-7" now read as B19 set them.
- Tool result: `1 order(s) of the unknown rallies fit every check.` No errors.
- Rallies: the dig-and-set is now split (arc1.md:1944 "where Tanaka dug it to the net. Kageyama set Hinata."). No other rally breaks a rule.

#### Set 2 (ch 6)

- Lineups: arc1.md:2561 "Set 2 began on Kageyama's serve", so Hinata's side serves first (Kageyama, Hinata, Tanaka). Nagi's side keeps the set 1 order [unsure]; the text never says who served first for them, so the log was run three ways.
- The full set was too long for one search (the tool gave up after 500,000 branches), so it is split at 12-15, where Nagi's side has just sided out after Tsukishima's serve at 11-13 (so Yamaguchi serves next).
- Logs and results:
  - planning/rewrite/audit/logs/MAT1_ch06_3on3_set2_part1_firstTsukishima.log: `3777 order(s) of the unknown rallies fit every check (counted up to 1000).`
  - planning/rewrite/audit/logs/MAT1_ch06_3on3_set2_part1_firstYamaguchi.log: `3962 order(s) of the unknown rallies fit every check (counted up to 1000).`
  - planning/rewrite/audit/logs/MAT1_ch06_3on3_set2_part1_firstNagi.log: `2845 order(s) of the unknown rallies fit every check (counted up to 1000).`
  - planning/rewrite/audit/logs/MAT1_ch06_3on3_set2_part2_BKageyama.log: `420 order(s) of the unknown rallies fit every check.`
  - planning/rewrite/audit/logs/MAT1_ch06_3on3_set2_part2_BHinata.log: `363 order(s) of the unknown rallies fit every check.`
  - planning/rewrite/audit/logs/MAT1_ch06_3on3_set2_part2_BTanaka.log: `477 order(s) of the unknown rallies fit every check.`
- Anchors used: 3-6, arc1.md:2567 "At 8-10 that was enough for two good points" (9-10, 10-10), arc1.md:2577 "Hinata's side took the next three. Then Tsukishima stuffed" (10-13, 11-13, Tsukishima serves, 11-14), 11-15, 12-15, the stuff at 14-17, the dig at 16-19, arc1.md:2611 "At 21-24, it was match point." (Tanaka serves, 21-25).
- Ch 6 counts after the set also check out: all five of Nagi's points off Yamaguchi's sets (set 1 at 12-11, 14-14, 23-20; set 2 at 9-10, 10-10).
- Too little data: 0-0 to 3-6 and 3-6 to 8-10 give no servers. That is not a finding.
- Findings: none in this set.

### 2. Seijoh practice match (ch 8 to 10)

Canon: Karasuno 13-25, 25-22, 25-23 [wiki: Karasuno vs. Aobajohsai (Practice Match)]. Book: arc1.md:3597 "10-25.", arc1.md:3958 "25-22.", arc1.md:4259 "25-23." Set 1 is changed on purpose: arc1.md:3667 "Set 1 score 10-25". Matches.

#### Set 1 (ch 8)

- Karasuno lineup (ch 8 Continuity, arc1.md 3674): Nagi P1, Hinata P2, Kageyama P3, Tanaka P4, Tsukishima P5, Daichi P6. Seijoh serves first. No Karasuno libero.
- Seijoh lineup: not on the page. Placeholder [unsure] Iwaizumi, Yahaba, Kindaichi, Kunimi, Hanamaki, Matsukawa (Kindaichi in the middle front at the start, as at 0-3). Watari (libero) left out, the text gives no swaps.
- Log: planning/rewrite/audit/logs/MAT1_ch08_seijoh_set1.log
- Tool result: `6 order(s) of the unknown rallies fit every check.` No errors.
- Karasuno checks pass: Hinata serves at 1-3 and 10-24 with Nagi in the middle back (arc1.md:3583 "Nagi was in the middle of the back row, the same place"); Nagi front left with Kageyama coming from the back row at 4-8; Daichi at P1 at 7-17.
- Front/back by hand: Kindaichi blocks or hits at 0-3, 1-3, 1-4 (Seijoh rotation 0) and blocks at 4-9 and 5-10 (Seijoh rotation 3). No order allows that: see MAT1-03. In the log the tool prints `B 1:Iwaizumi 2:Yahaba 3:Kindaichi ...` at 0-3 and `B 1:Kunimi 2:Hanamaki 3:Matsukawa 4:Iwaizumi 5:Yahaba 6:Kindaichi` at 4-9.
- Too little data: 1-4 to 4-8, 6-11 to 7-14 and 7-18 to 10-24 are bare in the prose (the Continuity notes fill some of them).

#### Set 2 (ch 9)

- Karasuno lineup (arc1.md 4083): Karasuno serves first, Tsukishima P1, Daichi P2, Nagi P3, Hinata P4, Kageyama P5, Tanaka P6.
- Seijoh lineup: not on the page. Placeholder [unsure] Yahaba, Iwaizumi, Kindaichi, Kunimi, Hanamaki, Matsukawa. This is the only kind of order that fits every prose fact: Kindaichi front at 8-7 and 10-9 and back at 12-12, Kunimi front at 8-7, 12-12 and 25-22, Iwaizumi front at 15-15 and at set point 24-19, the opposite in the back row at 8-7 and in front at 24-21.
- Log: planning/rewrite/audit/logs/MAT1_ch09_seijoh_set2.log (every rally from the Continuity flow, prose scores marked)
- Tool result: `No errors. Final score 25-22.`
- Rallies: the 8-7 read rally is legal (touch count, Daichi digs then hits later). One counting slip in that rally: MAT1-07.

#### Set 3 (ch 10)

- Karasuno lineup (arc1.md 4561): Seijoh serves first, Nagi P1, Hinata P2, Kageyama P3, Tanaka P4, Tsukishima P5, Daichi P6.
- Seijoh lineup: not on the page. With the set 2 order, only one of the six starting rotations puts Kunimi on serve at 24-21 (the log tried all six). Placeholder [unsure] Matsukawa, Yahaba, Iwaizumi, Kindaichi, Kunimi, Hanamaki. Oikawa comes on for Kunimi at 24-21 (sub 1).
- Log: planning/rewrite/audit/logs/MAT1_ch10_seijoh_set3.log
- Tool result: `588 order(s) of the unknown rallies fit every check.` No errors.
- Karasuno checks pass: Daichi at P1 with Nagi at the net at 14-13, Hinata at P1 at 16-all, Tsukishima P1 with Nagi middle front at 24-21, Daichi's slide at Oikawa's contact (legal).
- Front/back by hand: number 4 hits from the front left at 16-all and is in the back row two Seijoh rotations later at 23-20 and 24-20, whatever the order: MAT1-08.
- Too little data: 0-0 to 9-8 (only 3-4, 5-6, 8-7 named, no servers).

### 3. Neighborhood Association match (ch 14 to 15)

No wiki page for this match. Canon outline only (ch 14 Continuity notes). Book: Karasuno lose 19-25, 18-25 (arc1.md:6465 "19-25." and arc1.md:6583 "18-25."). Two sets fits canon's informal match [unsure].

#### Set 1

- Lineups (arc1.md 6341): Karasuno Tanaka P1, Tsukishima P2, Nagi P3, Daichi P4, Kageyama P5, Hinata P6, receiving first. Neighborhood: the fourth alumnus, Uchizawa, Sugawara, Takinoue, Shimada, Asahi, serving first. Nishinoya starts beside Asahi in the back row (arc1.md:6018 "Nishinoya had moved up beside him, low and ready."), so in for Shimada at P5.
- Libero: the text names no change. The log adds two [unsure] changes that put Nishinoya on court for every rally he plays in (in for the fourth alumnus after 1-3, in for Takinoue after 7-7). The tool accepts both, so a legal pattern exists.
- Log: planning/rewrite/audit/logs/MAT1_ch14_15_neighbourhood_set1.log (0-0 to 7-8)
- Tool result: `No errors. Final score 7-8.`
- Checks pass: Tsukishima, Uchizawa, Nagi, Sugawara, Daichi, Kageyama, Shimada and Hinata all serve when the text says; Shimada and Sugawara front to block Nagi at 2-4; Asahi front left from Sugawara's serve on; Nagi back left at 6-7; at 7-7 Tanaka, Tsukishima and Nagi front, Shimada and Sugawara back, Asahi front.
- Rallies: Nagi's run along the net to join the triple block (arc1.md:6310 "running along the net toward Tsukishima") is about one court width during a very high set; the text says he was a beat late. Fits. The held set before the 7-8 kill is MAT1-04.
- Too little data: 7-8 to 19-24 (arc1.md 6457 to 6459 give only 19-24). By hand, the last two rallies fit: Daichi and Takinoue front at 18-24, Hinata and Asahi front at 19-24, which works for Karasuno rotation 1 or 2 and Neighborhood rotation 2.

#### Set 2

- Lineups: not given for set 2. Placeholders [unsure]: Neighborhood keeps its order with Shimada at P1; Karasuno with Nagi, Hinata and Tanaka front (arc1.md:6563 "Nagi, in the front row, was watching Shimada" and arc1.md:6573 "The ball went to Kageyama, and Hinata ran in as a decoy").
- Log: planning/rewrite/audit/logs/MAT1_ch15_neighbourhood_set2.log (Shimada's five serves, 18-20 to 18-25)
- Tool result: `No errors. Final score 18-25.`
- arc1.md:6569 "Shimada served four in a row" counts the two named serves, so 18-24 and then the fifth at 18-25. Fits.
- With set 1's order, Nagi, Hinata and Tanaka can never all be front at once. The book gives no set 2 order and a team may change it between sets, so this is not a hole.
- Too little data: everything before 18-20 except 2-2 and 3-2 (MAT1-09).

### 4. Nekoma practice match (ch 17 to 19)

Canon [wiki: The Neko-Karasu Reunion (Episode)]: Kenma serves first, the quick makes it 1-0 Karasuno, Nekoma win set 1 25-22. [wiki: Rival (Episode)]: set 2 25-23 to Nekoma; "Karasuno plays several more matches, but lose every one of them." Book: arc1.md:7642 "22 to 25.", arc1.md:7869 "23 to 25.", two rematch games, arc1.md:7895 "They still took all six." Matches.

Karasuno lineup (arc1.md 7101): Daichi, Asahi, Tanaka, Tsukishima, Hinata, Kageyama, Nishinoya libero. The order on court is never given.

#### Set 1 (ch 18)

- Lineups: placeholders [unsure], chosen to fit every position the text gives from 13-11 on: Nagi in for Tanaka in the back row, Asahi front at 13-12, Nishinoya in for Tsukishima, Kuroo front at 13-12, Kenma front for his own dump at 14-13, Yamamoto back row at 14-15.
- Log: planning/rewrite/audit/logs/MAT1_ch18_nekoma_set1.log (starts at 13-11)
- Tool result: `3500 order(s) of the unknown rallies fit every check (counted up to 1000).` No errors.
- Checks pass: Yamamoto serves twice (13-12, 14-12); arc1.md:7508 "Karasuno rotated. Nagi slid to the back left" fits a side-out at 14-12 with Nagi at P6; Nagi's back-row hit at 14-12 was "a high ball behind the three-meter line" (legal); subs 2 of 6.
- Rallies: Kenma's held set is MAT1-05.
- Too little data: before 13-11 (only 1-0 and arc1.md:7432 "Karasuno went up 12 to 9"), and after 14-15 (only 18-18, arc1.md:7628 "Then 20 to 21. Then 22 to 24.").

#### Set 2 (ch 19)

- Lineups: placeholders [unsure], chosen to fit every position the text gives from 17-15 on: Hinata front at 18-16 and 20-21; Asahi's spot front left from 18-16 to 20-22; Kuroo to the front at 17-16 (arc1.md:7751 "Kuroo rotated to the front row"); Kenma serving at 19-20 (arc1.md:7823 "Kenma served. Nagi took Asahi's spot in the receive line."); Fukunaga back row and Yamamoto, Kuroo and Kai front at 19-18 to 19-20.
- Log: planning/rewrite/audit/logs/MAT1_ch19_nekoma_set2.log (starts at 17-15)
- Tool result: `10 order(s) of the unknown rallies fit every check.` No errors.
- Subs: Nagi for Asahi at 18-16, Asahi back at 20-22 to his own place (2 of 6). Legal.
- Rallies: Nagi's dig, Daichi's save and Hinata's kill at 20-21 are three touches by three players. Legal. One stray stage direction: MAT1-11.
- Too little data: before 17-15 (only arc1.md:7729 "Nekoma went up 10 to 5"), and after 20-22 (only 23-24). The two rematch games have no scores.

---

### Findings

| ID | Ch (WN) | Evidence | What breaks | Verdict | Root cause | Severity | Fix idea (touches) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MAT1-01 | 4 (009_The_nervous_set.md) | arc1.md:1944 "where Tanaka dug it to the net. Kageyama set Hinata." | The 2-6 rally had one player dig and then set the same ball (two touches in a row) | Already fixed (B10, commit 3c3231f) | Rally not walked touch by touch | Minor | None needed |
| MAT1-02 | 4 (009_The_nervous_set.md) | arc1.md:1962 "At 7-7, while Yamaguchi chased a stray ball into the corner"; arc1.md:1980 "Tsukishima blocked Hinata a third time at 9-7" | Set 1 scores 7-8 and 9-9 made the log impossible | Already fixed (B19, commit 3c3231f); log reruns clean on the current text | Score anchors not run through the tool | Minor | None needed |
| MAT1-03 | 8 (016_Three_seconds.md) | arc1.md:3469 "Kindaichi slid along the net from the middle with his arms already up"; arc1.md:3489 "hit it straight into Kindaichi's hands"; arc1.md:3533 "He hit it at Kindaichi's outside hand on purpose" | Kindaichi blocks at Seijoh rotation 0 and again at rotation 3; no player is front row at both (Details 1) | Confirmed hole | Opponent rotation never tracked | Minor | Make the 4-9 and 5-10 blocker Seijoh's other middle (or the end blocker) and keep Kindaichi's stare; touches ch 8 prose and Continuity (arc1.md 3674), WN 016 |
| MAT1-04 | 14 to 15 (028_You_called_it.md, 029_Call_for_the_ball.md) | arc1.md:6332 "Nagi saw them stop at the top and hold on to the ball, the way they had on Wednesday."; arc1.md:6373 "Sugawara's hands were still up."; arc1.md:6381 "Asahi was already backing up for his approach." | Sugawara holds the ball through four shouted lines and Asahi's backing up and approach: a catch (9.2.2) and far more talk than the ball's flight allows (Details 2) (overlaps SS-015) | Confirmed hole | Held ball used to slow time | Major | Put the shouts in the flight of Nishinoya's high save, with Sugawara's feet and shoulders turning toward Shimada under the falling ball, then the set with no pause; touches ch 14 end and ch 15 opening, ch 14 and ch 15 Continuity, WN 028 and 029 |
| MAT1-05 | 18 (033_Garbage_Dump.md); notebook again in ch 36 (065_Dad_on_the_step.md) | arc1.md:7518 "He'd catch the ball in his hands and hold it just a little longer than he needed to"; arc1.md:7592 "He holds the ball for 1 beat to make me look."; arc2.md:6686 "He holds the ball for 1 beat to make me look." | A setter who catches and holds the ball, over and over, is a catch fault every time (overlaps SS-015) | Confirmed hole | Held ball used to slow time | Minor | Kenma gets under the ball late and keeps his hands up an extra beat before it arrives, so the delay is before contact; notebook line to "He waits 1 beat to make me look."; touches ch 18 prose, notebook and Continuity (arc1.md 7692), ch 36 notebook copy; WN 033, 065 |
| MAT1-06 | 15 (029_Call_for_the_ball.md) | arc1.md:6511 "Not once. Not on my sets."; arc1.md:1942 "Tsukishima's first block on Hinata came at 2-6."; arc1.md:1960 "He did it again at 6-7" | Tsukishima blocked Hinata three times on Kageyama's sets in the 3 on 3 (overlaps SS-016) | Confirmed hole | Earlier match record not checked | Minor | Narrow it to the eyes-shut quick ("Not since the quick."); touches ch 15 and its Continuity, WN 029 |
| MAT1-07 | 9 (017_Bottle_cap.md) | arc1.md:3800 "He'd gone up three times in that rally, and the boy hadn't gone up once"; arc1.md:3788 "The pale boy went up late" | The rally shows two Nagi jumps, and Kunimi does jump on the last ball (overlaps SS-010) | Confirmed hole | Rally recap not counted against the rally | Cosmetic | "twice" and "the boy had barely left the floor"; touches ch 9 and Continuity (arc1.md 4083), WN 017 |
| MAT1-08 | 10 (019_Grand_King.md) | arc1.md:4151 "Their setter put the ball up for number 4 on their left, high and outside"; arc1.md:4165 "their setter had to bump a high ball out to number 4, and Nagi and Daichi jumped with him"; arc1.md:4171 "Seijoh's rotation came around, and the pale boy walked to the end line to serve." | With Kunimi serving at 24-21, number 4 front at 16-all must be back row at 23-20 and 24-20, yet he reads as hitting from the net (Details 3) | Unexplained | Opponent rotation never tracked | Minor | Say number 4 came "from behind the line" at 23-20 and 24-20 (legal back-row attack), or give one of the two balls to Seijoh's other outside hitter; touches ch 10 and Continuity (arc1.md 4561), WN 019 |
| MAT1-09 | 15 (029_Call_for_the_ball.md) | arc1.md:6485 "In set 2, at 2-2, Hinata got hit in the face."; arc1.md:6523 "3-2." | In ch 4 "at X" is the score before the rally; read that way the face ball makes 2-3 and the next point 3-3 (overlaps SS-018) | Unexplained | "At X-Y" used two ways | Cosmetic | "at 2-1" (the face ball makes 2-2), or say the rally was replayed; touches ch 15, WN 029 |
| MAT1-10 | 8 (016_Three_seconds.md) | arc1.md:3581 "At 10-24, Karasuno got the serve back on a Tanaka spike off the block"; arc1.md:3597 "10-25." | Same reading: a Karasuno win from 10-24 makes 11-24, so Hinata's error would give 11-25 (overlaps SS-011) | Unexplained | "At X-Y" used two ways | Cosmetic | "At 9-24" or "A Tanaka spike off the block made it 10-24"; touches ch 8, WN 016 |
| MAT1-11 | 19 (034_Not_a_team_yet.md) | arc1.md:7787 "18 to 17."; arc1.md:7791 "Nagi went back to the end line." | Nekoma won the rally, so Nekoma serves next and Nagi is still front row in Asahi's spot; "the end line" reads as if he is serving | Unexplained | Stage direction not checked against the rotation | Cosmetic | "Nagi went back to his spot on the left"; touches ch 19, WN 034 |
| MAT1-12 | 9 (017_Bottle_cap.md) | arc1.md:3828 "Since about 7-all." | The Continuity flow (8-6, 8-7) has no 7-7, but the prose never names a score between 5-5 and 8-7, and "about" hedges it | Not a hole | | | |
| MAT1-13 | 15 (030_Shimada_Mart.md) | arc1.md:6563 "Nagi, in the front row, was watching Shimada"; arc1.md:6573 "The ball went to Kageyama, and Hinata ran in as a decoy" | Nagi, Hinata and Tanaka all front is impossible with set 1's order, but set 2's order is never given and may change between sets | Not a hole | | | |


#### Details

1. **MAT1-03, Kindaichi in two rotations.** Seijoh serves 0-1, 0-2, 0-3 and 1-3 from its starting rotation, and receives Hinata's serve at 1-4 still in it (it rotates only when it wins the serve back). So Kindaichi is front row at Seijoh rotation 0 (block at 0-3, block at 1-3, quick at arc1.md:3477 "Kindaichi put a quick into the floor in front of Tsukishima"). At 4-8 the book's own bookkeeping has Karasuno at rotation 3: arc1.md:3485 "He'd moved around to the front row on the left. The serve came to Daichi", and the Continuity line arc1.md:3674 "Tanaka serves, 4-8; Nagi's 1st set (front left, Tanaka at P1)". Seijoh serves 4-9 and 5-10, so Seijoh has sided out once after each Karasuno side-out: Seijoh rotation 3. A player in positions 2, 3 or 4 at rotation 0 is in 5, 6 or 1 at rotation 3. The log shows it with the placeholder: Kindaichi P3 at 0-3, P6 at 4-9. Both 4-9 and 5-10 have him blocking, and a back-row player may not block (14.6). The only escape is reading Karasuno at rotation 4 at 4-8 against the Continuity line, with two front-row switches; that is not what the book says. The 7-17 rally (Seijoh rotation 5) with Kindaichi's quick fits rotation 0, so the fix only has to move the 4-9 and 5-10 blocker.
2. **MAT1-04, Sugawara's held set.** After Nishinoya's save, arc1.md:6332 has the hands "stop at the top and hold on to the ball". Ch 15 then fits in Kageyama's two shouted lines (arc1.md:6371 "KEEP SETTING HIM! UNTIL IT GOES THROUGH!"), Asahi's "SUGA!" and arc1.md:6383 "ONE MORE!", Asahi backing up for his approach, and Sugawara's shoulders turning back, all with arc1.md:6373 "Sugawara's hands were still up." Only then arc1.md:6387 "it left his fingers without any pause at all". A ball that comes to rest in the hands is a catch (9.2.2), and the talk is several seconds. Canon has the same beat as a hesitation in the ball's flight, which works. It is the arc's emotional climax, and the one place a volleyball reader is watching closest, so Major. The ch 11 drill (arc1.md:4933 "On the third one, Sugawara's hands held the ball.") and the ch 13 callback (arc1.md:5854 "My hands held on to it.") are practice, where nobody calls a catch, and can keep their wording if the ch 14 line changes to a pause in the hands before the ball arrives; arc1.md:6353 (ch 14 Continuity) quotes the old wording and should follow.
3. **MAT1-08, number 4 in set 3.** From 16-all every point is accounted for: 17-16 Karasuno side-out (the stuff), Kageyama serves 18-16 and 19-16 (arc1.md:4163 "Kageyama served two points"), Seijoh side-out 19-17, Tanaka's cross 20-17, Tanaka's point 21-17, Seijoh side-out 21-18 and two more, Daichi 22-20, Tsukishima 23-20 and 24-20, Seijoh side-out 24-21. So Seijoh rotates exactly twice between the 16-all rally and 23-20, and three times by 24-21. Kunimi serves at 24-21, so at 16-all he was in position 4; number 4, front at 16-all (arc1.md:4157 "Number 4 hit it straight into them."), was in 2 or 3, and two rotations later is in 6 or 1. At 23-20 and 24-20 he hits into Daichi's and Nagi's block. A back-row attack from behind the 3 m line is legal, so this is only Unexplained: the book marks every other back-row attack ("from behind the three-meter line", "from behind the line") and does not here. The tool confirms only one Seijoh starting rotation (of the six tried with the set 2 order) puts Kunimi on serve at 24-21, and with it Iwaizumi is P6 at 23-20.

#### Preference items

None.

#### Outside this category (noted in passing, not counted)

- Ch 10 Continuity (arc1.md 4568) quotes Iwaizumi's line in a different wording from the prose at arc1.md 4379 [unsure which wording is current intent].


## Arc 2, part A: Tokonami and Date Tech (ch 23 to 25)

### Summary

Matches checked: Karasuno vs Tokonami (ch 23, two sets) and Karasuno vs Date Tech (ch 24 to 25, two sets). All four Karasuno logs run clean through rotation.py, and all four set scores match the wiki. The problems are on the opponent's side of the net, which no Continuity block tracks.

Counts by verdict (10 items):

| Verdict | Major | Minor | Cosmetic | Total |
| --- | --- | --- | --- | --- |
| Confirmed hole | 0 | 2 | 3 | 5 |
| Unexplained | 0 | 0 | 0 | 0 |
| Already fixed | 0 | 0 | 0 | 0 |
| Not a hole | | | | 5 |
| Preference | | | | 0 |

Top root causes:

1. **Opponent rotation never tracked** (same cause as Arc 1). Aone blocks in Date Tech's first three rotations of set 1 and is still blocking after Date Tech has rotated three to five more times (MAT2A-01). In set 2 Date Tech's number 1 blocks in a rotation where he has to be in the back row (MAT2A-02). Both Continuity blocks call their score paths legal, but they only checked Karasuno (MAT2A-03).
2. **A word that reads as a rule break.** "Tokonami's setter caught it" (MAT2A-04).

Tools: `python3 -I planning/research/volleyball_2012/rotation.py LOG`. rotation.py does not check who is front row, so I wrote `planning/rewrite/audit/tools/mat2a_frontcheck.py`. It reads the tool's timeline and tries all six starting slots for one opponent player at once. It reports the rallies where he would be in the back row, using the rotation in force DURING each rally. (The tool prints each rotation AFTER the rally, so the script shifts by one.) Opponent lineups are never on the page, so canon names are placeholders. The script makes that harmless, because it tries every slot.

### Canon results

- Tokonami: Karasuno 2-0, 25-12, 25-14 [wiki: Karasuno High], [wiki: Tokonami High]. Book: arc2.md:1235 "25-12." and arc2.md:1363 "25-14." Match.
- Date Tech: Karasuno 2-0, 25-19, 25-22 [wiki: Karasuno High], [wiki: Date Tech High]. Book: arc2.md:1972 "25-19." and arc2.md:2254 "25-22." Match.
- Canon players used as placeholders. Tokonami: Komaki #1 (captain), Ikejiri #4, Haga #9 (setter) and others [wiki: Tokonami High]. Date Tech: Kamasaki #1 (middle blocker), Moniwa #2 (captain, setter), Sasaya #3, Futakuchi #6, Aone #7 (middle blocker), Obara #12 [wiki: Date Tech High]. The book names only Aone (arc2.md:1697) and calls the others "the number 6", "the number 1" and "the captain with the band". That fits these jerseys.

### 1. Tokonami (ch 23)

#### Set 1 (arc2.md:1137 to 1235)

- Lineup: Karasuno serving order Tanaka, Hinata, Daichi, Asahi, Tsukishima, Kageyama (bookkeeping, arc2.md:1503). Tokonami serves first, so Karasuno starts with Kageyama at 1 and Tanaka at 2. The prose fits: arc2.md:1139 "The Tokonami captain served and Asahi passed it." (Asahi is back row at 5.)
- Log: planning/rewrite/audit/logs/arc2_ch23_tokonami_set1.log (from the earlier run; I checked every `expect` and `server` line against the text). Anchors: 1-0, 2-0, 3-0 (arc2.md:1149 "Two points"), 15-10 (arc2.md:1163 "By 15-10"), 16-10 (arc2.md:1175), 23-12 (arc2.md:1231), Hinata serving 24-12 and 25-12 (arc2.md:1233 "Hinata served, a plain, careful serve").
- Tool result: `1 order(s) of the unknown rallies fit every check.` No error lines.
- Rally checks: Tanaka "on the left" at 1-0 starts at right front, which is legal because players may switch after the serve. Asahi's kill at 2-0 is from the front row (4). Noya is in for Tsukishima. At 24-12 and 25-12 Daichi, Asahi and Tsukishima are front, so the Daichi and Tsukishima block fits. The Tokonami captain who serves first is not the #4 who attacks at 2-0: canon's captain is Komaki #1 (MAT2A-10). One time-out (arc2.md:1221). No technical time-outs, which MATCH_MECHANICS.md allows only in the Miyagi final.
- Too little data (not a finding): 3-0 to 15-10 and 16-10 to 23-12 give no servers. The log fills them with marked WITNESS lines.

#### Set 2 (arc2.md:1241 to 1363)

- Lineup: Karasuno serves first (rule 12.2.1 in RULES_2012.md: the team that received first in set 1 serves first in set 2). Serving order Tanaka, Daichi, Tsukishima, Hinata, Kageyama, Asahi (arc2.md:1503 "Set 2 serving order (new line-up sheet): Tanaka, Daichi, Tsukishima, Hinata, Kageyama, Asahi.").
- Log: planning/rewrite/audit/logs/arc2_ch23_tokonami_set2.log. Anchors: 17-8, Kageyama's five aces (arc2.md:1245), 21-12 (Tokonami's second time-out, arc2.md:1247), 21-13 and 22-13 (arc2.md:1251, 1253), Nagi in for Tanaka and serving 23-13, 24-13, 24-14 (arc2.md:1333, 1341, 1347), Tanaka back (arc2.md:1355), 25-14 (arc2.md:1363).
- Tool result: `1 order(s) of the unknown rallies fit every check.` No error lines.
- Rally checks: Nagi serves from position 1, with Daichi, Tsukishima and Hinata in front. Hinata's overpass kill is at the net, Asahi's 24-13 kill is a back-row attack (arc2.md:1339 "Kageyama set Asahi, coming from the back row."), and the quick at 24-14 goes off Tsukishima. Tanaka comes back for Nagi at a dead ball into Nagi's place. That is legal re-entry and Karasuno's second substitution of the set. At 25-14 Daichi at right front hits down the line. Two Tokonami time-outs in set 2, the legal maximum. Wording problem: arc2.md:1345 "caught it" (MAT2A-04).
- **SS-022 (ChatGPT): I agree with "Not a hole."** I re-ran planning/rewrite/audit/logs/ss022_ch23_set2.log and the full set log. Both say `No errors. Final score 25-14.` ChatGPT's point was that two "conventional opposite middles" can't both be front row. Hinata (arc2.md:1331) and Tsukishima (arc2.md:1345) are both front, but the book's set 2 order puts them side by side. Nothing in the rules makes middles stand opposite each other, so the order is unusual but legal. The prose never gives the order, so no reader can prove it wrong.
- Too little data: 0-0 to 17-8 and 17-8 to 21-12 (no servers except "Kageyama's aces").

### 2. Date Tech (ch 24 to 25)

#### Set 1 (arc2.md:1659 to 1972)

- Lineup: Karasuno order Kageyama, Tanaka, Hinata, Daichi, Tsukishima, Asahi (bookkeeping, arc2.md:1928). Date Tech serves first (arc2.md:1661 "Daichi passed the first serve."), so Karasuno starts with Asahi at 1 and Kageyama, Tanaka and Hinata in front. The prose agrees: arc2.md:1659 "Karasuno started with Hinata, Tanaka and Kageyama at the net."
- Log: planning/rewrite/audit/logs/arc2_ch24-25_datetech_set1.log, checked line by line against ch 24 and ch 25. Anchors: 3-1, 3-2 (arc2.md:1673, 1675), 10-5 time-out, 11-5, 11-6, 12-6, 12-8, 12-9, 13-9, 25-19.
- Tool result: `1 order(s) of the unknown rallies fit every check.` No error lines. Output saved in planning/rewrite/audit/logs/arc2_ch24-25_datetech_set1.out.
- Front-row check for Aone (`mat2a_frontcheck.py ... Aone 1,3,5,6,16,17,18,21,22`): `NO STARTING SLOT FITS`. See MAT2A-01.
- Other rally checks: Aone's net touch is a fault in 2012 (arc2.md:1669 "the big one's arm brushed the tape at the top of the net"; the top band was always a fault, MATCH_MECHANICS.md table). Asahi's back-row attacks at 1-1 and 3-1 are named as back-row in the prose. The pipe at 13-9 is from back middle and from behind the line (arc2.md:1946). Libero changes are all legal, and Tsukishima is off court at 12-8 as the prose says (arc2.md:1877). One Date Tech time-out. No dig-and-set by one player and no held ball.
- Too little data: 13-9 to 24-19 (arc2.md:1966 to 1970 give no scores). The log uses a marked witness.

#### Set 2 (arc2.md:2094 to 2254)

- Lineup: Karasuno serves first. "Same guys, new order" (arc2.md:1990). Bookkeeping order Kageyama, Hinata, Daichi, Tsukishima, Tanaka, Asahi (arc2.md:2366). At 13-13 Nagi goes in for Tanaka at left front, with Tsukishima in the middle and Noya in for Hinata.
- Log: planning/rewrite/audit/logs/arc2_ch25_datetech_set2.log. Anchors: 13-13, Nagi in (arc2.md:2100), 13-14, 13-15, 14-15, 15-15, 15-16, Tanaka back (arc2.md:2164), 23-21, Hinata's serve lost 23-22, 24-22, 25-22.
- Tool result: `No errors. Final score 25-22.` Output in planning/rewrite/audit/logs/arc2_ch25_datetech_set2.out.
- Second path: planning/rewrite/audit/logs/arc2_ch25_datetech_set2_MAT2A_alt.log is the same up to 16-16. After that it puts the stuff on Asahi at 22-21, the only place Aone can be front for it. Result: `No errors. Final score 25-22.`
- Front-row checks:
  - Number 1 on the original path: `NO STARTING SLOT FITS`. On the alternative path, also `NO STARTING SLOT FITS`. See MAT2A-02.
  - Aone on the alternative path: `SOME START FITS`. Aone is only a problem on the original path's placement of the stuff, so set 2 gives no Aone finding.
- Other rally checks: Nagi in and Tanaka back is two substitutions, and Tanaka re-enters into his own place. Noya's foot save is legal (any body part). The block touch doesn't count, so Noya, Kageyama and Asahi make three touches. Daichi serves and then digs on the last rally, which is legal. Mid-rally calls are one to three words (MAT2A-08).
- Too little data: 0-0 to 13-13 (arc2.md:2098 "Neither side got more than two ahead.") and 16-16 to 23-21 (arc2.md:2202 to 2212 give rally order, no scores).

### Findings

| ID | Ch (WN) | Evidence | What breaks | Verdict | Root cause | Severity | Fix idea (touches) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MAT2A-01 | 24 (WN 041, 042) | arc2.md:1669 "the big one's arm brushed the tape"; arc2.md:1691 "The ball clipped his fingertips"; arc2.md:1769 "Date Tech called a timeout at 10-5."; arc2.md:1843 "the big one followed the cut and blocked the quick." | Aone blocks in Date Tech's rotations 0, 1 and 2, so he is back row in 3, 4 and 5. At 11-6 Date Tech has rotated 3 to 5 times, yet he blocks there and again at 12-9 (Details 1) | Confirmed hole | Opponent rotation never tracked | Minor | Give the big one his three back-row rotations on the page (Hinata's quicks land against the other middle while he's out), and move the 10-5 time-out to a score where Date Tech has sided out six times (e.g. 10-6). Touches ch 24 scores 10-5 to 12-6 and the 5-4 block, ch 24 Continuity (arc2.md 1912, 1922, 1928), ch 25 Continuity (2366), WN 041, 042 |
| MAT2A-02 | 25 (WN 044) | arc2.md:2208 "The number 1 answered with a quick of his own on the next rally."; arc2.md:2210 "on the next ball he and the big one went up together on Asahi and stuffed it."; arc2.md:2222 "the big one and the number 1 went up together and blocked it." | The number 1 is front row at his quick and at the last rally, four Date Tech rotations apart. That makes him back row for the three rotations in between, which is where the stuff on Asahi falls. A back-row block is a fault (rule 14.6). This holds for any lineup (Details 2) | Confirmed hole | Opponent rotation never tracked | Minor | Make the stuff "the captain with the band and the big one" (the number 6 needles the captain), or have the number 1's answering quick come after the stuff. Touches ch 25 (arc2.md 2208 to 2210), ch 25 Continuity (2352, 2366), WN 044 |
| MAT2A-03 | 24, 25 (WN 041, 042, 044) | arc2.md:2366 "Every rally is legal."; arc2.md:1912 "made legal then" | The score-path notes were checked for Karasuno only. Date Tech's rotation breaks in both sets (MAT2A-01, 02) | Confirmed hole | Opponent rotation never tracked | Cosmetic | When the notes are redone, add a Date Tech rotation line per set (front-row stints for the big one and the number 1). Touches ch 24 and ch 25 Continuity only |
| MAT2A-04 | 23 (WN 040) | arc2.md:1345 "Tokonami's setter caught it at the top of his reach and pushed it fast into the middle" | Read literally, a setter who catches and pushes the ball commits a held ball (rule 9.2.2). The rally goes on with no whistle | Confirmed hole | A word that reads as a rule break | Cosmetic | "took it at the top of his reach" or "met it". Touches ch 23 prose, WN 040 |
| MAT2A-05 | 25 (WN 044) | arc2.md:2353 "the final 25-22 (only 24-22 is on the wiki)" | The wiki gives 25-22 [wiki: Karasuno High], so 25-22 is canon, not invented | Confirmed hole | A note not rechecked | Cosmetic | Move 25-22 to "Canon covered" in the ch 25 Continuity block. Touches arc2.md 2352 to 2353 only |
| MAT2A-06 | 23 (WN 040) | arc2.md:1331 "he slapped the overpass down"; arc2.md:1345 "hammered it off Tsukishima's left hand" | (overlaps SS-022) Both middles front row at 23-13 to 24-14 | Not a hole | | | Set 2 order puts them side by side; legal; tool clean (section 1) |
| MAT2A-07 | 24, 25 (WN 042, 044) | arc2.md:1761 "Kageyama set Daichi."; arc2.md:1861 "Kageyama turned and put the ball high to the left" | With the bookkeeping orders, Daichi (9-5) and Asahi (12-6, and 21-19 as the server) attack from the back row with no cue in the prose | Not a hole | | | Legal from behind the line, and the order is not on the page, so no reader can prove it wrong. Optional cue: "from behind the line" |
| MAT2A-08 | 25 (WN 044) | arc2.md:2242 "a slow, tall ball out toward the left antenna, hanging there."; arc2.md:2244 "Why so high?" | Bench talk while the set is in the air | Not a hole | | | A canon beat (ch 25 Continuity). The players' calls are one to three words each. The two bench lines fit the hang time of a very high set |
| MAT2A-09 | 24 (WN 042) | arc2.md:1771 "his voice reached the Karasuno bench in pieces." | Hearing the far bench (MATCH_MECHANICS.md table) | Not a hole | | | A coach talking at a time-out, not a whisper. The prose gives only fragments |
| MAT2A-10 | 23 (WN 039) | arc2.md:1139 "The Tokonami captain served"; arc2.md:1149 "The Tokonami #4 hit through Daichi and Hinata" | Might the #4 be back row at 2-0 (served first, no Tokonami rotation)? | Not a hole | | | Canon's captain is Komaki #1, a different player from Ikejiri #4 [wiki: Tokonami High] |

### Details

#### 1. MAT2A-01, Aone in set 1

Every fact below is in the prose. None comes from the log's witness lines.

- Rotation 0 (Date Tech serves first): arc2.md:1661 "The big one went with him and got there late". Aone is front.
- Karasuno serves at 1-0 (arc2.md:1665 "Kageyama served.") and loses the rally, so Date Tech sides out and moves to rotation 1.
- Rotation 1, Date Tech serving: arc2.md:1669 "the big one's arm brushed the tape at the top of the net" (2-1). Then Karasuno serves at 3-1, and arc2.md:1675 "The big one got there in time. Hinata's quick hit his hands" (3-2). Aone is front. Date Tech wins on Karasuno's serve and moves to rotation 2.
- Rotation 2, Date Tech serving: arc2.md:1689 "Daichi passed the serve." and arc2.md:1691 "The ball clipped his fingertips and went out past the end line." (4-2). Aone is front.
- So Aone is front in rotations 0, 1 and 2, and back row in 3, 4 and 5.
- At 4-2 Karasuno serves (arc2.md:1715 "Karasuno served."). Date Tech wins that rally (arc2.md:1721 "The ball came down beside Daichi's shoe."), so Date Tech has now rotated at least three times. Date Tech has only 5 points at arc2.md:1769 "Date Tech called a timeout at 10-5." Every side-out is a point, so Date Tech has rotated at most five times.
- At 11-6 Date Tech is therefore in rotation 3, 4 or 5, and Aone is back row. Yet arc2.md:1843 "the big one followed the cut and blocked the quick." The same holds at arc2.md:1841, where the big one goes "up early" at 11-5.
- The script on the earlier run's path, rallies 1, 3, 5, 6, 16, 17, 18, 21, 22: `NO STARTING SLOT FITS` (shift 0: back at 3, 5, 6, 21, 22; shift 1: 6; shift 2: 16, 17; shift 3: 1, 16, 17, 18; shift 4: most; shift 5: most).
- The 5-4 block breaks too: arc2.md:1727 "the big one came across a beat late and still got a hand on top". If the eye rally is the first rally after 4-2, "Two rallies later" falls in rotation 3 (script with rallies 1, 3, 5, 6, 7, 9: `NO STARTING SLOT FITS`). If more rallies were played during the bench talk, the eye rally itself is past rotation 2.

#### 2. MAT2A-02, the number 1 in set 2

This proof uses only clockwise rotation and the prose. It does not need the bookkeeping order.

- arc2.md:2208 "Hinata rotated up to the front row after that". Hinata has just moved from position 5 to position 4. He serves at 23-21 (arc2.md:2216 "Hinata served the next ball"), so Karasuno sides out exactly three times between the two moments (4 to 3 to 2 to 1).
- Serves alternate, so Date Tech sides out between Karasuno's side-outs. Count Date Tech's side-outs from the number 1's quick (which Date Tech wins while Karasuno serves) up to 23-22 (arc2.md:2216 "Date Tech won the rally"), both included: four. So the last rally (arc2.md:2222 "Karasuno served.") is four Date Tech rotations after the quick.
- A player is front row for three rotations in a row. Front at rotation a (the quick) and at a+4 (the final block) means front at a+4, a+5 and a, and back at a+1, a+2 and a+3.
- The stuff on Asahi (arc2.md:2210) comes after the quick and before Hinata's 23-21 quick (arc2.md:2212). That puts it in rotation a+1, a+2 or a+3, where the number 1 is back row.
- Script, earlier path (rallies 37, 40, 47) and alternative path (36, 43, 47): `NO STARTING SLOT FITS` both times.
- Canon makes Kamasaki (#1) a middle blocker like Aone [wiki: Date Tech High]. Two middles front together is unusual but legal. The break is the rotation count above.

### Preference

None.


## Arc 2, part B: Seijoh, Inter-High (ch 26 to 31)

### Summary

Match checked: Karasuno vs Seijoh, Inter-High prelims round 3, day 2. Set 1 ch 26 to 27, set 2 ch 28 to 29 (Mio retells it in ch 30), set 3 ch 30 to 31. The ch 33 dinner callback to the last ball is checked with SS-029.

Result and scores: canon Seijoh 2-1, 15-25, 25-23, 31-33 [wiki: Conductors (Episode); SPINE_2012.md row "June, day 2"]. Book: arc2.md:3172 "25-15.", arc2.md:3813 "25-23.", arc2.md:4828 "31-33." Set 1 and set 3 match canon. Set 2 has canon's score and the fic's own rallies (ch 29 Continuity, arc2.md:3891). Canon has Kageyama's dump "cutting Aobajohsai's lead to 2-1" [wiki: Conductors (Episode)], which matches arc2.md:2737 "Seijoh was two ahead" followed by the dump.

Counts by verdict (13 findings):

| Verdict | Major | Minor | Cosmetic | Total |
| --- | --- | --- | --- | --- |
| Confirmed hole | 1 | 6 | 5 | 12 |
| Unexplained | 0 | 1 | 0 | 1 |
| Already fixed | 0 | 0 | 0 | 0 |

Not a hole items are listed after the table (not counted above). No Preference items.

Top root causes:

1. **Opponent rotation never tracked.** Seijoh's order was written into the notes after the prose, and three rallies put a Seijoh player in the wrong row: Kunimi tips from the back row twice (MAT2B-04 in set 2, MAT2B-11 in set 3), Kindaichi blocks from the back row at 31-31 (MAT2B-12). Hanamaki serves out of turn (MAT2B-03).
2. **A score or count said in passing was never run through the tool.** "ahead by three" (MAT2B-01), "a few rallies after that" (MAT2B-02), "two rotations" (MAT2B-06), "three in a row" (MAT2B-07). The ch 27 notes' timeout score 3-3 is one of these too.
3. **Notes and page disagree on who served first** in set 2 (MAT2B-05).
4. **The bench read comes before the serve, the words come after the pass** (MAT2B-13, SS-029).

Prompt 02's B16 and B17 changed no score or server here; every set was rerun anyway (results below).

Tools: `python3 -I planning/research/volleyball_2012/rotation.py LOG`. All logs are in planning/rewrite/audit/logs/ with the prefix MAT2B_. The earlier run's logs (arc2_ch26-27_*, arc2_ch28-29_*, arc2_ch30-31_*) were checked line by line against the current text before reuse; their line numbers still match the book. The tool doesn't check front and back row, so those checks are by hand from the rotations it prints.

---

### Set 1 (ch 26 to 27): Seijoh 25-15

**Lineups.** The page never gives a starting rotation. Its serving and front/back facts fit only one shape of Karasuno order: Tsukishima, Kageyama, X, Hinata, Y, Z. Kageyama is two places before Hinata (arc2.md:2896 "Kageyama was in the back row." while Hinata's serve is on, then arc2.md:2912 "Kageyama was in the front row now, and Hinata had rotated into the back row"), and Suga serves right after Tsukishima (arc2.md:3134 "Tsukishima went back to serve.", arc2.md:3160 "Suga went back to serve."). The log uses X = Tanaka. Seijoh: Oikawa, Iwaizumi, Kindaichi, Kunimi, Hanamaki, Matsukawa (Kindaichi two after Oikawa is forced, see MAT2B-02).

**Who served first** is not on the page. Both openings run clean (MAT2B_set1_fix_ahead4.log with Karasuno first, MAT2B_set1_fix_seijohfirst.log with Seijoh first: `3 order(s) of the unknown rallies fit every check.` each). This matters for set 2 (MAT2B-05).

**Logs and results.**

- MAT2B_set1_page.log, as written (timeout at a tie so that 2908 reads "ahead by three"; 4-4 is the lowest tie the page allows):
  `No order of the unknown rallies fits every check in the log.` and `line 41 (at 11-19): the log says Karasuno serves next, but Seijoh has the serve`
- MAT2B_set1_bookkeeping_3-3.log, the ch 27 notes' timeout score (arc2.md:3234):
  `line 24 (at 3-3): the log says Hinata serves next, the rotation gives Tanaka`
- MAT2B_set1_fix_ahead4.log, timeout at 3-4 and "ahead by four": `3 order(s) of the unknown rallies fit every check.`

**Rallies.** Front/back by hand on the passing log: Oikawa's dump (front), Kageyama's dump (front, position 2), Hinata's quicks past Kindaichi (both front), Asahi's kill at Oikawa in the back row (Oikawa at 6, as the page says), the other tall middle's block on Kageyama's dump at 4-8 (Matsukawa front), the joust at 11-20 (Oikawa at 4), Suga front row at 20-11, Kindaichi's last hit at 15-24 (front). Kageyama's two serves, Hinata's serve after the timeout and the Oikawa serves at Tanaka all fall in turn. Timeouts: Seijoh 1, Karasuno 2. Subs: 1 (Suga for Kageyama at 20-11). No dig-and-set by one player, no catch.

**Too little data (not a finding):** the opening to 2-3 gives no first server; 3-4 to 11-19 has only five named rallies; the tool fills the rest (3 orders).

### Set 2 (ch 28 to 29, retold in ch 30): Karasuno 25-23

**Lineups.** Karasuno serves first with Tsukishima (arc2.md:3380 "Karasuno served first. Tsukishima put it in"). Karasuno's order from the page: Tsukishima, Kageyama, Hinata, Tanaka, Asahi, Daichi; the rotation at 17-20 is on the page (Asahi back left at arc2.md:3476, Tanaka front left, Hinata in the middle and Kageyama right front at arc2.md:3555). Seijoh's order from the page's late rallies: Oikawa, Iwaizumi, then Kindaichi and Kunimi, then Hanamaki, Matsukawa (Iwaizumi serves after Oikawa, arc2.md:3713; Hanamaki front at 22-22; Oikawa front left at 24-23; Kindaichi back row at 25-23).

**Logs and results.**

- MAT2B_set2_page.log, as written (Hanamaki serves at 1-1), plus a check that 17-17 is a Seijoh side-out (arc2.md:3468 "and Seijoh had it back. 17-17."):
  `No order of the unknown rallies fits every check in the log.` and `line 39 (at 17-20): the log gives Karasuno's rotation as Tsukishima Kageyama Hinata Tanaka Asahi Daichi, the rallies give Hinata Tanaka Asahi Daichi Tsukishima Kageyama`
- MAT2B_set2_fix_oikawa.log, Oikawa serves at 1-1: `468 order(s) of the unknown rallies fit every check.` It runs through 18-20 to 25-23 with the ch 29 bookkeeping (arc2.md:3904) and the libero and sub lines: `libero Karasuno: Nishinoya in for Tsukishima (position 1)`, `sub Karasuno: Nagi in for Asahi (substitution 1 of 6)`, `libero Nishinoya would rotate to the front row, so Tsukishima comes back for him`.
- MAT2B_set2_fix_iwaizumi.log, a second fix idea (Iwaizumi serves at 1-1, Kunimi before Kindaichi): fails, `line 40 (at 17-20)`. So Oikawa is the only first server that works (MAT2B-03).
- The earlier run's FIXTEST log passed without the 17-17 side-out check; with it the fix still passes.

**Rallies.** Nagi's stint (18-20 to 25-23): every rally checked by hand against the bookkeeping rotation. Nagi is left front from 18-20 to 21-21, middle at 22-21, right at 23-22 and 24-23, serves at 24-23, back right for the dig. Iwaizumi is right front across from Nagi (arc2.md:3615), Oikawa front left at 24-23, Iwaizumi's back-row attack at 25-23 from position 5 (back row, as the page says). Tsukishima back on for Noya at 23-22 is the libero rule (arc2.md:3729). Ukai's line at arc2.md:3693 "If he goes on now, he goes on for Kiyose, and Kiyose's done for the set. That's the rule." is the 2012 rule (15.6.2). Timeouts: Seijoh 1 (8-4), Karasuno 1 (17-20). Subs: 1. The ch 29 nosebleed is the allowed CORE exception (not a finding).

Ch 30 (Mio) retells the set: 8-4 (arc2.md:3967 "Nagi's team was winning 8 to 4."), Oikawa's three serves from 17-17 (arc2.md:3987 "he served three times and won three times. 17-20."), 21-20, "six more points" after the free ball (21-21 to 25-23 is six), 24-23 and 25-23. All agree with ch 28 to 29. One bench detail doesn't (MAT2B-10).

**Too little data (not a finding):** 4-1 to 8-4 and 8-6 to 17-16 name only a few rallies; the tool fills them (468 orders), so the Seijoh front/back facts there (Iwaizumi at 10-9 and 12-12) depend on the fill and aren't findings.

### Set 3 (ch 30 to 31): Seijoh 33-31

**Lineups.** Karasuno's order is fixed by the page's servers: Kageyama (5-8 rally), Hinata (Yamaguchi for him), Tanaka, Asahi, Daichi, Tsukishima, the same cycle as set 2. Seijoh: Oikawa serves at 4-7 (arc2.md:4419, arc2.md:4468), Iwaizumi at 5-8 (arc2.md:4506), Kunimi at 27-27 (arc2.md:4762), Oikawa at 31-32 (arc2.md:4804). Four Seijoh side-outs from 27-27 to 31-32 put Kunimi two after Oikawa: Oikawa, Iwaizumi, Kunimi, then Kindaichi, Hanamaki, Matsukawa, as in the notes (arc2.md:4918).

**Log and result.** MAT2B_set3_page.log (the earlier run's log, rechecked line by line; its opening to 4-7 is the ch 31 notes' path, since the page starts at 4-7): `678 order(s) of the unknown rallies fit every check.` The earlier ALTOPEN log (another opening) gives the same count.

**Rallies.** Yamaguchi's pinch serve and Hinata's return are legal (`sub Karasuno: Yamaguchi in for Hinata (substitution 1 of 6)`, `sub Karasuno: Hinata in for Yamaguchi (substitution 2 of 6)`). Noya in for Tsukishima at Hinata's serve (position 5), then in for Hinata after the 19-20 rally (a completed rally between two replacements, arc2.md:4907), fits Noya's digs at 20-20. Kunimi front left for the 24-24 stuff and the 24-25 cross; Kindaichi front at 25-25; Iwaizumi front at 25-26, 30-31 and 31-32; on the last ball Iwaizumi, Kunimi and Kindaichi are in front with Oikawa serving, so "Three white jerseys" fits. Timeouts: Karasuno 2 (12-13, 23-24), Seijoh 1 (27-26), and arc2.md:4800 "Karasuno had no timeouts left." is right. No technical time-outs anywhere in the match (none should be).

**Too little data (not a finding):** 0-0 to 4-7 is not on the page; 6-8 to 17-19 names only a few rallies (8-10, 11-12, 12-13, 13-14, 15-15, 16-17).

---

### Findings

| ID | Ch (WN) | Evidence | What breaks | Verdict | Root cause | Severity | Fix idea (touches) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MAT2B-01 | 27 (WN 047) | arc2.md:2908 "On the scoreboard Seijoh was ahead by three." | Needs a tied timeout; the lowest tie (4-4) leaves Karasuno one point short at 20-11 with the page's servers. Tool error at 11-19. The ch 27 notes' 3-3 fails too. | Confirmed hole | A score said in passing never run through the tool | Minor | "ahead by four"; notes: timeout at 3-4, then 8 and 16 rallies to 20-11 (ch 27 prose and block, WN 047) |
| MAT2B-02 | 26 (WN 046) | arc2.md:2749 "Seijoh sided out on the next rally, and a few rallies after that it was Oikawa's turn to serve." | Seijoh already had the serve from Kageyama's miss, and the page forces Oikawa to serve the very next rally (Details). (overlaps SS-024) | Confirmed hole | Compressed summary | Cosmetic | "Seijoh had the serve back, and it was Oikawa's turn." (ch 26, WN 046) |
| MAT2B-03 | 28 (WN 049) | arc2.md:3408 "and Hanamaki went back to serve for them." | Seijoh's first set 2 server must be Oikawa; Hanamaki also puts Kindaichi in the back row for rally 1. Tool error at 17-20. | Confirmed hole | Server named for colour, not from rotation | Minor | Oikawa serves there, a quiet first serve Daichi passes; 3410 and 3412 follow (ch 28, ch 29 block, WN 049) |
| MAT2B-04 | 28 (WN 050) | arc2.md:3460 "Kunimi tipped a ball over Tanaka's block" then arc2.md:3464 "15-15." | On that rally Kunimi and Tanaka are both in the back row, whatever the fill (Details). | Confirmed hole | Opponent rotation never tracked | Minor | Kunimi's tip and Ennoshita's line move to an earlier Seijoh point; 15-15 goes to a front-row hitter (ch 28, ch 29 block, WN 050) |
| MAT2B-05 | 28, 29 (WN 049) | arc2.md:3380 "Karasuno served first." vs arc2.md:3896 "Set 2 starts with Seijoh serving (Karasuno served first in set 1)" | Rule 12.2.1: set 2 goes to the side that received first in set 1. Notes and page can't both stand. | Confirmed hole | Notes and page disagree | Cosmetic | Notes only: Seijoh served first in set 1 (the page allows it; the log runs clean) (ch 27 and ch 29 blocks) |
| MAT2B-06 | 28 (WN 050) | arc2.md:3506 "I need your arm in two rotations" | Asahi's spot is at 5; one Karasuno side-out puts it front left, as arc2.md:3605 shows. (overlaps SS-026) | Confirmed hole | A count in dialogue not checked | Minor | "I need your arm next rotation" (ch 28, WN 050) |
| MAT2B-07 | 29 (WN 051) | arc2.md:3693 "But we've just taken three in a row off them, Sensei" | 18-20, 19-20, 20-20, 21-20 is four in a row. | Confirmed hole | A count in dialogue not checked | Cosmetic | "four in a row" (ch 29, WN 051) |
| MAT2B-08 | 29 (WN 051) | arc2.md:3659 ""TIP!" Nagi yelled, while Kunimi was still in the air. "Short! Behind Tanaka-senpai!"" | Five words inside a tip's flight; the impossible-plays table allows one or two. | Confirmed hole | Compressed rally gives too many words to one moment | Cosmetic | Keep "TIP!" alone; Noya reads the rest (ch 29, WN 051) |
| MAT2B-09 | 29 (WN 052) | arc2.md:3749 "Nagi was seeing him double." then arc2.md:3767 "He hit the outer edge of it, the fingertips nearest the antenna" | A precise tool with double vision, the rally after he misjudged a quick for depth. (overlaps SS-027) | Unexplained | Cost and skill in the same beat | Minor | One beat of how: he shuts one eye at the top, or aims at the antenna, not the hand (ch 29, WN 052) |
| MAT2B-10 | 30 (WN 053) | arc2.md:4073 "The man with the hair band had been standing with his arms crossed since Nagi went on" vs arc2.md:3591 "On the bench, Ukai was the only one still sitting." | The POV retelling contradicts set 2's own bench at 18-20. | Confirmed hole | Retold scene not checked against the original | Cosmetic | Mio: "had had his arms crossed since Nagi went on" (ch 30, WN 053) |
| MAT2B-11 | 31 (WN 056) | arc2.md:4560 "at Kunimi standing in the back row" then arc2.md:4570 "Kunimi tipped once, soft, over the block" | The page leaves two rallies from 12-13 to 13-14; Kunimi can't reach the front row before both are over, so the tip is a back-row attack. | Confirmed hole | Opponent rotation never tracked | Minor | Make both tells back-row ones: a half-speed dig, a ball he lets go (ch 31, WN 056) |
| MAT2B-12 | 31 (WN 057) | arc2.md:4782 "Hinata sided out on the fast quick, gone before Kindaichi had left the floor." | With Oikawa serving next, Seijoh's front row at 31-31 is Oikawa, Iwaizumi, Kunimi; Kindaichi is back row. | Confirmed hole | Opponent rotation never tracked | Minor | "gone before the block had left the floor" (ch 31, WN 057) |
| MAT2B-13 | 31, 33 (WN 057, 060) | arc2.md:4806 "Now all three pairs were on Hinata's feet." then arc2.md:4816 ""Coach..."" and arc2.md:5318 "One second before. Too late to say." | He reads the whole plan before the serve, then sits silent through serve and pass, after Ukai's "you tell me right then". Ch 33 moves the read to the pass. (overlaps SS-029) | Confirmed hole | The bench read comes before the serve, the words after the pass | Major | The eyes switch to the feet as the pass goes up (Oikawa's talk stays before the serve) (ch 31, ch 31 block, WN 057) |

#### Details

**MAT2B-01.** The page forces the timeout to come at least one point after a tie. Before Asahi's kill (arc2.md:2771) Seijoh has at least 4 points (two early, Kageyama's long serve, and the lost serve of the player between Kageyama and Hinata) and Karasuno at least 2 (the dump, Hinata's quick). Asahi's kill makes it 3-4 at the least. A tie needs one more Karasuno point, and that point is missing at the other end: with the timeout at 4-4, Kageyama serves again at 8-10, Oikawa's run ends 8-15, Tanaka's line is 9-15, and three more Karasuno side-outs are needed before the server at 11-19, which takes 12 points. The tool stops there: `line 41 (at 11-19): the log says Karasuno serves next, but Seijoh has the serve`. With 3-4 the whole set runs (3 orders). Ch 27's notes (arc2.md:3234 "at Seijoh's timeout the score was 3-3") fail at once: `line 24 (at 3-3): the log says Hinata serves next, the rotation gives Tanaka`. The prose at the timeout still works with 3-4: arc2.md:2777 "nobody was running away with it."

**MAT2B-02.** Karasuno's order puts Kageyama four turns after Hinata (MAT2B-01's front/back facts), so Seijoh sides out four times between Kindaichi's serve and Oikawa's at arc2.md:2916: Oikawa is four after Kindaichi. Between Kageyama's long serve and Kindaichi's serve Seijoh sides out three times (Kageyama's miss, the next Karasuno server's lost serve, Hinata's lost serve after the timeout). So the server who takes over on Kageyama's miss is two before Kindaichi, which is Oikawa. ChatGPT's SS-024 caught "sided out"; "a few rallies after that" is wrong for the same reason.

**MAT2B-03.** Karasuno is at the same rotation at 17-20 as at 0-0 (Tsukishima at 1), so it has sided out 6 times (or 12), and Seijoh, who sided out first, 7 times by 17-17. Seijoh's server at 17-17 is Oikawa, so the first one was Oikawa too. Hanamaki can't be. On top of that, with Hanamaki at 2 for rally 1, Kindaichi is in the back row whatever the order, and arc2.md:3382 "Kindaichi was across from him." has him at the net. The fixed log passes with Oikawa. The serve at 3412 then becomes Oikawa's first serve of the set; the fix idea keeps it quiet on purpose (Kageyama's fist, a good pass).

**MAT2B-04.** Oikawa at 2 is on the page (arc2.md:3466 "He knew Oikawa was in position two now, front right."), and Seijoh can't side out again before 17-17, or Iwaizumi would serve there. So on the tip rally Seijoh has Matsukawa at 1 (or, if the tip itself won the serve back, the rotation one before). MAT2B-03 makes Oikawa the first server, and rally 1 then needs Kindaichi third in the order (front at position 4), so Kunimi is fourth: at 5 or 6, back row, either way. Karasuno receives (or serves) that rally one turn before Tsukishima serves at 17-17, so Tanaka is at 5 too. MAT2B_set2_fix_oikawa.log, rally 30: `B 1:Matsukawa 2:Oikawa 3:Iwaizumi 4:Kindaichi 5:Kunimi 6:Hanamaki` and `A 1:Daichi 2:Tsukishima 3:Kageyama 4:Hinata 5:Tanaka 6:Asahi`. Putting Kunimi third instead (MAT2B_set2_fix_iwaizumi.log) breaks Karasuno's rotation at 17-20. The ch 31 callback (arc2.md:4546 "Ennoshita on the bench: *He's been doing that since it got close.* Tipping.") survives if the tip moves earlier.

**MAT2B-11.** At 12-13 Seijoh has the serve and Kunimi is in the back row (arc2.md:4542, arc2.md:4560). The next scores the page gives are arc2.md:4584 "13-14. 15-15", so Ukai's "two more rallies" are 13-13 and 13-14: a Karasuno side-out, then a Seijoh side-out, and Kunimi only rotates forward after the second one ends.

**MAT2B-12.** Kunimi serves at 27-27; Seijoh then sides out at 28-29, 29-30, 30-31 and 31-32, and Oikawa serves at 31-32. So Kunimi is two after Oikawa, and at the 31-31 rally the server is the one before Oikawa, with Oikawa, Iwaizumi and Kunimi in front. The tool's line for that rally: `B 1:Matsukawa 2:Oikawa 3:Iwaizumi 4:Kunimi 5:Kindaichi 6:Hanamaki`.

**MAT2B-13.** Before the serve Nagi sees Oikawa talk to each blocker and all three look at Hinata's feet (arc2.md:4804, arc2.md:4806), and he works out the whole plan (arc2.md:4810). Then arc2.md:4812 "Seijoh served. Daichi passed it" and only then "Coach...". Ch 28 set the rule he breaks: arc2.md:3318 "Next time you see something, you tell me right then." Ch 31 itself says arc2.md:4832 "He'd seen it one second before it happened", and ch 33 says the eyes moved "when the pass went up" (arc2.md:5324).

#### ChatGPT items (my own check)

- SS-024: agree on arc2.md:2749 (MAT2B-02; "a few rallies after that" is wrong too). Disagree on arc2.md:3416 "Karasuno kept the serve.": it opens the run of Karasuno-served rallies that follows (3-1 and 4-1 on Kageyama's serve), so it reads as *kept it from then on*. Not a hole.
- SS-026: agree (MAT2B-06), Minor.
- SS-027: agree, Unexplained, Minor (MAT2B-09).
- SS-029: agree, Confirmed, Major (MAT2B-13).

#### Not a hole

- Back-row attacks: in set 3 Iwaizumi is at 5 or 6 at 20-20 and 22-22 and at 1 at 27-27 (the ch 31 notes call that one a back-row hit), and Asahi is at 6 when he hits into two blockers at 23-24 (arc2.md:4708); in set 1 Tanaka is in the back row for either his cross at 4-7 or Suga's set at 20-11, whatever the order, and Hanamaki is at 5 at 8-15. All are legal from behind the 3 m line, and the page never puts any of them in front of it.
- arc2.md:4528 "For eleven rallies in set 2 that had been Nagi": he was on court for exactly eleven rallies (17-20 to 25-23).
- arc2.md:3018 "Seijoh's libero put it up for the number 3": the hitter is in the back row and the page doesn't say finger set, so no libero fault can be shown.
- Subs, starter re-entry and libero use in all three sets follow the 2012 rules (tool lines above).


## Arc 3 (ch 37 to 52)

Step 2, category 4 (MATCHES) of prompt 03. Read only. Logs in planning/rewrite/audit/logs/, helper scripts in planning/rewrite/audit/tools/.

### Summary

- 16 findings. Confirmed hole 9 (Minor 7, Cosmetic 2). Unexplained 5 (Minor 4, Cosmetic 1). Not a hole 1. Preference 1. No Major.
- Already fixed: none. DEC17 B18 (ch 45 Ukai paragraph, a6f7559) and F3 (ch 41 "eight years", 38cd577) touch none of these lines.
- Top root causes:
  1. Rotation not tracked between named rallies. When a player serves, the other team is always in the same rotation (side-outs alternate), and a wing in the back row can only attack from behind the line. Four findings (MAT3-01, 03, 08, 13) come from this.
  2. "At X-Y" used both for the score a rally started at and the score it made, inside the same set (MAT3-13, MAT3-14).
  3. Continuity rotation notes written to fit the prose, without running them. The ch 49 and ch 50 notes fail rotation.py (MAT3-12, MAT3-13). The ch 51 note passes.
  4. Too many actions packed into one moment of a rally (MAT3-04, MAT3-07, MAT3-11).
  5. Facts written from memory: a libero rule (MAT3-05), Yaku serving (MAT3-09), a canon result (MAT3-02), a count that missed an earlier scene (MAT3-06).

How to read the tool lines: rotation.py prints `No errors. Final score X-Y.` for a log without gaps, `N order(s) of the unknown rallies fit every check` for a log with `fill` lines that works, and `No order of the unknown rallies fits every check in the log.` plus the first error when nothing works. Lines marked WITNESS in a log are not in the book; they only split a long gap so the search finishes.

### Per match

#### Ch 37 to 38 (WN 066 to 069)
No matches or scored drills.

#### Ch 39 game 1, Shinzen 19-25 (WN 070)
- Lineup: Suga setting, Narita and Tsukishima middles, Daichi, Asahi, Tanaka, Noya libero; Nagi in at 14-18 for Asahi in the back row (arc3.md:718 "Nagi went in at 14-18 for Asahi, in the back row.").
- Log: none, too little data (one score and the final).
- Checked: his back-row hit is legal, taken from behind the line (arc3.md:726 "a high back-row ball on the right, from behind the three-meter line").

#### Ch 39 game 2, Fukurodani 17-25 (WN 070 to 071)
- Lineup: Nagi starts back right in Asahi's spot (arc3.md:764 "Kiyose, you're in. Same spot."; arc3.md:776 "Nagi started at the back right."). Fukurodani serve first with Akaashi right front and Bokuto left front. Other spots not on the page (placeholders in the log).
- Log: planning/rewrite/audit/logs/ch39_fukurodani_g2.log (0-1, gap, 6-11 timeout).
- Tool: `8008 order(s) of the unknown rallies fit every check (counted up to 1000).` No errors.
- Script: planning/rewrite/audit/tools/ch39_pairs.py lists every (Nagi front row, Bokuto) pairing in a 17-25 set. Only one state has both in the front row: Karasuno serving, Nagi at 4, Bokuto at 2. Any Bokuto kill ends that state. Finding MAT3-01.

#### Ch 39 games 3 and 4, Ubugawa 21-25, Shinzen 23-25 (WN 071)
- Too little data for a log (final scores only). Canon check on game 4: finding MAT3-02.

#### Ch 40 Tokyo day 2, game 1, Nekoma 25-17 (WN 072 to 074)
- Lineups: Nekoma Kenma, Kuroo, Lev (Yaku for him in the back row), Yamamoto, Fukunaga, Kai. Karasuno Kageyama, Hinata, Tsukishima (Noya), Daichi, Asahi, Tanaka. Nekoma's order comes from arc3.md:1251 "now Kenma was in the front row, on the right, with Tora on the left and Kuroo in the middle", taken back two Nekoma side-outs. Lev has to be at 5 at 15-10 (anywhere else he serves while Yaku is on).
- Log: planning/rewrite/audit/logs/ch40_nekoma_g1.log, from 12-8 (Nagi in to serve) to 25-17, with a `rot` check at 15-10 and Nagi at 4 after 21-12.
- Tool: `112 order(s) of the unknown rallies fit every check.` No errors.
- The tool's own timeline puts Tora (Yamamoto) at 6, 5, 5, 5 for the rallies at 12-8, 12-9, 13-9 and 14-9. Finding MAT3-03.
- Too little data before 12-8 and for game 2.

#### Ch 41 Tokyo day 2 results (WN 075 to 076)
- Results only (continuity arc3.md:1886). Consistent with ch 40. No log.

#### Ch 43 camp day 1, Fukurodani 17-25 (WN 080)
- Too little data (14-19 and the final). No log.

#### Ch 43 camp day 2, Ubugawa 21-25 (WN 081)
- Lineup: Nagi in for Tanaka at 14-17 to serve (arc3.md:2575 "Ukai sent him in at 14-17, for Tanaka"). Other spots placeholders.
- Log: planning/rewrite/audit/logs/ch43_ubugawa_day2.log, 14-17 to 21-25, with Nagi middle back at 19-22 and Tanaka back on after 21-23.
- Tool: `1 order(s) of the unknown rallies fit every check.` No errors. Only one path fits, and it is the one the prose implies (16-20 side-out, three Karasuno points, two Ubugawa, then side-outs at 20-22 and 21-23). Clean.

#### Ch 44 nights 4 and 5, the third gym (WN 082 to 083)
- Dig drills, not scored as sets. Finding MAT3-04 (SS-041).

#### Ch 45 camp day 6, Ubugawa 23-25 and Shinzen 20-25 (WN 084 to 085)
- Lineup (Ubugawa): arc3.md:3197 "Kageyama, Hinata, Tsukishima, Daichi, Asahi. Nishinoya. Kiyose on the wing. Tanaka's spot. Whole set." Order not on the page.
- Log: planning/rewrite/audit/logs/ch45_ubugawa_day6.log, score path 15-18 to 23-25 only.
- Tool: `84 order(s) of the unknown rallies fit every check.` No errors.
- Shinzen game: too little data (8-12 timeout, 20-25).
- Findings MAT3-05 (SS-042) and MAT3-16 (wording).

#### Ch 46 camp day 7 (WN 086 to 087)
- Four games, no scores (arc3.md:3644). Akaashi's line-or-cross drill: finding MAT3-07 (SS-050). Count of whole sets: finding MAT3-06 (SS-051).

#### Ch 47 night 7, 3 on 3 decider, Owls 15-9 (WN 089)
- Lineups: Cats Kuroo, Lev, Nagi; Owls Bokuto, Akaashi, Hinata; Akaashi serves first.
- Log: planning/rewrite/audit/logs/ch47_3v3_decider.log (Akaashi serves 0-1, 0-2, 0-3, then the gap to 9-15, to 15).
- Tool: `167960 order(s) of the unknown rallies fit every check (counted up to 1000).` No errors. Too little data for more.

#### Ch 48 camp day 8, Shinzen 25-23 (WN 090 to 091)
- Lineup: continuity arc3.md:4426, Kageyama, Hinata, Tsukishima, Daichi, Tanaka, Noya, Nagi in Asahi's spot. The order at 6-7 is worked back from the 21-21 rally and arc3.md:4295 "The rotation brought Nagi to the end line." Shinzen names are placeholders (the book names roles).
- Logs and tool:
  - planning/rewrite/audit/logs/ch48_shinzen_A_noRSline.log: `23088 order(s) of the unknown rallies fit every check (counted up to 1000).` No errors. The Shinzen rotation printed at 24-23 is the same as at 6-7: `B 1:ShinOH2 2:ShinRS 3:ShinMB1 4:ShinAce 5:ShinSetter 6:ShinMB2`.
  - planning/rewrite/audit/logs/ch48_shinzen_B_RSrightback.log (adds the book's "rotated to the right back"): `No order of the unknown rallies fits every check in the log.` Error: `line 36 (at 24-23): the log gives Shinzen's rotation as ShinRS ShinMB1 ShinAce ShinSetter ShinMB2 ShinOH2, the rallies give ShinOH2 ShinRS ShinMB1 ShinAce ShinSetter ShinMB2`
  - planning/rewrite/audit/tools/ch48_invariant.py tries every path through the book's scores, without the witness lines: `paths reaching 23-23 with Nagi serving: Shinzen rotation shift since 6-7 = [0]`.
- Finding MAT3-08.

#### Ch 49 camp day 8, Nekoma 24-26 (WN 092 to 093)
- Lineup: Nagi starts middle back (arc3.md:4493), Kenma back row (arc3.md:4491), Nekoma serve first. The orders exist only in the continuity note (arc3.md:4764).
- Logs and tool:
  - planning/rewrite/audit/logs/ch49_nekoma_note_path.log (the note's orders and path): `No order of the unknown rallies fits every check in the log.` Error: `line 45 (at 24-23): the log says Tanaka serves next, the rotation gives Tsukishima`
  - planning/rewrite/audit/logs/ch49_nekoma_fitting_order.log (an order that fits the prose, see below): `No errors. Final score 24-26.`
- Scripts: planning/rewrite/audit/tools/ch49_paths.py (note orders against every front/back-row line in the prose: no path), ch49_allorders.py and ch49_standard.py (all orders: `1056 fit; 36 with both teams' middles opposite each other`). So the prose works; the note does not. Wing attacks are treated as possible back-row attacks (soft); quicks, blocks and explicit "front row"/"back row" lines bind.
- Findings MAT3-09 (SS-043), MAT3-10, MAT3-11 (SS-056), MAT3-12.

#### Ch 50 Ubugawa 21-25, final set 1 21-25 (WN 094)
- Too little data for logs (final scores, Nagi a back-row sub for two rotations, the new quick at 18-22).

#### Ch 50 final set 2, Karasuno 25-23 (WN 095)
- Lineup: Nagi in Asahi's spot for the whole set, starting front left (arc3.md:4881 "on the right side in the front row for the first three rotations"). Order only in the continuity note (arc3.md:5012): Tanaka, Nagi, Hinata, Kageyama, Daichi, Tsukishima.
- Logs: planning/rewrite/audit/logs/ch50_set2_note_r1_A.log to ch50_set2_note_r3_B.log (six starts: every rotation with Hinata in front for the 13-13 quick, either side serving, then the note's "Tsukishima is front with Nagi at 15-17").
- Tool, all six: `No order of the unknown rallies fits every check in the log.` First one: `line 14 (at 15-17): the log gives Karasuno's rotation as Daichi Tsukishima Tanaka Nagi Hinata Kageyama, the rallies give Tsukishima Tanaka Nagi Hinata Kageyama Daichi`
- Script: planning/rewrite/audit/tools/ch50_set2.py, every Karasuno order: `12 Karasuno orders fit; 0 of them with the middles opposite each other`, and `Continuity note's order fits: False`.
- Finding MAT3-13.

#### Ch 51 final set 3, Fukurodani 25-23 (WN 096 to 097)
- Lineups: continuity note arc3.md:5443, Karasuno Daichi, Hinata, Nagi, Tanaka, Tsukishima, Kageyama; Fukurodani Konoha, Akaashi, Washio, Bokuto, Sarukui, Onaga; Konoha serves first.
- Logs and tool:
  - planning/rewrite/audit/logs/ch51_set3_A_result_scores.log ("At 7-9" and "At 7-10" as the scores those rallies made): `No errors. Final score 8-10.`
  - planning/rewrite/audit/logs/ch51_set3_B_start_scores.log (the same words read the way the rest of the set uses "at"): error `line 13 (at 8-11): the log expects 8-10 after this rally, the rallies give 8-11`
  - planning/rewrite/audit/logs/ch51_set3_endgame.log (19-21 timeout to 23-25, every named server and the rotation at 20-21): `No errors. Final score 23-25.`
- Findings MAT3-14 (SS-044) and MAT3-15 (SS-045).

#### Ch 52 (WN 098 to 099)
No matches.

### Findings table

| ID | Ch (WN) | Evidence | What breaks | Verdict | Root cause | Severity | Fix idea (touches) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MAT3-01 | 39 (071) | arc3.md:840 "On the next one he waited, and Bokuto hit over him" | Only Bokuto's first swing at Nagi can be a front-row swing; the next five must come from the back row, and the text never says so | Unexplained | Rotation not tracked | Minor | Spread the three tries over two front-row turns, or name the pipe; ch 39, WN 071 |
| MAT3-02 | 39, 41, 48 (071, 075, 090) | arc3.md:886 "Shinzen won 25-23 on everything else." | Canon has Karasuno beat Shinzen 25-21 on this trip [wiki: List of Matches]; the notes say canon has them lose every game | Confirmed | Canon claim in a note not checked | Minor | Decide in 04: keep the canon win (game 4) or log it as a vertical change; fix notes arc3.md:977, 1886, 4423; ch 39, 41, 48 |
| MAT3-03 | 40 (073) | arc3.md:1177 "At 13-9 Tora went up on the left against Kageyama and Shoyo" | Tora is in the back row (6, then 5) for all four swings from 12-8 to 14-10, yet hits like a front-row wing | Unexplained | Rotation not tracked | Minor | Give those balls to Fukunaga or Kuroo, or move Tora's swings after 15-10; ch 40, 41, WN 073, 075 |
| MAT3-04 | 44 (083) | arc3.md:2960 "He got there with time to turn around and wait, and look up, and watch the ball come off Kuroo's fingertips" | He sees the hit with the arm already back, then goes three steps, turns and waits before the ball leaves the block | Confirmed (overlaps SS-041) | Too much in one moment | Minor | He starts moving on the set and arrives as the deflection flies; ch 44, WN 083 |
| MAT3-05 | 45 (085) | arc3.md:3391 "setting with his fingers in the air, which a libero may only do from back there" | The rule is wrong: a libero may finger-set anywhere; only a teammate's attack above the net off a front-zone finger set is barred | Confirmed (overlaps SS-042) | Rule from memory | Cosmetic | Reword to the real rule; ch 45, WN 085 |
| MAT3-06 | 46, 48, 49 (086, 090, 093) | arc3.md:3650 "It was the second whole set of his life on the wing." | He already played a whole set on the wing in ch 39 game 2 and in ch 45, so this is his third; ch 48 and 49 then count one short too | Confirmed (overlaps SS-051) | Count missed an earlier scene | Minor | Make the counts third, fourth, fifth (or drop the count); ch 46, 48, 49, WN 086, 090, 093 |
| MAT3-07 | 46 (087) | arc3.md:3716 "at the top, with his arm already back, Akaashi said" | A word heard at the top leaves about the length of the swing to hear it and change the hit, about a human reaction time [memory] | Unexplained (overlaps SS-050) | Too much in one moment | Minor | Akaashi calls it at the plant or take-off; ch 46, WN 087 |
| MAT3-08 | 48 (090, 091) | arc3.md:4305 "who'd rotated to the right back" | Each time Nagi serves, Shinzen are in the same rotation, so their right-side hitter can't be front row at 6-7 and right back at 24-23 | Confirmed | Rotation not tracked | Minor | Serve the outside hitter at 6-7, or at 24-23 put the right-side hitter at the net; ch 48, WN 090 or 091 |
| MAT3-09 | 49 (092) | arc3.md:4587 "He talked about Kuroo's quick and Yaku's serve" | Yaku is Nekoma's libero and can't serve | Confirmed (overlaps SS-043) | Rule from memory | Minor | Make it Yaku's passing or a real server; ch 49, WN 092 |
| MAT3-10 | 49 (092) | arc3.md:4565 "But Kenma was six meters from him" | He is "deep in the back corner" (about nine meters or more from Kenma at the net), and ch 43 says he can only pick out one sound sitting still with his eyes shut | Unexplained | Earlier limit not carried | Minor | Fix the distance and show the week of listening has sharpened it; ch 49, WN 092 |
| MAT3-11 | 49 (093) | arc3.md:4629 "Nagi laughed out loud on the way down." | Yaku digs, stands, looks and speaks while Nagi is still in the air, and while the rally is live | Confirmed (overlaps SS-056) | Too much in one moment | Minor | Yaku speaks after the rally ends; Nagi laughs after he lands; ch 49, WN 093 |
| MAT3-12 | 49 (note) | arc3.md:4764 "24-23 sideout, Tanaka serves (Nagi middle back)" | The note's own path makes Tsukishima the server at 24-23, puts Kenma back row at 14-15 and Daichi front at 16-15 | Confirmed | Note not run | Cosmetic | Replace with a fitting order (log below); ch 49 note |
| MAT3-13 | 50 (095) | arc3.md:4889 "At 9-9, at 14-13, at 19-19." | "At 14-13" only works as the score the quick made. The prose then fits only orders with Hinata and Tsukishima side by side; the note's order fails | Unexplained | "At" used both ways; note not run | Cosmetic | "at 13-13", and give the 14-17 block to Hinata (then the note's order fits); ch 50, WN 095 |
| MAT3-14 | 51 (096, 097) | arc3.md:5059 "At 7-10 he did it again, the other way." | Read like "at 5-6" and "At 13-14" in the same set, these rallies make 7-10 and 7-11, so 8-10 is impossible | Confirmed (overlaps SS-044) | "At" used both ways | Minor | Make it "At 7-8 ... At 7-9" and keep 8-10; ch 51, WN 096 |
| MAT3-15 | 51 (096) | arc3.md:5055 "and Bokuto himself from behind the three-meter line, a pipe up the middle" | Nothing: legal at 7-8 with the note's orders | Not a hole (overlaps SS-045) | n/a | n/a | none |
| MAT3-16 | 45, 50 (084, 095) | arc3.md:3259 "threw it back over his own shoulder, blind and high" | "Threw" reads as a catch and throw, which is a fault | Preference | Wording | Cosmetic | "sent it back" or "swung it back"; ch 45, 50, WN 084, 095 |

### Details

#### MAT3-01: Bokuto's five extra swings in ch 39 game 2
- Evidence: arc3.md:834 "A few rotations later Nagi came up to the front row and switched to the right side, across the net from Bokuto's spot." Then arc3.md:834 "Bokuto waited at the top of his jump until Nagi's hands were on the way down, and hit the ball off the tips of Nagi's fingers". Then arc3.md:840 "On the next one he waited, and Bokuto hit over him", "the ball hit Tsukishima's hands and dropped onto Fukurodani's floor", "for the next three rallies he hit everything into the net". Ch 39, WN 071.
- Reproduce: Karasuno receive first with Nagi at 1, so he is front at their 3rd to 5th side-outs. Fukurodani serve first with Bokuto at 4, so he is front only until their 3rd side-out. planning/rewrite/audit/tools/ch39_pairs.py prints the only overlap: `K side-outs 3, F side-outs 2, Karasuno serving: Nagi P4, Bokuto P2 FRONT`. Every other state in Nagi's front-row turn has Bokuto in the back row. Bokuto's first kill gives Fukurodani the side-out, which takes him to serve.
- Verdict: Unexplained. Back-row attacks are legal, so the scene can work, but five swings in a row from behind the line read as front-row hits.
- Fix: put the first try at one front-row turn and the Tsukishima block at the next time round, or say he came from the back row.

#### MAT3-02: The Tokyo trip result against Shinzen
- Evidence: arc3.md:886 "Shinzen won 25-23 on everything else." Ch 39, WN 071. The notes: arc3.md:977 "Canon: Karasuno lose every game on trip 1." arc3.md:1434 "a busload of people who'd lost eight games in two days" (WN 075). arc3.md:1886 "canon: Karasuno lose the weekend". Ch 48 note arc3.md:4423 "flips canon".
- Canon: [wiki: List of Matches] lists "Karasuno High vs. Shinzen High" "1:0 / 25-21" in chapter 79 ("Center Ace"), in the trip before the camp. The camp game against Shinzen that canon lists is a 23-25 loss.
- Verdict: Confirmed. The book removes a canon win in ch 39 and adds a win in ch 48. Inside the story it is consistent (arc3.md:4191 "We've never beaten them." holds for the book's own results), so no reader breaks. It does break 04_REWRITE_DESIGN.md's rule that canon results stay (vertical change). GPT's SS-054 calls it a choice; the wiki shows the note's canon claim is wrong.
- Fix: decide in 04. Either Karasuno win game 4 25-21 (and ch 48's "never beaten them" changes), or record both changes as approved exceptions and correct the three notes.

#### MAT3-03: Tora's swings from the back row in ch 40
- Evidence: arc3.md:1167 "Tora hit it down the line." arc3.md:1173 "Tora put it away. 13-9." arc3.md:1177 "At 13-9 Tora went up on the left against Kageyama and Shoyo". arc3.md:1195 "Tora hit it into the middle of the back row". Then arc3.md:1251 "Nekoma had rotated on the point before the timeout, and now Kenma was in the front row, on the right, with Tora on the left". Echoed in ch 41, arc3.md:1600 "At 13-9 Yamamoto went up on the left". Ch 40, WN 073 and 074.
- Reproduce: planning/rewrite/audit/logs/ch40_nekoma_g1.log passes, and its timeline shows `A 1:Yaku 2:Kai 3:Fukunaga 4:Kenma 5:Kuroo 6:Tora` at the 12-8 rally and `A 1:Kai 2:Fukunaga 3:Kenma 4:Kuroo 5:Tora 6:Yaku` at 13-9 and 14-9. Nekoma side out at 13-9 and 15-10 only, so this order is forced by the 15-10 line.
- Verdict: Unexplained. A wing at 6 or 5 can attack from behind the line, but "went up on the left against" a two-man block reads as a front-row hit, and line 1251 presents Tora reaching the front as new.
- Fix: give the 12-9 to 14-10 balls to front-row hitters (Fukunaga, Kuroo), or drop "Nekoma had rotated" and move the order one turn.

#### MAT3-04: Three steps back before the touch (ch 44)
- Evidence: arc3.md:2958 "Everything about Bokuto came at him at once as Bokuto hung over the net." Then arc3.md:2960 "He was already going, three steps back and to the right, toward the stage. He got there with time to turn around and wait, and look up, and watch the ball come off Kuroo's fingertips". Ch 44, WN 083.
- Reproduce: not a score question. With Bokuto's arm back, the hit is a fraction of a second away; three steps, a turn and a wait take longer [memory].
- Verdict: Confirmed (overlaps SS-041, which rates it Major; I rate Minor because the fix is a few words and the outcome stands).
- Fix: he starts on Akaashi's set, from the earlier pattern, and the eye only confirms; he arrives while the deflection is in the air.

#### MAT3-05: The libero rule in ch 45
- Evidence: arc3.md:3391 "He was jumping from behind the three-meter line and setting with his fingers in the air, which a libero may only do from back there". Ch 45, WN 085.
- Rule: RULES_2012.md 19.3.1.4: the libero may finger-set anywhere; a teammate may not complete an attack above the net from a libero's finger set in the front zone.
- Verdict: Confirmed (overlaps SS-042). Cosmetic: the drill itself is legal.
- Fix: "so that Tanaka could hit it above the net" or similar.

#### MAT3-06: Counting whole sets on the wing
- Evidence: ch 39 game 2, arc3.md:764 "Kiyose, you're in. Same spot." He plays front row and back (arc3.md:842 "When he rotated to the back row") and is never taken off; the sting "stayed with him the whole game" (arc3.md:844). Ch 45, arc3.md:3197 "Kiyose on the wing. Tanaka's spot. Whole set." Ch 46, arc3.md:3650 "It was the second whole set of his life on the wing." Ch 48, arc3.md:4257 "It was his third whole set on the wing". Ch 49, arc3.md:4619 "It was his fourth whole set on the wing".
- Verdict: Confirmed (overlaps SS-051). Ch 39 game 2 is missed; also "of his life" ignores Satoshi.
- Fix: third, fourth, fifth, and "of this life" or "here", or cut the counting.

#### MAT3-07: Akaashi's word at the top (ch 46)
- Evidence: arc3.md:3708 "when you're at the top I'll say one word". arc3.md:3716 "at the top, with his arm already back, Akaashi said" (the word is Cross). Results arc3.md:3724 "On the first twenty, six went where Akaashi said. On the second twenty, eleven."
- Verdict: Unexplained (overlaps SS-050). Late wrist changes exist, but hearing a word and choosing a side in that window is at the edge of reaction time [memory, unsure of the exact numbers].
- Fix: the word comes at the plant or the take-off; keep the towel test.

#### MAT3-08: Shinzen's right-side hitter in two places (ch 48)
- Evidence: arc3.md:4237 "Nagi served at 6-7 and sent his float at Shinzen's right-side hitter, the smaller smarter one, in the front row". arc3.md:4295 "The rotation brought Nagi to the end line." arc3.md:4299 "24-23. Nagi's serve again." arc3.md:4305 "who'd rotated to the right back and was standing beside the libero in the passing line". Ch 48, WN 090 and 091.
- Reproduce: side-outs alternate, so between two turns of the same Karasuno server the other team has made exactly as many side-outs as Karasuno, a multiple of six. planning/rewrite/audit/tools/ch48_invariant.py checks every score path through 7-7, 9-9, 13-13, 15, 18, 21-21, 22-21, 22-22, 22-23, 23-23 and finds shift [0]. rotation.py, logs above: with the right-side hitter at 2 at 6-7, the 24-23 check fails (`line 36 (at 24-23)`); the same holds at 3 or 4 by the same count.
- Verdict: Confirmed. New (not in the ChatGPT list).
- Fix: easiest is at 24-23: he thinks about the libero and the outside hitter in the passing line; or at 6-7 he serves the outside hitter in the front row. Keep "And between them, the seam."

#### MAT3-09: Yaku's serve
- Evidence: arc3.md:4587 "He talked about Kuroo's quick and Yaku's serve". Ch 49, WN 092.
- Verdict: Confirmed (overlaps SS-043). Libero can't serve (rule 19.3.1.3).
- Fix: "Yaku's passing" or a real server (Kai or Fukunaga).

#### MAT3-10: Hearing Kenma's hands from the back corner
- Evidence: arc3.md:4561 "Nagi went still, deep in the back corner". arc3.md:4565 "But Kenma was six meters from him, on the other side of the net". Ch 43 rule: arc3.md:2567 "He could still pick that out if he sat still, shut his eyes and listened for nothing else." Ch 49, WN 092; ch 43, WN 080. Ch 52 builds on it (arc3.md:5550 "you heard my fingers on the ball"), so the payoff stays.
- Verdict: Unexplained. The distance is off (the back corner is about nine meters or more from the net), and the stated limit is broken without a word on how he got past it.
- Fix: "nine meters", plus one clause that a week of listening to one setter has made it possible with his eyes open.

#### MAT3-11: Yaku speaks before Nagi lands
- Evidence: arc3.md:4625 "he dug it up off the floor without even getting his knees dirty, and stood up, and looked at Nagi through the net." arc3.md:4627 "Nekoma doesn't leave holes," said Yaku. arc3.md:4629 "Nagi laughed out loud on the way down. Kuroo, landing beside the net, laughed too." Ch 49, WN 093.
- Verdict: Confirmed (overlaps SS-056). Nagi's jump lasts under a second; the ball is also still live after the dig.
- Fix: let the rally finish, then Yaku says it; Nagi laughs on the floor.

#### MAT3-12: The ch 49 continuity rotation note
- Evidence: arc3.md:4764 "24-23 sideout, Tanaka serves (Nagi middle back)" and "14-13 (Kenma, Kuroo, Yamamoto front)".
- Reproduce: planning/rewrite/audit/logs/ch49_nekoma_note_path.log follows the note: `line 45 (at 24-23): the log says Tanaka serves next, the rotation gives Tsukishima`. On the note's path the timeline shows Kenma at 5 at the 14-15 rally (prose arc3.md:4557 "Kenma was in the front row now"), Daichi at 4 at the 16-15 timeout (prose arc3.md:4585 "it's coming at the three of us" about the back row), and Nagi at 1 at the 21-21 rally where he hits a roll over Kuroo.
- With other orders the prose fits (ch49_standard.py: 36 order pairs with both teams' middles opposite). planning/rewrite/audit/logs/ch49_nekoma_fitting_order.log uses Karasuno Tsukishima, Tanaka, Kageyama, Hinata, Daichi, Nagi and Nekoma Kenma, Yamamoto, Lev, Fukunaga, Kai, Kuroo: `No errors. Final score 24-26.`
- Verdict: Confirmed, note only. Cosmetic for readers; it matters for the rewrite, which leans on these notes.

#### MAT3-13: Ch 50 set 2, "at 14-13" and the order
- Evidence: arc3.md:4889 "And the new quick landed again. At 9-9, at 14-13, at 19-19." arc3.md:4891 "Bokuto sulked once, at 15-17, after Tsukishima blocked him again, and Nagi, in the front row". arc3.md:4897 "it was 24-23, Karasuno's set point, with Nagi in the front row on the right, in his last front-row rotation of the set." Note arc3.md:5012 "set 2 order Tanaka, Nagi, Hinata, Kageyama, Daichi, Tsukishima".
- Reproduce: read as the start score, the 14-13 quick makes 15-13, and Karasuno can't then win the 14-17 rally, so 14-13 must be the score it made. With that, planning/rewrite/audit/tools/ch50_set2.py finds 12 Karasuno orders, all with Hinata and Tsukishima next to each other, none with them opposite. The note's order fails in all six rotation.py logs.
- Verdict: Unexplained. Legal, but a real 5-1 lineup puts the middles opposite [memory], and the note's order doesn't work.
- Fix: change "at 14-13" to "at 13-13" so "at" means the start score here too, and replace the note's order with one of the 12 that fit Or give the 14-17 block to Hinata: planning/rewrite/audit/tools/ch50_set2_hinata_block.py then finds `48 Karasuno orders fit; 12 of them with the middles opposite each other` and `Continuity note's order fits: True`.

#### MAT3-14: 7-9, 7-10, 8-10 in the deciding set (SS-044)
- Evidence: arc3.md:5057 "At 7-9 he set Konoha a ball". arc3.md:5059 "At 7-10 he did it again, the other way." arc3.md:5077 "8-10." The same set uses "at" for the start score: arc3.md:5043 "The second time Kageyama set him, at 5-6" then arc3.md:5045 "6-6."; arc3.md:5095 "At 13-14 Kageyama set it again" then arc3.md:5099 "13-15." Akaashi later: arc3.md:5291 "At 8-10," said Akaashi. "The line."
- Reproduce: ch51_set3_A_result_scores.log passes (`No errors. Final score 8-10.`); ch51_set3_B_start_scores.log fails (`line 13 (at 8-11): the log expects 8-10 after this rally, the rallies give 8-11`).
- Verdict: Confirmed (overlaps SS-044). A reader who counts gets 8-11.
- Fix: "At 7-8 ... At 7-9 ...", keep 8-10 and Akaashi's callback. The ch 51 note already says 7-9 and 7-10 are the scores made.

#### MAT3-15: Akaashi and the pipe at 7-8 (SS-045)
- Evidence: arc3.md:5051 "Bokuto rotated to the back row at 7-8." arc3.md:5055 "Three hitters at the net, and Bokuto himself from behind the three-meter line, a pipe up the middle".
- Verdict: Not a hole. With the note's orders, at 7-8 Bokuto serves and Akaashi is at 5; Akaashi coming in to set is normal, and the endgame log confirms every named server and rotation from 19-21 to 23-25.

#### MAT3-16: "Threw it back"
- Evidence: arc3.md:3259 "Nishinoya ran it down and threw it back over his own shoulder, blind and high". Same verb in ch 50: arc3.md:4907 "threw it back over his own head, blind and high".
- Verdict: Preference. A forearm or one-arm swing is meant, but "threw" reads as a held ball.

### Not checked or too little data
- Too little data for a rotation log: ch 39 games 1, 3, 4; ch 40 game 2; ch 41 day 2 games; ch 43 day 1; ch 45 Shinzen; ch 46 day 7 games; ch 50 Ubugawa and set 1; ch 47 3 on 3 past 0-3.
- Not checked: overlap at the serve (the book never gives it); Fukurodani's order in ch 50 set 2 (Konoha "in the front row" at Nagi's serve, arc3.md:4885); ch 45 Ubugawa front rows (no order on the page).

### Preference list
- MAT3-16: "threw it back" for Noya's and Daichi's saves (ch 45, ch 50).
