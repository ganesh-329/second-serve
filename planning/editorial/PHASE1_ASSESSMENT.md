# Phase 1: editorial assessment, Second Serve chapters 1 to 13

> **Overridden in part (Ganesh, Dec 4): THE EYE IS GROUNDED, the hard rule in `NEW_CHAT_PROMPT.md`.** Any ghost, pale shape, afterimage, points of light, skeleton or glowing limb in this file is retired: read it as Sho sensing the move a blink early, with nothing seen.

> **Overridden in part (Ganesh, Nov 22 and Dec 10).** Status cards, stat letters and named power stages ("Full awakening", "Lv1" to "Lv4", "Field map Lv1", "Predictive map") are retired: growth shows through training numbers, match play and coach feedback. Sho changes canon only slightly, and canon reads stay with their owners (Seijoh, Inter-High: Hinata shouts the quick calls, Oikawa decodes them himself, Suga's hand signals are the fix). Karasuno reach the Spring High final in Sho's 1st year and lose it; later years are in `planning/future/LONG_TERM_DIRECTION.md`. The wiki dump in the repo now works, so notes here saying the wiki was blocked or a fact is unconfirmed are stale. Where this file disagrees, the story bible and `NEW_CHAT_PROMPT.md` win.


Nov 23, 2026. Report only: nothing in `arc1.md` has been changed. Phase 2 does not start until you approve the chapter map in part C and answer the decisions in part E.

**Version 2.** The first draft was rejected by the checker (wrong counts, a self-contradiction, and four proposals that conflicted with the Continuity ledger or the binding constraints). This version fixes those; what changed is listed under "Checker notes" at the end.

**How this was made, and its limit.** I read chapters 1 to 6 in full this session. I rebuilt chapters 7 to 13 myself on Nov 22, so my read of those is the least independent. For them I used measurements (`planning/editorial/tools/patterns.py`, scene counts, phrase counts across all 13 chapters), re-read the passages quoted below, and had a separate checker agent read all of 7 to 13 fresh. Every count in this document was reproduced against the files; where I could not reproduce one, it is not here.

**Merged Dec 4.** A second session did an independent fresh read of ch 7 to 13 on the same day. Its findings are kept in full in the last section. Where it and this version disagree, both views are shown and the call is yours (E8).

---

## A. Overall diagnosis

### What is working

- **The quiet family scenes are the best writing in the arc.** Mom pressing rice at 4:40 and answering "Salmon, then. You hate umeboshi." (ch 3); Dad reading the rules off his phone until Mom says "Eat" (ch 4); Dad's tape measure and the lines down the door frame (ch 2); Mio dropping the frozen edamame on his arm, "It's for the bet... If you get hurt and quit, it doesn't count. I want to beat you fair." (ch 3). They are plain, specific, funny and tender without announcing it. This is the voice to recover everywhere else.
- **The canon comedy lands because it is staged, not narrated:** the wig and Tanaka's "Technically" (ch 2), Takeda's "chemical reaction" speech ending in "That was too poetic" (ch 9, which is also the place Takeda is at his most himself), Hinata and Kageyama pounding on the door.
- **The first eye firing (ch 5)** is the most controlled prose in the arc: the gym going quiet "as if somebody had pulled the plug on a speaker", Hinata as a skeleton of points of light. Short, concrete, unexplained.
- **The physical-progress thread (ch 10 to 13)** works because nobody comments on it: toss count 6, 9, 11; *shu* held 3, 5, 6 balls; the invisible chair; Ukai's tape reach test; "Your legs are a kid's who sat in a chair for 3 years." (ch 12).
- **Small exchanges that are exactly right:** Noya's "Did he eat it?" / "He eats when he's sad." (ch 11); Hinata's "I'm glad you didn't get in... I'd have nobody to set me." (ch 10); Kageyama's "...I watched." (ch 9); Sho's "It was your set, senpai." (ch 12); Daichi beating Sho to the spread in ch 9, which is already a check on Sho's competence.

### What feels artificial, ranked by how much it matters

1. **The narrator keeps stopping the scene to explain it.** The commonest form is the Satoshi aside: "Satoshi had/half/used/would..." appears **39 times**, and the formula "for 9 years" another **19** (6 of them in ch 1). Some carry real weight (the 3:14 clock, the knee, the 22-22 memory in ch 10). Many are analysis delivered as backstory: "Satoshi had seen it on tape in young defenders: a boy who'd been lucky once and spent the rest of the match waiting to be lucky again." (ch 5); "Satoshi had known pros like that, the ones who worked out to the gram what they needed to spend." (ch 8). Several state the parallel outright, which is against your own rule: "Satoshi's knee had gone at 20. It had gone because a 20-year-old ace who thought he couldn't break trained through 3 months of a sore knee and told nobody, and did everything twice as hard and nothing twice as smart." (ch 6); in ch 8, "*He watches like I do*" arrives straight after "Satoshi had looked at people like that for 9 years, through a monitor", and "Satoshi used to have that. *I'm having that again,* he thought." comes right after the hidden hitting hand. A caution for Phase 2: some of these also carry lines the ledger needs (ch 6's "3 months... told nobody" is what ch 27 later calls back; the ch 7, 8, 9 and 11 ace lines sit inside asides). So the fix is the delivery, not deleting the facts.
2. **Similes and "as if" on every gesture.** About **80** "as if/as though" and **116** "the way" (29 of those are the idiom "all the way up/down", so about 87 are similes) in 55,895 words. Ch 3 has 12 "as if it/he/somebody" constructions alone: "as if he'd lent somebody his bike and they'd ridden it better than him on the 1st try and he hadn't decided yet how he felt about it"; "took it, carefully, as if it might go off"; "as if somebody had just gone out of it". The same flat-delivery simile recurs ("said it the way he'd say the time", twice in ch 7, for Daichi and Kageyama, and twice in ch 1). In ch 9 the one image "as if somebody had hung it there on a thread" is used 3 times, and again in ch 10. Individually most are fine; together they put the author's hand in nearly every reaction, which is the "deliberately inserted detail" you described.
3. **Reaction choreography between lines of dialogue.** "Looked at / up / across / back..." runs about **7 per 1,000 words** (386 times). The same stage business repeats across characters:
   - Group stacks: "Daichi looked at the cart. Sugawara looked at the ball in his hands. Nishinoya kept looking at the wall with his jaw set. Tanaka opened his mouth and shut it." (ch 11); "Tanaka looked at him. He looked at Daichi, at Sugawara, at the girl with the clipboard, who was writing, and back at Sho. His mouth moved." (ch 2).
   - One beat shared by everyone: "looked at him a bit/beat longer" appears **9 times**, given to the server (ch 1), Mom (ch 1), Sugawara (ch 2, ch 3), Daichi (ch 3, ch 6), Kageyama (ch 10), Tanaka and Tsukishima (ch 13).
   - Mouth and face tells: "opened his mouth and shut it" (8 times in that form, about 20 mouth-opening gestures in all), "pushed his glasses up" (9), "ears went red/pink" (12, spread across Tanaka, Kageyama, Hinata, Yamaguchi and Noya, so it stops being any one person's tell).
   - "Hands" (6.4 per 1,000) is a signal, not a verdict: the count includes blocking hands, setting hands and "Warm up your hands", and Sugawara's hands holding at the top is the hook of ch 13 and part of the hand motif you said never to explain. Judge each case; do not thin by count.
4. **Everyone is a little too articulate at the emotional moments.** The comic and plain lines are in voice; the sincere ones drift into writing: Suga to Kageyama in ch 4 ("You're cutting off the only things he has."), Kageyama's reply ("I'm jealous of you... So it's my job. As the setter. To use them."), Sho to Tanaka in ch 13 ("That we think he's going to break." [then, after a line of narration] "That we're all being careful with him."), and in ch 1 "Is it bad?" "No. It's good. Everything's good." The ch 1 exchange is a good moment (a boy who can't say how he is); the problem there is the rice digression around it, not the line. Several of these are canon beats, so the fix is shorter and rougher, not cut.
5. **One verbal habit is carrying a lot of the arc.** Dad's "Mm." is a signature: 11 uses (ch 1 ×4, ch 2, ch 4 ×3, ch 6 ×3). Ennoshita says it **10 times** (ch 7 ×2, ch 8 ×3, ch 9 ×4, ch 13), Daichi twice, Suga once. Dad is absent from ch 7 to 13, so this is not a collision on the page; it is Ennoshita's whole voice resting on one syllable, with 4 of them in the ch 9 bus scene.
6. **Scene endings and chapter endings.** Nearly every scene in ch 7 to 9 ends on a button line ("Sho turned round to face the net." "...said it to himself twice." "Deal."). Chapters end on a quiet closing image: "...and every window was dark" (ch 11); "...as if it were hanging there on a thread, waiting for somebody to come and get it." (ch 9); "...the streetlight through the curtain caught the white letters across its back." (ch 6); "He lay there and counted Hinata's run-up steps until he fell asleep." (ch 3); "Tomorrow, Kageyama was going to ask for his match." (ch 2). The notebook closes ch 6, 9 and 10 and sits mid-chapter in 11 and 12.
7. **Repeated phrasing across chapters.** One rally sentence recurs at least 6 times: Sho hits the blocker's turned-in outside hand, off the fingertips, out past the antenna (ch 7, ch 8 ×2, ch 9, ch 13 ×2). It is a real tactic, so the repetition is in the telling, not the idea.

### Structure and pace

- **Scene count is high for the length.** Chapters of 3,400 to 5,500 words hold **8 to 13 scenes** (ch 4: 13; ch 2 and ch 3: 11 each; ch 7: 12; ch 8, 9: 11), about 400 words a scene, so the reading experience is a run of short vignettes that each need an entrance and a closing beat. By a rough count (dialogue fragments included) the average sentence is about 9 words, and about a third of all paragraphs are 7 words or fewer.
- **The same morning opens ch 10, 11 and 12:** 4:15, legs, porch light, toss count on the hand. That is a good thread, and the wording is what repeats. Each time it also does a job (ch 10 sets the baseline of 6 of 20 that Mio reads; ch 11's 9 is what Mio reads again; ch 12's coins set up "I owe it to somebody" and the 40 yen), so it should be shortened, not removed.
- **Where momentum is lost:** (a) ch 7 to 9, 13,900 words for one practice match, with a bench conversation, a bus, a home scene and a notebook gathered around the three sets; (b) about a third of ch 11 is transitions between the Thursday practice, the shop, the walk, home and Friday (though the walk with Tanaka, the landing and Suga's story are the chapter's core); (c) the Monday of ch 12, nine scenes of 160 to 650 words before the match; (d) ch 4's middle, a score-by-score run (15-14, 16-14, 17-14...).
- **Ch 7 to 13 were lengthened on Nov 22 under the old rule.** Worth re-judging: ch 13's "Are you being mean to Asahi-san?" beat (it leads into "I want to see him hit 1." and Tanaka's "KEEP ASKING FOR THE BALL!", so trim the question, not the run); ch 12's Ukai-explains-the-quick scene (voiced exposition, in character, but still exposition); ch 8's Hinata "So now you know!" speech (it says the decoy mirror aloud, which is a better reason to roughen it than its length).
- **Joins between chapters.** Ch 11 to 12 (Friday night, then Sunday rest and Monday) is a clean change of day. Ch 12 ends on Ukai's pencil stopping on the Karasuno side and ch 13 opens on the lineup being decided; that join is a small artificial hook, with its payoff (Yamaguchi crossed off) sitting at the top of the next chapter. See the optional move in part C.

### Sho's competence

Mostly in balance: his body fails on the page (shallow jump, 1-foot landings, fingertips only to the tape, legs gone by 8-7), and he is beaten openly in ch 7 set 1 and by Daichi in ch 9. The risk is the run of right reads: he calls Tanaka's cross three times in ch 4, digs Iwaizumi on a read in ch 8, calls Asahi's tip in ch 13. (The Kindaichi drift in ch 8 is Ennoshita's read, not Sho's.) Rally results and scores are protected, so Phase 2 should not make a read wrong; it can only give a read less commentary.

### Data (planning/editorial/tools/patterns.py, per 1,000 words)

| Habit | Arc average | Highest |
| --- | --- | --- |
| "looked at/up/across..." | 6.9 (386 uses) | ch 12 (10.2), ch 11 (9.6) |
| "hands" (signal only) | 6.4 | ch 13 (9.4), ch 8 (8.8) |
| "as if/as though" | 1.4 (about 80 uses) | ch 3 (2.7), ch 5 and ch 13 (1.8) |
| "the way" (29 of 116 are "all the way") | 2.1 | ch 8 (3.8), ch 12 (3.2), ch 1 (2.9) |
| "Mm." as dialogue | 0.4 (24 uses) | ch 6 (1.1), ch 9 (0.9) |
| Average sentence (rough, dialogue fragments included) | about 9 words | |
| Paragraphs of 7 words or fewer (dialogue included) | about 35% | ch 1 (40%), ch 4 (39%) |

---

## B. Chapter by chapter

Treatment key: **light** (about 3 to 5% off), **moderate** (about 6 to 10%). Expected sizes are expectations from the candidate trims named, not quotas. "Protected" means the passage should not be touched in Phase 2 beyond a line edit.

### Ch 1: Ball to the face (5,575 words, 8 scenes)
- **Purpose:** Sho's two lives meet; the family and the bet give him a reason to stay.
- **Works:** the "keep walking" opening and the flyer in the bin; the memory sequence; the waking ("He'd died. He'd died, and here was a cloud."); "Since today."; the bet and the magnet; Dad's "Mm"; wall passes with the thighs shaking; Mio's "So weird."
- **Prolonged or artificial:** "Sugawara... had a way of looking that took its time" and "His eyes went to the ball on Sho's knee, and to Sho's hand on top of it, and away again"; Hinata's long Yukigaoka monologue; the bet scene's padding ("She thought about it. She thought about it hard. He could see her doing it."); the rice digression ("His mother bought it from the same shop every time..."); the mirror paragraph ("the way Satoshi looked at tape"); the closing "A team had 1 of those."; 6 "for 9 years".
- **Protected:** every Continuity item (bet wording, magnet on Golden Week, tissues, "Itadakimasu", "Mm" and "Saturday", the left hand on the left knee, *Ace* on the form); "Is it bad?" / "Everything's good."
- **Treatment:** moderate, about 5,050 (-9%).
- **Split:** no change. One day with one arc: the day he picks volleyball. See the optional split in part C.

### Ch 2: The wig (4,611, 11 scenes)
- **Purpose:** Sho gets onto a court and is bad at it; "ace" is claimed aloud; the team's dynamics are set; Dad's measure ends the day.
- **Works:** the form read aloud and Tanaka's "Technically"; the vending-machine exchange ("Not yet."); the wig; the 11th ball; Dad's door-frame lines.
- **Prolonged or artificial:** reaction stacks ("He looked at Daichi, at Sugawara, at the girl with the clipboard..."); behind the gym Hinata's jump is described a second time ("There it was again. The jump...") after ch 1; the Suga-feeding scene explains itself ("Sho had a lot to say about it, from the older life"); 11 scenes in a day.
- **Protected:** the key on the red string, "2 meat buns", "In a past life", 2nd to last in the laps, "That's throwing, Kiyose. Setting's harder.", *182. Apr.*
- **Treatment:** moderate, about 4,350 (-6%).
- **Split:** no. One day, one arc.

### Ch 3: Dawn reps (4,802, 11 scenes)
- **Purpose:** the dawn ritual; Sho's first three relationships (Tanaka's lesson, Suga's offer and Hinata's refusal, Kageyama's milk); Daichi sets the 3v3.
- **Works:** the best-calibrated chapter and the pace model. Mom and the onigiri; Tanaka unable to explain his wrist ("You just do that." / "That was kind of it."); the overheard vending-machine talk and the milk; Mio and the edamame.
- **Prolonged or artificial:** 12 "as if" in one chapter; "looked at" chains (Tanaka at the far court, the cart and Sho; Daichi at "the tops of the 2 heads"); Suga's "He held the look a bit longer than people usually do" (and Daichi's "a bit longer than he needed to" a page later); the narrator interpreting Tsukishima ("Sho could see him look at the smile and decide what it was for").
- **Protected:** all of it, especially the key, the cross-court lesson, "They come down where I can find them", Daichi's match.
- **Treatment:** light, about 4,600 (-4%).
- **Split:** no. One long day, one arc.

