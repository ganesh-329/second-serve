# Dec 17 line notes (prompt 02, Part B): done

One line per note: where, what changed, the commit. Book branch commits are on `claude/ecstatic-sagan-930qnw`; the Webnovel copy of all of them is one commit on `duet/webnovel`, 0feba48. Why each choice was made is in DECISIONS.md, "Prompt 02".

- **B1** ch 2 (arc1.md): the ball lands about a meter past the end line and hits the back wall; the "It was about a meter out." line is gone. 506ae24
- **B2** ch 2 and ch 3 (arc1.md): Nagi asks Tanaka to watch his wrist ("Will you watch my arm?"), since his head knows the shot and his arm doesn't; ch 3's lesson is Tanaka's idea, and Nagi asks how it feels from inside Tanaka's arm. 506ae24, 9d116f3
- **B3** ch 2 and ch 3 (arc1.md): "the second years" is "the upperclassmen" in Kageyama's request and Nagi's retelling. 506ae24, 9d116f3
- **B4** ch 3 (arc1.md): Tsukishima scene with no height numbers; their eyes are level, Nagi asks about the middle's job, Tsukishima: "Since I was twelve." 9d116f3
- **B5** ch 4 (arc1.md): the cake is bought Thursday evening at the bakery by the station near home, kept in the fridge (Mio: "he's bribing people"), given Friday at seven. 3c3231f
- **B6** ch 4 (arc1.md): no caretaker; Tanaka stays with the key facing the wall, then switches off the lights: "I didn't see any of that." 3c3231f
- **B7** ch 4 (arc1.md): Dad found the rules on Tuesday. 3c3231f
- **B8, B9** ch 4 (arc1.md): the timing paragraph in plain words (Satoshi dropped low and jumped 86 cm; Nagi's legs leave sooner, so he reaches the top before the ball). 3c3231f
- **B10** ch 4 (arc1.md): Tanaka digs, Kageyama sets. 3c3231f
- **B11** ch 4 (arc1.md): Tanaka looks at Nagi and starts to grin; the roar stays. 3c3231f
- **B12** ch 4 (arc1.md): "I went too early." / "You go early on *everything*." in place of the repeated "teach me". 3c3231f
- **B13** ch 2, ch 3 and ch 4 (arc1.md): the counts go ("rewound more rallies than he could count" in ch 4, none in ch 3's lesson, "for years" in ch 2); "maybe 50,000 times" in ch 2 stays as the one hedged count, and the generic drill line "you did it 1,000 times" stays. 506ae24, 9d116f3, 3c3231f
- **B14** ch 5 (arc1.md) and its knock-ons (ch 19 note, ch 35 reference list, bible rule 3 and ch 5 row, Arc 4 plan 06 and 08, handofff): the "Observation Haki" thought is cut; the name now comes only from Mio in ch 52. 10f19f0, fb552e2, 575f705
- **B15** ch 30 (arc2.md): Mio sees Nagi shouting and can't hear a word over the drums. c409a44
- **B16** ch 32 (arc2.md): the sink is concern only (melon soda for his eyes, the squint, the knee brace at the centre); no trade, Nagi keeps the gap tell. Knock-ons: ch 33 Ukai scene (short irritation, three fingers, "A melon soda.", keep it for October), ch 35 line, ch 38 "You go still" (Ennoshita is now the first to see it), bible rows, Arc 4 plan 04, 05 and 10, handofff. 7e11b07, 848e4a3, fb552e2, 276e20b, 575f705
- **B17** ch 28 and ch 29 note (arc2.md): Ukai's four reasons at 17-20, Takeda-sensei's "something for later" paid ("Part of it."), the end blocker's hand paid; no score, server or rotation changed. Bible ch 29 row. e2f8d90, 575f705
- **B18** ch 45 (arc3.md): one Ukai paragraph on why the passer call was right in May, "June and July he'd like back", and one line of first-year doubt. a6f7559
- **B19** ch 4 (arc1.md) and the set 1 log: "At 7-7" and "at 9-7"; rotation.py rerun on all of set 1 is clean (TOOL_TEST.md section 4). 3c3231f
- **B20** bible Arc 4 table and the Arc 4 plan (01, 03, 04, 09, 10): the Shiratorizawa final is c 150 to 189 with set 3 at 20-25 per the wiki; the fic's 21-25 stays and is marked deliberate. 575f705

## Follow-ups (Ganesh's answers to prompt 02's six questions, Dec 17, 1:27 PM IST)

Book commits on `claude/ecstatic-sagan-930qnw`; the Webnovel copy is one commit on `duet/webnovel`, 0392b17.

- **F1** WN 058 and 059: the cut moved to "He reached out and pinched the wings flat against the paper." WN 058 "Tall-kun" is now 1,471 words, and WN 059 is now "Off the page" (1,475 words), named for its new first scene, where Mio sees the fly's wings come up off the page. Map rewritten. 0392b17
- **F2** ch 4 (arc1.md): after Tsukishima's ten minutes, Yamaguchi: "Tsukki ate it at lunch," "The cake. All of it. He called it bribery the whole time." Nagi: "It was." Continuity updated. 15090e5
- **F3** ch 41 (arc3.md; the questions called it ch 47): "He'd spent eight years fast-forwarding past it." for "10,000 times". Continuity updated. 38cd577
- **F4** bible (Nagi's growth): no chapter change. The line now says the family tracks his growth on the door frame and nobody at the club keeps those marks, and a teammate asking "How tall are you?" (Hinata ch 1, Noya ch 13, the ch 4 Tsukishima scene) stays natural. a763fbc
- **F5** "teach me": Noya's ask stays (Satoshi was never a libero). Ch 15 (arc1.md): Shimada's pitch is now "...and in exchange, I'd like to stand next to you while you serve, and ask about every ball, and copy the..." 6ab0046. Ch 10 (arc1.md): Nagi asks Oikawa "Please teach me your toss. For the jump serve. I'll pay.", set up in set 3 with "Satoshi's own had drifted left, or come down short, and his feet had chased it on every jump serve he ever hit."; the notebook says "asked to learn his toss"; Continuity and handofff updated. 625d28b, a763fbc
- **F6** project file CORE_SHO_AND_EYE.md: Sho is now Nagi, with a dated note at the top; the file name stays so old links work. (Project files, not the repo.)
- **Arc 4** the gap tell: Ganesh's call is that option (b) stands (Oikawa finds the tell on his own Inter-High tape and turns it into bait). Logged in DECISIONS.md.
