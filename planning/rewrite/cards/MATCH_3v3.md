# Match card: the 3 on 3 (ch 4 to 6)

Canon result: Hinata's side wins 25-23, 25-21 [wiki: A Coward's Anxiety]. Book: 23-25, 21-25 (Nagi's side first). No change in the rewrite; ch 4 to 6 are LIGHT and no fix touches a score.

## Sides and serving orders
- **Nagi's side:** Tsukishima, Yamaguchi, Nagi (Nagi plays in Daichi's spot; Yamaguchi sets, never having set before). Tsukishima serves first in set 1.
- **Hinata's side:** Kageyama, Hinata, Tanaka. Kageyama serves first in set 2.
- Three a side, rally scoring, to 25. No libero.

## Score path, set 1 (ch 4 to 5)
0-1 Tanaka down the line; Kageyama serves at Nagi to 0-5; 1-5 side-out; Yamaguchi serves 2-5; 2-6 Tsukishima's first block on Hinata; 6-7 the second; 7-7 (Yamaguchi chases a stray ball, B19); 9-7 the third block; Hinata's side takes three to 10-10 (Tanaka's); ... 20-16 the first freak quick (the eye fires, Nagi freezes, 20-17); 21-17 the ball in Hinata's face; Nagi serves 21-17 and 22-17 (22-18); Tanaka serves 22-18 to 22-20; Nagi's low line 23-20; Tsukishima serves 23-20 (the cut-across: the eye, the dig, Yamaguchi's free ball, Hinata 23-21); Kageyama serves 23-21 to 23-25 (set point, Tanaka down the line).
- Log: logs/ch04_05_3v3_set1.log (copy of audit/logs/MAT1_ch04_05_3on3_set1.log with B19). Result: 1 order of the unknown rallies fits every check; no errors.

## Score path, set 2 (ch 6, from the page)
Kageyama serves first; 3-6; 8-10, then 9-10, 10-10 off Yamaguchi's sets; Hinata's side three in a row to 10-13; Tsukishima's stuff 11-13; Tsukishima serves 11-14; 11-15, 12-15; the stuff at 14-17; the dig at 16-19; 21-24 match point; Tanaka serves, 21-25.
- Logs: audit/logs/MAT1_ch06_3on3_set2_part1_first{Tsukishima,Yamaguchi,Nagi}.log and part2_B{Kageyama,Hinata,Tanaka}.log, all clean (the set was too long for one search; split at 12-15).
- Ch 6 count: all five of Nagi's points off Yamaguchi's sets (set 1 at 12-11, 14-14, 23-20; set 2 at 9-10, 10-10).

## Checks for the drafts
- Every rally touch by touch (MATCH_MECHANICS.md): no player touches twice in a row (B10 fixed the 2-6 rally); H-005's free ball.
- The eye: fires at 20-16 (freeze, two steps, ball lands well beyond him) and 23-20 (dig). Never fires in set 2, including match point, when he asks it (probability event, CORE).