### Ch 4: The King (4,814, 13 scenes)
- **Purpose:** preparation (the shortcake bribe, Yamaguchi learning to set, Dad's rules) and set 1 of the 3v3 up to Hinata's run.
- **Works:** the match told rally by rally with a human centre; "You're the hole." / "So hide me."; Yamaguchi's "Don't tell Tsukki we stayed."; Kageyama's stopped yell echoing the King story.
- **Prolonged or artificial:** the middle runs score by score ("At 15-14... At 16-14... The accident happened at 17-14"); Suga's and Kageyama's speeches are the most written dialogue in the arc; "Sho, in the corner, felt that 1 land somewhere under his ribs"; the Satoshi-setter paragraph beside Suga's smile.
- **Protected:** servers and scores (Continuity), "Don't do that again.", "I'll try my hardest to make you lose.", the King-story wording that ch 7 and 8 rely on.
- **Treatment:** moderate, about 4,480 (-7%). Compress the stretch between the first tool and the accident to the points that matter; roughen the two speeches.
- **Split:** considered (preparation on Thursday and Friday, the match on Saturday) and not recommended: the preparation half is about 1,800 words, and the ending hands straight to ch 5.

### Ch 5: Eyes closed (3,345, 7 scenes)
- **Purpose:** the eye's first firings and what they cost; Sho learns to "play the ball you can see".
- **Works:** the quiet; the skeleton of lights; the dig; the 3 minutes of flat depth and Tsukishima covering the corner; the towel scene.
- **Prolonged or artificial:** the narrator lecturing ("Every coach Satoshi ever had had said the same thing..."; the young-defenders paragraph); the lesson stated twice (the feet at 22-18, then "*Stop it,* he told himself. *Play the ball you can see.*").
- **Protected:** all firings, costs, servers and scores; "Observation Haki" as a thought only; "You moved before he hit it."
- **Treatment:** light, about 3,250 (-3%).
- **Split:** no. One match movement.

### Ch 6: Jackets (3,600, 10 scenes)
- **Purpose:** first loss; the team forms (jackets); the Seijoh news; the notebook as Sho's method; Dad's shoes; Mio's "Do they take it back if you quit?"
- **Works:** the handshake; Daichi's "How about you?" / "4. You're being generous."; Yamaguchi's "I'm just... there." / "You were good at mopping."; the shoe shop; Mio.
- **Prolonged or artificial:** it explains itself ("The true answer had a dead man in it..."; the jacket aside; the knee paragraph quoted above); the narration around the notebook re-explains the eye; the 10x10 exchange is a 150-word scene that sits better inside the previous one.
- **Protected:** the notebook entries themselves (Event 1, Event 2, Cost, Never fired, Pattern, Plan 1 to 5), "Of my enemies.", "That's 4. More than 2.", the alarm, and the fact that Satoshi trained through 3 months of pain and told nobody (ch 27 calls it back).
- **Treatment:** moderate, about 3,350 (-7%): the narration around the notebook, the jacket aside, the delivery of the knee fact (a memory image instead of a statement), the 10x10 fold.
- **Split:** no. The evening at home (Dad, Mio, the notebook) is a second movement but about 1,500 words and the notebook is the chapter's close.
- **Flag:** "Golden Week's in 2 weeks" in the prose, "3 weeks" in the Continuity block (see D).

### Ch 7: Blue castle (4,847, 12 scenes)
- **Purpose:** Sho gets the left wing and Daichi's reason; Seijoh set 1 shows what his body can't do yet; Ennoshita's gift.
- **Works:** the corner scene with Daichi; the 7-17 rally with the jumps counted; Tanaka's talk; Ennoshita and the loosened cap.
- **Prolonged or artificial:** 2,355 words pass before the first rally, through Sakanoshita, the corner, the bus, the corridor, the warm-up and Hinata's sinks report; scenes end on button lines; "said it the way he'd say the time" twice; Ennoshita's long-rally tip is a convenient-information speech.
- **Protected:** the Sakanoshita opening; the corner scene; "Go when it leaves my hands" / "Nobody knows who you are"; the 7-17 rally; the loosened cap. The sinks scene carries "I did say that" (from ch 4) and Kiyoko's "We're counting on you"; the warm-up carries the "number 4 doesn't hurry" plant and the 1-foot landing with "Both feet. Knees over toes."
- **Treatment:** moderate, about 4,550 (-6%): the bathroom and "Watch this" business in the warm-up, button lines, the doubled simile.
- **Split:** no. Ch 7 to 9 already break at set boundaries.

### Ch 8: Bottle cap (4,435, 11 scenes)
- **Purpose:** set 2: Sho learns to spend his legs; the team finds its shape; Oikawa arrives.
- **Works:** the bottle lifted 3 cm; Daichi's "Legs?" / "Pick your jumps."; Kageyama's "Can you go?" / "Run it. All the way. Like it's yours."; the cap returned.
- **Prolonged or artificial:** the explicit Satoshi parallels named in A; Hinata's "So now you know!... it's still yours!" (the decoy mirror said aloud); his huddle speech repeats the ch 7 bus ("I waited 3 years") and the chapter re-quotes the bus in italics; Tanaka's "That shot was mine" exchange; "Not even the ball. Your feet." (a negative-parallelism form, the only hard-rule hit I found in ch 7 to 13).
- **Protected:** the apology and Kindaichi's blank face; "You're coasting." / "...And?"; "Legs?"; Ennoshita's "I'd have had to warm up again" and "Stop thanking me"; Suga's feet line is also the plant for ch 9's left-foot read, so keep it and make it a joke instead of a clue.
- **Treatment:** moderate, about 4,170 (-6%).
- **Split:** no.

### Ch 9: Grand King (4,620, 11 scenes)
- **Purpose:** Oikawa's serve; Sho asks for it; Kageyama's wound; Ennoshita's reads; the first door check.
- **Works:** the gate and "...I watched."; the genkan step; Dad's libero question; Takeda's speech.
- **Prolonged or artificial:** the thread image used 3 times; the narrator's explanation of Daichi's spread ("Daichi had said it 2 seconds earlier, with no tape...") repeated in the notebook; the closing image; the Ennoshita "Mm." cluster.
- **Protected:** "...I watched."; "That 1's wrong"; "Last year I wasn't out there much"; the genkan step; Mio's "looking for a sock"; Dad's libero question; the bet extension; Daichi beating Sho to the spread; the notebook entries (see E).
- **Treatment:** light, about 4,450 (-4%). There is little safe material to remove here.
- **Split:** no.

### Ch 10: Guardian deity (4,079, 10 scenes)
- **Purpose:** Noya's return, *shu → don*, "thinking with your eyes", the Asahi seed, the physical baseline.
- **Works:** Noya's lessons; "I'm glad you didn't get in"; the 22-22 memory; the free popsicles.
- **Prolonged or artificial:** the guard bit (scene 8 of 10) lands as a set piece; Suga's held set is explained ("He'd have stopped the tape there and rewound it 3 times"); the morning opener's wording.
- **Protected:** toss 6 of 20; "a disaster in a well-informed way"; 25 serves, 6 up, "Better."; Noya at the door; the two notebook lines; the 22-22 memory.
- **Treatment:** light, about 3,920 (-4%).
- **Split:** no. One Wednesday.

### Ch 11: The ace who left (3,949, 10 scenes)
- **Purpose:** the Asahi thread begins (the landing); Ukai is discovered; Takeda says why.
- **Works:** the meat bun on the landing; Noya's "He eats when he's sad."; Takeda outside the shop; Ukai reading the sheet through the glass; the invisible chair.
- **Prolonged or artificial:** the group-reaction stack quoted above; transitions between the practice, the shop, the walk and home; "200 yen. The bun was 120 and the milk was 120." reads like an arithmetic slip (his coins are 200; the total is 240); Hinata's "Would you come back?" is convenient.
- **Protected:** the Thursday receive scene (it plants the invisible chair that pays off in ch 12 and 13, and the *shu* 3, 5, 6); the 40 yen; "The bad 1."; "I'm not the ace."; Kageyama's "that's the setter's fault too."; the two ledger ace lines.
- **Treatment:** light to moderate, about 3,750 (-5%): the group stack, the money line, some transition sentences.
- **Split:** no. Thursday to Friday, one thread.

### Ch 12: 40 yen (3,807, 9 scenes)
- **Purpose:** Ukai arrives; the legs program; the ace line; Suga's confession; Asahi walks in.
- **Works:** Kageyama at the name; "Put it away. It's on your tab."; the left foot; the reach test; "...When he's back."
- **Prolonged or artificial:** "looked" at 10.2 per 1,000; Ukai explaining the quick to Takeda is voiced exposition; scene sizes run from 164 to 650 words.
- **Protected:** the dawn scene (it plants "I owe it to somebody", which Tanaka reacts to when Ukai says "You owe me 40 yen"); the Yamaguchi scene (his hope, "Don't tell Tsukki I asked", which echoes ch 4 and pays off in ch 13); "Elbows." twice (a rule-of-two gag); "Guess wrong faster"; the tape marks; "It was your set, senpai."
- **Treatment:** light, about 3,650 (-4%).
- **Split:** no.
- **Flag:** "He'd done it all through Seijoh, on purpose, every ball" contradicts ch 7 (1-foot landings in the warm-up and at 4-9) and ch 8 (Ennoshita: "You didn't, in set 1.").
- **Second read adds:** trim the dawn scene but keep the *11*, the coins and Takeda's 6th visit; keep the Yamaguchi scene, tightened. It sizes ch 12 at moderate, about 3,550.

### Ch 13: Neighborhood (3,411, 10 scenes)
- **Purpose:** Sho against Asahi; Tanaka's unresolved argument; Noya's call.
- **Works:** the Noya duel ("...ME?! I taught you that!"); the shirt grab left open; the climax. All serve orders and scores through 7-7 and the climax rotation check out.
- **Prolonged or artificial:** "a beat longer" twice (in different scenes); Hinata's "mean to Asahi-san" question; Sho's reply to Tanaka is too articulate; "hands" at 9.4 per 1,000 includes real volleyball hands.
- **Protected:** both rotations, 7-7, "Because if I go easy, he'll know.", the late last step, Noya's save, "NOT TWICE!", "...Is that allowed?", "Kids these days.", "NICE RECEIVE, KIYOSE!"
- **Treatment:** light, about 3,240 (-5%).
- **Split:** no.

---

## C. Proposed chapter structure

No splits and no merges are recommended. The existing boundaries fall on real turning points (set breaks, day changes, a new person arriving). Most of the length problem is inside chapters.

| Ch | Title | Treatment | Now | Expected | Candidate trims |
| --- | --- | --- | --- | --- | --- |
| 1 | Ball to the face | moderate | 5,575 | about 5,050 | glance filler, Hinata's monologue, the bet padding, the rice and mirror passages |
| 2 | The wig | moderate | 4,611 | about 4,350 | the repeated jump, reaction stacks, the Suga-feed scene |
| 3 | Dawn reps | light | 4,802 | about 4,600 | "as if", look chains |
| 4 | The King | moderate | 4,814 | about 4,480 | the middle score run; roughen the two speeches |
| 5 | Eyes closed | light | 3,345 | about 3,250 | the lecturing asides |
| 6 | Jackets | moderate | 3,600 | about 3,350 | narration around the notebook, the jacket aside, the knee delivery, the 10x10 fold |
| 7 | Blue castle | moderate | 4,847 | about 4,550 | warm-up business, button lines; fold the sinks report into the warm-up; vary the doubled "the way he'd say the time" |
| 8 | Bottle cap | moderate | 4,435 | about 4,170 | Satoshi parallels, Hinata's "now you know", duplicate bus quote |
| 9 | Grand King | light | 4,620 | about 4,450 | the thread image, the narrated spread, the closing image; retell the 19-17 to 24-20 run so it stops copying the end of set 2 |
| 10 | Guardian deity | light | 4,079 | about 3,920 | the tape aside, opener wording; change the reused "set you give the ace when everything else has gone wrong" (ch 13 keeps it) |
| 11 | The ace who left | light to moderate | 3,949 | about 3,750 | the group stack, the money line, transitions; drop the last sentence after Ukai pockets the sheet |
| 12 | 40 yen | light | 3,807 | about 3,650 | look/hands density, small connective lines |
| 13 | Neighborhood | light | 3,411 | about 3,240 | the extra reaction beats, Sho's over-articulate reply |
| | **Total** | | **55,895** | **about 52,800 (-5.5%)** | |

The second read sized the same map at about 51,800 (-7.3%), mainly by making ch 9, 11 and 12 moderate and folding ch 11's Thursday receive. This version protects that receive scene (it plants the invisible chair) and keeps the lower estimate. See E8.

That is at the low end of your 5 to 10% orientation, and I think it should stay there: a large share of this material is protected by the Continuity ledger and by the family and training scenes you asked to keep. If a chapter turns out to have more safe material than listed, the checker will say so; if not, it stays closer to where it is.

**Cross-cutting, by judgement and never by search-and-replace:**
- Satoshi asides: cut the analytic ones; keep the memory images and the lines the ledger or an ace line needs; change the delivery of explicit parallels (see E).
- Break the "looked at him a bit longer" beat so it belongs to fewer people, and thin reaction stacks to the one gesture that means something.
- Make the emotional lines shorter and rougher (Suga, Kageyama, Sho to Tanaka).
- Vary scene endings; end where the last event ends when the last line is only a picture.
- The notebook entries themselves are Continuity-protected; only the narration around them is open to edit (see E).

**Optional structural move: the ch 12 to 13 join.** Move ch 13's opening (Ukai writing the lineup, crossing out Yamaguchi, "Do your best, Kiyose", Ennoshita's "Warm your hands up") to the end of ch 12 in place of the pencil beat. Ch 12 would then end on the decision it has been building to, and ch 13 would open on the alumni coming out of the club room. It removes a small artificial hook and puts Yamaguchi's hope and its answer in one chapter. About 350 words move; nothing changes. I would do it, but it is your call.

