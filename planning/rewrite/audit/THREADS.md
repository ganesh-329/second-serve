# THREADS audit (prompt 03, category 7), ch 1 to 52

## Summary

Threads tracked: 40 (table in section 1). Findings: 8 (THR-01 to THR-08).

| Verdict | Count |
| --- | --- |
| Confirmed hole | 2 (THR-02, THR-05) |
| Unexplained (dropped with no plan) | 3 (THR-01, THR-03, THR-04) |
| Not a hole | 3 (THR-06, THR-07, THR-08) |

| Severity (holes and unexplained only) | Count |
| --- | --- |
| Major | 0 |
| Minor | 1 (THR-02) |
| Cosmetic | 4 (THR-01, THR-03, THR-04, THR-05) |

Top root causes:
1. Small Arc 1 promises made in dialogue ("Ask me again Wednesday", "It's on your tab", "We'll have sekihan tomorrow", Kageyama's exam help) that no later chapter and no Arc 4 file picks up.
2. The Arc 4 open-thread table copies a thread that the book already paid (THR-05).

Every big thread (three sets, the hand, the next bad ball, Ikkei, the magnet, the weight room, the reach page, Asahi's buns, Kenma's ears) is either paid in ch 1 to 52 or has a named Arc 4 chapter in planning/arc4/10_structure.md section 9. No object found in two places at once, and no count that changes without a reason (buns 3, puddings 4, milk carton, key, notebooks all check out).

Arc 4 plan refs: "10s" = planning/arc4/10_structure.md, "08" = planning/arc4/08_continuity.md. Both use the table row numbers.

## 1. Thread table

| Thread | Planted (ch, line) | Paid (ch, line) or OPEN | If open: Arc 4 plan or dropped |
| --- | --- | --- | --- |
| Gym key on the red string | ch 2, arc1.md:886 | Ritual through ch 37 (arc2.md:5592, arc3.md:9) | Closed |
| Shoes (size) | ch 1 ask | ch 6, arc1.md:2811 "28." | Closed |
| Golden Week bet: Mio's four cups vs his room | ch 1, arc1.md:369, arc1.md:373 | Replaced ch 10, arc1.md:4525 "I'm extending it." | Closed (see THR-06) |
| Summer bet, two then three puddings, "when you quit" | ch 10, arc1.md:4521 | Restated ch 23 arc2.md:923, ch 26 arc2.md:2585; rule ch 30 arc2.md:4353 | OPEN: 10s row 32, ch 60 |
| Tell-all bet, five puddings | ch 33, arc2.md:5538 | ch 46 arc3.md:3864 "Four puddings,"; bought ch 52 arc3.md:5628 | Paid; continues 10s row 31 |
| The red magnet | ch 1, arc1.md:381 | August ch 16 arc1.md:7048; January ch 52 arc3.md:5762 | OPEN by design: 10s row 33, ch 64, 70, 73, 74 |
| 40 yen | ch 12, arc1.md:5176 | ch 13 arc1.md:5598 "It's on your tab." | OPEN, dropped: THR-01 |
| Ukai: "Ask me again Wednesday" | ch 13, arc1.md:5772 | none | Dropped: THR-02 |
| Ukai's hill program (walk, land on two, sleep) | ch 13, arc1.md:5772 | Hill walks shown (ch 13 arc1.md:5536 "went up the hill") | Closed |
| Toss-and-catch, 20 in a row, then the jump serve | ch 10, arc1.md:4551 | Best shown "Eleven in a row" ch 13 arc1.md:5534; float path taken instead (ch 21) | OPEN: 10s ch 57 (10_structure.md:202, 20 tosses on a chalk X) |
| Sekihan "tomorrow" | ch 10, arc1.md:4499 | none | Dropped: THR-03 |
| Kageyama's exam-help offer | ch 11, arc1.md:5043 | none; ch 37 they ask Tsukishima (canon) | Dropped: THR-04 |
| Kiyoko tapes the finger | ch 11, arc1.md:4911 | One-scene object | Closed [unsure: later mentions not checked] |
| Asahi's meat buns | ch 12 arc1.md:5338; ch 15 arc1.md:6701; ch 16 arc1.md:6918 | ch 20 arc2.md:263 "That's three." | OPEN: 10s row 22, ch 54. Count checks: THR-07 |
| Shimada lessons | ch 15, arc1.md:6649 | ch 21 Sunday dock (arc2.md:413) | Closed; jump float 10s ch 57 |
| Oikawa's toss ask | ch 10, arc1.md:4353 | Answered at once, arc1.md:4371 "I'll show you my serve. From very, very close."; kept ch 26 arc2.md:2701 | Closed: THR-08 |
| Oikawa: "play all three sets" | ch 32, arc2.md:4990 | Notebook ch 35 arc2.md:6227; NAGI 2 ch 52 arc3.md:5844 | OPEN: 10s row 1, ch 67 to 69 |
| Iwaizumi: "I'll leave it there" | ch 32, arc2.md:4982 | none yet | OPEN: 10s row 2, ch 68 |
| Oikawa's gap tell | ch 29 arc2.md:3561, ch 32 arc2.md:4998 | Told to Ukai ch 33 arc2.md:5376 | OPEN: Oikawa finds it himself (DECISIONS.md Dec 17; 04_opponents.md), 10s ch 67 |
| Yamaguchi: "Next time. I'm going to get it in." | ch 31, arc2.md:4666 | none yet | OPEN: 10s row 28, ch 68 |
| Futakuchi: "Be ready for the rematch" | ch 23, arc2.md:1055 | Paid: round two win, ch 24 to 25 | Arc 4 row 29 lists it as unpaid: THR-05 |
| Kageyama: "I'll set you so many" | ch 27, arc2.md:3218 | Partly (ch 51 back-row run, per 08) | OPEN: 10s row 25, ch 58, 63, 69, 72 |
| Takeda's "something for later" | ch 28, arc2.md:3400 | ch 28 arc2.md:3518 "Part of it." (B17, e2f8d90) | Closed |
| Mio's "on purpose counts as quitting" | ch 30, arc2.md:4353 | none | OPEN: 10s row 32, ch 60 |
| Mom's same-day promise | ch 33 | Calls on camp nights (ch 41, 43, 46); ch 52 last night not checked [unsure] | OPEN as a rule: 08 row 39 |
| Suga's English, Wednesdays | ch 37, arc3.md:277 | Made daily ch 38, arc3.md:433 | OPEN: 10s row 27, ch 57 or 58 |
| Ikkei: "Bring him back after the camp" | ch 42, arc3.md:2222 | none | OPEN: 10s row 13, ch 62 |
| Dad's string exercise | ch 41, arc3.md:1650 (told, offstage) | none | Optional: 10s row 41, ch 62 |
| Ukai owes "You're a wing spiker" | ch 45, arc3.md:3491 | none | OPEN: 10s row 16, ch 53 |
| Tanaka: "If it comes to me" | ch 48, arc3.md:4313 | Paid in ch 48 (08 row 23) | Closed |
| Hinata: "The next bad one is yours." | ch 50, arc3.md:4957 | Restated ch 51 (08 row 3) | OPEN: 10s row 3, ch 54 and 55 |
| Daichi: "it's January" | ch 51, arc3.md:5129 | Magnet ch 52 arc3.md:5766 | OPEN: 10s row 19, ch 73, 74 |
| Bokuto: "Get bigger arms!" | ch 51, arc3.md:5279 | none | OPEN: 10s row 8, ch 53 to 74 |
| Asahi: "You want to be on that" | ch 52, arc3.md:5526 | none | OPEN: 10s row 20 |
| Kenma: "I'll watch your ears." | ch 52, arc3.md:5544 | none | OPEN: 10s rows 5 and 6 (ch 58 seed, Arc 5) |
| Hinata: "Matsumoto. Number 5." | ch 52, arc3.md:5580 | none, by design | 10s row 4: not used in Arc 4 |
| Weight room: "Monday. Seven in the morning." | ch 52, arc3.md:5640 | none | OPEN: 10s row 17, ch 53 |
| Reach page and garage chalk | ch 52, arc3.md:5788 | none | OPEN: 10s row 36 |
| NAGI 2 notebook | ch 52, arc3.md:5804 | Old one full, arc3.md:5792 | OPEN: 10s last row |
| Akaashi: "At 8-10. The line." | ch 51 (08 row 9) | none | Arc 5 by plan (10s row 9) |

## 2. Findings

| ID | Ch (WN) | Evidence | What breaks | Verdict | Root cause | Severity | Fix idea (touches) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| THR-01 | 12, 13 (WN 023 to 025); 52 (WN 099) | arc1.md:5506 "He'd pay it on Monday."; arc1.md:5598 "It's on your tab." | A named debt to Ukai, the man Nagi buys from in ch 52, is never mentioned again. No Arc 4 file has it | Unexplained | Dialogue promise with no owner in later plans | Cosmetic | Ch 52 at the Sakanoshita counter: Nagi puts down 40 yen with the puddings; Ukai pushes it back, "Tab." (ch 52, WN 099). Or leave and add to 10s section 9 |
| THR-02 | 13 (WN 026) | arc1.md:5772 "That's what you get till I've seen you play. Ask me again Wednesday." | Ukai sets a date; Nagi is the kind to ask; nothing happens on any Wednesday after. The ch 13 Continuity note itself says later chapters must show it | Confirmed hole | Continuity note's to-do never done | Minor | Cut "Ask me again Wednesday." (one line, ch 13, WN 026), or add one line in ch 16 or 17 where Ukai adds the next step |
| THR-03 | 10 (WN 020) | arc1.md:4499 "We'll have sekihan tomorrow," | Mom promises a celebration meal for the next day; ch 11 has no dinner with it | Unexplained | Small domestic plant | Cosmetic | One clause in ch 11's home beat, or let it go (ch 11, WN 021 or 022) |
| THR-04 | 11 (WN 022); 37 (WN 066) | arc1.md:5043 "Before the exams. If you want somebody to go through the questions with you."; arc3.md:167 "Hinata got there one step ahead. He stopped in front of Tsukishima and bowed" | Nagi offers Kageyama exam help; when exams come, Kageyama goes to Tsukishima (canon) and nobody remembers the offer | Unexplained | Canon beat kept, fic offer not reconciled | Cosmetic | In ch 37 Nagi is on Classical with Suga, so one line: Kageyama glances at Nagi, Nagi lifts his Classical book, Kageyama goes to Tsukishima (ch 37) |
| THR-05 | 23 (WN 038); plan | arc2.md:1055 "See you in round two. Be ready for the rematch, okay?" | The rematch is round two, and Karasuno wins it in ch 24 to 25. 08 row 29 calls it "Unpaid" and 10s row 29 pays it in ch 59. The Arc 4 practice match then answers a line that is already spent | Confirmed hole (plan) | Plan table copied the handoff without checking ch 25 | Cosmetic | Give Futakuchi a new line after the ch 25 loss, or retitle 10s row 29 as a new Date Tech beat (planning/arc4/08_continuity.md row 29, 10_structure.md row 29) |
| THR-06 | 1, 10, 23, 26 (WN 003, 020, 038, 046) | arc1.md:373 "And if you quit, I get your room."; arc2.md:2585 "It's still three puddings. When you quit." | The stake moves from his room to puddings, and the summer date becomes "when you quit" | Not a hole | Mio rewrites her own bet on the page, and Mom says so (arc2.md:2583 "That's not how bets work, Mio,") | none | none |
| THR-07 | 12 to 20 (WN 023 to 036) | arc1.md:6918 "So Asahi still owed him a meat bun."; arc2.md:263 "That's three." | Bun count | Not a hole | Two buns, one onigiri back, a third bun: three given. Counts agree | none | none |
| THR-08 | 10 (WN 020); 26 (WN 046) | arc1.md:4353 "Please teach me your toss," | Toss ask with no Arc 4 payoff? | Not a hole | Oikawa answers at once with a tease (arc1.md:4371), and ch 26 keeps it (arc2.md:2701 "Today's from very close, Kiyose-kun."). The toss itself goes to Shimada in 10s ch 57 | none | none |

## 3. Details

1. THR-02. Of the four dropped Arc 1 threads, this is the only one whose own Continuity block (arc1.md:5963) says a later chapter must show it, so it reads as an unfinished to-do rather than a choice.
2. THR-05. The plan's ch 59 practice match can stay; only its stated reason changes.
3. Magnet meaning. In ch 16 the magnet marks the summer bet's date (arc1.md:7048 "To August."). In ch 52 it moves to "January" before August is out, so the summer date passes with no word on who won. The book makes the magnet the team's next goal instead, which reads well. Listed as Preference.

## Preference

- The summer bet's date (ch 10) passes in ch 52 with no line on it. One word from Mio when she moves the magnet ("Summer doesn't count. It's January now.") would close it. Taste call.
- THR-03 and THR-04 can also simply be left as texture.