**The one optional split: ch 1 at "Home was 6 minutes. He ran it in 4."** By your own criteria it qualifies: a change of setting and two emotional movements (the awakening at the gym, then the family evening and the bet). The halves are about 3,080 and 2,490 words now (about 2,800 and 2,250 after trimming). Against: it is one day with one arc, the family dinner is where he commits, and ending ch 1 on "Tomorrow" would leave the bet to ch 2. I lean toward keeping it whole, but both are defensible, and you have already accepted renumbering as a cost.

---

## D. Continuity flags found while reading (not fixed; yours to decide)

1. **Ch 6, Golden Week.** The prose says "Golden Week's in 2 weeks"; the Continuity block says "3 weeks". The dates support 3: ch 6 is the Saturday of the first week (about Apr 11) and Golden Week starts about May 2, exactly 3 weeks. The prose is the error.
2. **Ch 12, "all through Seijoh... every ball."** Contradicts ch 7 (1-foot landings in the warm-up and at 4-9) and ch 8 ("You didn't, in set 1."). A minimal fix would be "all through set 2".
3. **Stale chapter numbers in Continuity blocks.** Ch 1 to 6 were revised on Nov 13, before the Nov 14 renumbering, and cite later chapters by their old numbers. Ch 1's block says "ch 13: 'a magnet on Golden Week. Since April.'" (that line is now in ch 15), "ch 23" (now ch 28), "ch 26" (now 31), "ch 27" (now 32), "ch 34" (now 39), "ch 44" and "ch 45" (now 49 and 50). Ch 9's block (my own) says "ch 13's magnet to August", which should be ch 15. This needs a mechanical pass against `planning/revision/CHAPTER_MAP.md`, and it changes Continuity text, so I want your OK.
4. **Continuity quotes that no longer match the prose.** Ch 9: "In set 1, mostly. Not so much after." (prose: "Less after."); ch 10's block quotes "Say it again." (cut in the Nov 22 rewrite). Most other mismatches are dialogue-tag splits or forward references, not errors.
5. **Ch 11, "200 yen. The bun was 120 and the milk was 120."** Reads as an arithmetic slip (the coins are 200; the total is 240).
6. **Ch 12 and 13 replaced two ledger lines** ("Forms are a manifesto" / "I'll be the opposite. Literally.") with plain ace lines (Nov 22). Recorded in ch 12's Continuity; flagged so Phase 2 does not restore them.

## E. Decisions needed from you

1. **Approve the chapter map in part C** (no splits), and say whether to do the optional ch 12 to 13 move and whether to split ch 1.
2. **Notebook policy.** The binding constraints say not to change notebook lines, and ch 9's page, ch 6's entries and ch 10's two lines are all cited by later chapters. My default: edit only the narration around the entries, never the entries. Tell me if you want the entries themselves shortened.
3. **Satoshi asides.** Your rule says never explain the parallels, but some asides carry lines the ledger and the ace lines need ("That. I want that back.", ch 6's "3 months... told nobody", ch 11's "A team had 1 of those."). My default: cut the analytic asides, keep memory images and ledger-bearing lines, and change the delivery of explicit parallels (ch 6's knee sentence, ch 8's "He watches like I do" run-up) without losing the facts.
4. **Ennoshita's "Mm."** Thin it to 3 or 4 uses and give him something of his own, or leave it? His quoted lines sit in the ch 7, 9 and 13 Continuity blocks, so this is a Continuity edit too.
5. **Style rule.** The standing ban on negative parallelisms stays, unless you say otherwise.
6. **Stale references.** May I correct the old chapter numbers in the Continuity blocks (flag 3)? It changes Continuity text but loses no fact.
7. **Approval mode.** Per-chapter (you say OK before a revised chapter goes into `arc1.md`) or batch.
8. **Second-read findings.** Accept the cross-chapter repeats it found (set 3 retold so it stops copying set 2, the reused lines, the "on tape" Satoshi tic, ch 11's last sentence), and answer its continuity flags 7 and 8 below (ch 9's Continuity quotes that aren't in the prose; Daichi's position at ch 9 match point). Where it and this version differ (ch 11's Thursday receive, the size of the cut), say which way.

---

## Checker notes (v1 rejected, v2 fixes)

The checker's verdict on version 1 was REJECT. What it found and what I did:

- **Wrong numbers, fixed:** "Mm." speakers (Dad 11, Ennoshita 10, Daichi 2, Suga 1; I had 7 and 6, and I verified the new numbers by listing every occurrence); the Suga/Daichi "longer look" attribution; "a beat longer" (9 across both phrasings, in separate scenes); "opened his mouth and shut it" (8 in that form, 20 mouth gestures); ch 12 scene sizes (164 to 650); a spliced ch 13 quote and a trimmed ch 8 quote; the ch 7 before-first-rally count stays at 2,355.
- **Self-contradiction, fixed:** Takeda's speech is now only under "works".
- **Golden Week, corrected:** the dates support 3 weeks, not "3 and a half".
- **Proposals withdrawn because they conflicted with the Continuity ledger or the binding constraints:** trimming the notebook page (now a decision, E2); removing ch 12's Yamaguchi scene and cutting its dawn scene (both are setups for ch 13 and for the 40-yen exchange); folding ch 11's receive scene and removing the 4:15 openers (they carry the invisible chair and the measured progress you asked me to keep); the blanket "Satoshi aside" cap (now a decision, E3).
- **Treatments re-sized:** from about -8% across eight chapters to what each chapter's safe trims actually support; the total is now about -5.5%.
- **Added:** the "for 9 years" formula, scene-ending buttons, the repeated tool sentence and the thread simile; a reason under every "no split"; the ch 12 to 13 join; the competence correction (Kindaichi's drift was Ennoshita's read); the stale-number, ch 12 landing and ch 9 quote flags; the "hands" caveat.
- **Not accepted as stated:** the checker suggested ch 12's Ukai-explains-the-quick is not a "works" item; I kept it as "works, but voiced exposition", since it is in Ukai's voice and in the Continuity block.
- **Not re-run.** The corrected version has not had a second independent checker pass. I verified the corrections myself against the files. If you want a second pass before approving, say so.

## Second read of ch 7 to 13 (Dec 4, separate session)

A fresh read, start to finish, with the Continuity blocks, by a session that didn't write these chapters. Short version: the draft's diagnosis holds, ch 7 to 13 are in better shape than ch 1 to 6 on dialogue, and the biggest new problem is repetition *between* chapters, which the per-chapter counts couldn't see.

### What holds up better than the draft said

- **The volleyball in ch 7 to 9 is the strongest in the arc.** The 7-17 rally with the jumps counted, the 9-7 read off Kindaichi's drift, the 16-15 dig, the 14-13 tool off Kindaichi's little finger: each one teaches Sho something his body then has to pay for. I checked the rotations and servers in set 3 of ch 9 and the whole pickup game in ch 13, and they hold.
- **Ch 13's dialogue mostly works.** Tanaka's "You don't know anything. You've been here 2 weeks." and "...Then block him harder. Damn it." are rough and in voice. Sho's "That we think he's going to break" is the one line that still reads written, and the draft was right to name it. Shorten it; don't cut the argument.
- **Ch 11's warm-up question ("Would you come back?") isn't a mouthpiece.** It's short, it's Hinata, and Sho's answer ("I'd want the next 1. Mostly so I could see what they did.") is character. Keep it.

### New problems the draft missed

1. **Set 3 copies the end of set 2.** Ch 8: Tanaka serves 2 deep into the corner and nets the 3rd; Tsukishima serves, "Hinata put the overpass down", then a tape ace, "and Tsukishima looked at it as if it had embarrassed him." Ch 9, 20 pages later: Tanaka serves 1 into the corner and 1 into the net; Tsukishima serves, "Hinata put the overpass down", a tape ace, and the same sentence word for word. The scores are on record (Continuity), but how the points are told can change. This is the clearest case in the arc of the prose running on a template.
2. **Lines reused across chapters.** "the kind of set you give the ace when everything else has gone wrong" appears in ch 10 (Suga's sets) and again in ch 13 (Uchizawa's set). Ch 13's use is the payoff of Tanaka's "The bad 1" in ch 11, so keep that one and change ch 10's. "A team had 1 of those" ends ch 1 and comes back in ch 11's Satoshi aside. "said it the way he'd say the time" is used for Daichi and for Kageyama 200 lines apart in ch 7. "Opened his mouth and shut it" turns up again in ch 8 and ch 10 (Tanaka both times).
3. **The Satoshi asides in ch 7 to 13 are mostly "on tape".** "Satoshi had watched tape of setters for 9 years" (ch 10), "Sho had watched a hitch like that on tape 1,000 times" (ch 13), "Satoshi had seen that serve on tape 1,000 times" (ch 9), "the way he'd watched hitters on tape for 9 years" (ch 8). By ch 13 it's a tic. The ones that carry weight here are the 22-22 memory (ch 10), the knee and *fine* (ch 8) and the left foot (ch 12).
4. **The ch 12 Yamaguchi scene shouldn't go.** The draft said ch 13 carries it. It doesn't: ch 13 opens with Ukai crossing Yamaguchi off, and that only lands because ch 12 showed him hoping ("Do you think he'll put us on?" / "Don't tell Tsukki I asked."). His "NICE RECEIVE, KIYOSE!" from the bench in ch 13 pays it off. Part C now keeps it, tightened.
5. **The ch 12 dawn scene carries more than connective tissue.** The toss count 11 (the progress thread), the coins clinking (sets up "It's on your tab") and Takeda's 6th visit are all in it. Trim it hard; don't cut it to 2 sentences.
6. **Your shirt example is in this arc.** Asahi's borrowed shirt is "too tight across his shoulders" (ch 12) and Ennoshita sees "Asahi in the too-tight shirt" (ch 13). Here it has a reason (it's Daichi's spare, handed over without a word, and it shows how big Asahi is next to everyone), so I'd keep it once, in ch 12, and let ch 13 say "the borrowed shirt" instead.
7. **Ch 11's last sentence is the closing image the brief warns about.** Ukai folding the sheet into his apron and staring at the same page is the real ending. "...and every window was dark" after it adds nothing.

### Continuity flags (new; not fixed, yours to decide)

7. **Ch 9's Continuity block quotes lines that aren't in the prose:** Sho's legs "like an old man coming down a staircase" (the prose has "It was a short walk home from school, and it had never been longer."); "Respect." after Daichi calls the spread (no such line); Ennoshita's "Not so much after" (the prose says "Less after."). The prose is probably the later version. Which wording is canon for later callbacks?
8. **Ch 9, match point: Daichi's position.** Karasuno receives with Tsukishima at P1 and Daichi at P2 (front right). The prose has Daichi sliding over "until he was covering almost half the back of the court". A front-row player can receive, but to cover that much of the back while staying in front of Tsukishima (P1) is a stretch on the overlap rule. Worth a look before Phase 2 touches that rally. Low confidence; I haven't checked canon's positions for this rally.
9. **Ch 7's Continuity block repeats a bullet sentence** ("You hit his set with your eyes shut. On Saturday." twice). Cosmetic.
10. **The ch 07 draft mentioned in older notes** (`planning/revision/drafts/ch07_draft.md`) isn't on this branch or on `main`. Nothing to restore; noting it so nobody goes looking.

### Effect on the chapter map

Still no splits and no merges. I looked again at ch 7 to 9 (13,900 words for one practice match) as the obvious candidate for a merge, and the set breaks are where Sho's day actually turns (set 1 he learns the hands, set 2 the legs, set 3 Oikawa), so they stay 3 chapters. The changes are inside chapters: ch 9's set-3 run-in, ch 12's Yamaguchi scene kept, and the cross-chapter repeats above. Part C is updated.
