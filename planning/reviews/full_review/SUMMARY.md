# Summary

Status (Dec 14): closed. Every finding is handled in TRACKER.md (358 applied, 8 changed, 2 skipped) and pushed on Dec 12. The counts below describe the review as written.

Full character and rules review of Second Serve, ch 1 to 52, made against claude/ecstatic-sagan-930qnw at b28d5c6 (book) and duet/webnovel at d79734a. Seven readers, a book-wide auditor, then four second-pass readers (caps, names, repeats, faded characters) and a merge.

## Totals

- Chapter findings (Part A): 203. High 2, Medium 81, Low 120.
- Rules findings (Part B): 165. High 14, Medium 66, Low 85.
- In all: 368, every one "open" in TRACKER.md. Seven pairs where two readers found the same line were combined into one fix each.
- Every Old was checked against the file it names: each appears exactly once, and no New has a dash.

## Patterns ranked by harm

1. **P19, Dec 12 decisions didn't reach the rule files and Arc 4 plans** (15 findings): the rule files every new chat and every checker reads still carry the old Sho-sets, eye and near-truth rules, so the next pass can put retired text back.
2. **P01, Tanaka's lines turned into all-caps bits** (25 findings): the loudest voice in the book flattens one of Karasuno's best characters; 90 caps lines, 19 changed and the rest kept.
3. **P03, Present but voiceless** (28 findings): eight canon regulars go silent for whole arcs while standing in the scene.
4. **P02, Capitals as the default loud voice** (25 findings): walls of capitals for Noya, Hinata, Bokuto and Lev; Noya shouts through rallies where canon has him quiet.
5. **P20, Quoted lines in plans become refrains** (2 findings): the plans quote lines, so chapters repeat them ("FACE LIES!" five times in ch 49); a cause of P01 and P12.
6. **P22, Continuity blocks record fixes the page doesn't have** (11 findings): blocks in ch 20 to 36 record fixes as done that the page doesn't have; other blocks (R105, R123, R158, R161) still protect retired text.
7. **P06, Sho wins every exchange** (5 findings): Sho wins nearly every exchange, which shrinks whoever he talks to.
8. **P07, Sho laughs after losing** (5 findings): the laugh after a loss runs about eighteen times in Arc 3 and stops meaning anything.
9. **P12, Beats copied word for word** (9 findings): whole beats and scenes repeat word for word.
10. **P08, Sho at the centre of other people's moments** (3 findings): other people's private moments and canon beats bend toward Sho.
11. **P10, Canon moments told in summary** (4 findings): canon characters' own moments reported in summary.
12. **P09, Takeda asks, Ukai explains** (4 findings): Takeda as a question machine for Ukai.
13. **P11, Tangled "and" chains** (24 findings): sentences a reader loses track of.
14. **P16, Names and honorifics that slip** (16 findings): name and honorific slips (Kuroo's "Shoyo" is High).
15. **P05, Retired bits still on the page** (4 findings): retired jokes still on the page in ch 20 and 23.
16. **P15, Tics as whole lines** (6 findings): tics used as whole lines.
17. **P13, Stock body reactions** (8 findings): the whole cast shares the same few reactions.
18. **P04, The bench second years as counters for Sho** (3 findings): second years used as Sho's scorekeepers.
19. **P21, Mixed chapter numberings in plans** (9 findings): plans mixing chapter numberings.
20. **P18, Opposing players left as labels** (2 findings): opponents left as labels.
21. **P14, "a little" on line after line** (8 findings): "a little" on line after line.
22. **P17, Oikawa's serve routine drifts** (9 findings): Oikawa's serve routine drifts.

## Top 20 findings

1. **R003:** NEW_CHAT_PROMPT.md: the first section a new chat reads still says run Phase 1, stop, and ch 15 is a Suga POV.
2. **R032:** Bible hard rules: the Dec 12 rules (Sho never sets, no near-truths) aren't in the master prompt every agent reads.
3. **R076:** Editorial-review skill: the checker has no item for Sho setting, subbing for Daichi or a near-truth, so such a chapter passes.
4. **R004:** NEW_CHAT_PROMPT.md Story rules: none of the four Dec 12 rules is there.
5. **R033:** Bible all-rounder table: still plans an emergency set and "a usable high set" for Sho in Arc 3.
6. **R039:** Bible doctrine copied by every later arc file: puts Sho back on the second ball.
7. **R052:** Arc 4 plan ch 58: Kageyama asks Sho to fix a back-row swing Sho never took (ch 51 changed).
8. **R056:** Arc 4 plan: the soul-climax image still uses the old version and is missing from design.md's leave-list.
9. **R019:** Bible voice sheet gives Tanaka only "Shouting, faces, over-celebrates"; the page follows it.
10. **R020:** Bible canon voices: Tanaka "yells" leads the brief the interactions agent gets.
11. **R037:** Bible Arc 3 outline quotes "FACE LIES!", so ch 49 uses it five times.
12. **V040-01:** Ch 40: Kuroo calls Hinata "Shoyo" in a scene where he says "Chibi-chan" twice; only Kenma says "Shoyo".
13. **V039-05:** Ch 39: Tsukishima never says "it's just a club", which his moonrise question in ch 44 and Arc 4 rest on.
14. **R105:** Ch 19 Continuity block still protects "Observation Haki" in the notebook.
15. **R100:** Ch 17 Continuity block calls the read "the ghost arm", the retired picture, as fact.
16. **R123:** Ch 29 Continuity block says the eye gives the landing spot, against the Dec 12 rule.
17. **V049-02:** Ch 49: "FACE LIES!" five times; Tanaka's claim shrinks him to a refrain.
18. **V044-06:** Ch 44: the ch 51 match point rests on a Bokuto line that is never shown.
19. **V046-01:** Ch 46: Sho trades Akaashi three tells on Fukurodani's ace, the trade that cost him at Seijoh, and nobody notices.
20. **V050-04:** Ch 50: Takeda cries again with no spoken line from ch 48 to 52; canon gives him this exact moment.

## Characters who fade

Counts are spoken lines, from audit.md. A fan would notice each of these.

- **Kiyoko:** no spoken line ch 25 to 36 and ch 39 to 52 (V029-08, V039-01, V050-05).
- **Sugawara:** none ch 39 to 50, though he starts the first Tokyo game (V039-03, V041-03, V045-01).
- **Tsukishima:** 74 lines in Arc 1, 26 in Arc 2, 14 in Arc 3; none ch 48 to 50, and his "just a club" is never said (V039-05, V044-08).
- **Takeda:** one spoken moment from ch 39 to 52 (ch 45); he cries, writes and holds plates (V041-01, V050-04, V052-01).
- **Yamaguchi:** two lines ch 38 to 51; four in all of Arc 3 (V038-01, V043-01, V044-07).
- **Asahi:** one line ch 29 to 37, through the Seijoh loss (V031-05, V035-01).
- **Yachi:** none ch 42 to 52 (V043-02, V050-10).
- **Narita:** none ch 33 to 48, including ch 39, his canon game (V039-04).
- **Ennoshita:** none ch 33 to 37, thin ch 39 to 52.
- **Nishinoya:** thin ch 33 to 38, and no Arc 3 thread of his own (digs and "NICE" only; V045-04, V052-03).
- **Daichi:** 102 lines in Arc 1, 20 in Arc 2, 8 in Arc 3; one line ch 39 to 45 (V043-03).
- **Kinoshita:** no spoken line after ch 23 (V037-03).
- **Kindaichi and Kunimi:** silent from ch 9 and 10 to ch 31, through the whole Inter-High match.
- **Iwaizumi:** silent ch 27 to 30 (V029-02).

## Questions for Ganesh (46)

Each reader's questions, as they wrote them (temporary IDs changed to final ones). Findings that carry their own question in a Note: V024-06, V039-05, V043-04, V044-08, R038, R044, R045, R050, R052, R054, R057, R078, R098. Some questions overlap; the overlaps are named in the text.

### Reader 1 (third years and staff)

- The narration calls him "Sugawara" in ch 1 to 23 and "Suga" from ch 24 to 52. Is the switch deliberate (Sho getting closer to him), or drift? If drift, which name should the narration use throughout?
- V002-01 puts Daichi's Nationals goal and "the crows that can't fly" into ch 2, as in canon. That means the reader hears it before Daichi's private "I want to go to Tokyo" to Ennoshita in ch 7 and before the rival's "flightless crows" in ch 23. Fine with moving the first mention?
- Suga has no line at the camps (ch 39 to 52). Do you want a small beat for him there? Two sentences of the idea: at a set break at camp, Suga stands at the sideline warming up with the reserves and tells Kageyama, lightly, that he hasn't given up the spot. It keeps his canon bench fight alive into Arc 3.
- V052-01 gives Nekomata a line close to his canon wish at the barbecue. Keep it spoken, or put his answer in summary so the moment stays Takeda's?

### Reader 2 (second years)

- Ch 23 Ennoshita's count ("Seven," "Eight," "Nine," "That's five," "Thirteen," the KIYOSE column) is protected in Continuity, but the bible says "no counting gags". I only rewrote "I count everything. I'm bench." Do you want the count cut to two beats ("Seven." and the column), or kept as is?
- Noya's libero setting (V052-03): canon has him ask Asahi to hit his tosses at the end of the Tokyo camp. Do you want that seed in ch 52, or is Noya's setting planned for later or not at all?
- Canon barbecue: Tanaka, Noya and Yamamoto guard Kiyoko together. Ch 52 has Yamamoto crying about Nekoma's managers and Tanaka and Noya teaching Lev a dance. Add the guard (one sentence), or keep the dance?
- Narita's canon Tokyo moment is going in for Hinata for the day. The fic uses ch 39 for it but gives him no line, and "a normal lineup with a normal setter and no quick" blocks the canon note that he works well with Suga. Want a line for him here, or is the clause enough?

### Reader 3 (first years)

1. Tsukishima's moonrise night is off the page by design (design.md, Dec 12). Where does a reader learn why he stopped staying late? (a) all in the later Tsukishima POV chapter; (b) one beat Sho passes, Yamaguchi's raised voice and Tsukishima's flat answer, Sho walks on; (c) a short Yamaguchi POV interlude like ch 21. Akiteru needs a home in the same choice. (V044-08)
2. "The strongest decoy" is said by Kageyama in ch 15 and echoed in ch 25. Is ch 15 deliberate setup? If yes, drop V015-02.
3. Hinata learns the feint in ch 47 but never uses it in a match; canon saves it for the Fukurodani game. Leave it for later, or give it one ball in ch 50 or 51?
4. Yachi's courage scene with her mother: one spoken line in ch 38 (V038-03), or a short Yachi POV interlude?

### Reader 4 (other schools)

- Date Tech's names (V024-06): keep "the big one", "the number 6" and "the captain with the band" as the Continuity block has them, or let Ukai name Aone once in ch 24? My pick is the one naming.
- Bokuto learns "Kiyose" in ch 44 ("13! You came! What's your name?") and calls him "13" from then on (ch 47, 50, 51, 52). It reads as his nickname for Sho, the way he says "Tsukki". Keep it, or let him say "Kiyose" once, at the ch 51 handshake?
- Canon's last Fukurodani game turns on the team carrying Bokuto through his sulk without him ("the team leads the way for Bokuto", Up Above (Episode)). Ch 50 gives the sulk to Akaashi alone, in two sentences. Want one line there where Konoha or Komi covers for him, or keep it Akaashi's?
- Kindaichi and Kunimi say nothing through the whole Inter-High match (ch 26 to 31). Want one short line each in the match (Kindaichi at Kageyama, Kunimi to Kindaichi about saving energy), or keep them as seen from Karasuno's side?
- Ikkei says "Bring him back after the camp" (ch 42). Is a second visit planned for Arc 4? If so, nothing to do now.

### Reader 5 (original characters)

1. V043-04, the laugh motif: keep every laugh as Mio's counted motif, or thin one or two before ch 51 so Tanaka's "WHY'S HE LAUGHING?" lands harder?
2. V035-02, "Since April," said Sho.: is this a reader wink you want to keep, or a near-truth to change?
3. V046-01, the Akaashi trade: did Sho tell Ukai first offstage (one line adds it), or did he slip, in which case should Ukai catch it in ch 47 or 48? Ch 49's "Sho told Ukai first." reads as if the rule is already being kept.
4. The bible says Mom "Doesn't ask", but she asks the doctor "How will he know when to stop?" (ch 35), and Mio reports her asking about the alarm (ch 30). The chapters read as "she doesn't ask him; she asks around him", which is lovely. Should the bible say that?
5. Mom's onigiri time: 4:40 in ch 3, 5 in the cheat sheet. Which one should the bible keep?
6. Mio's note in ch 36, written at the bottom of the flyer "with her arm curled around it so he couldn't see", is never shown. Is it her secret to keep, or should ch 41's notebook carry it?
7. The bible gives Dad and Mom no "wants". The chapters show care very well, but a want would give them a moment of their own. Is that intended to stay out of scope?

### Second-pass caps reader

Question for Ganesh (no findings filed for it): 52 kept rows (Hinata 22, Tanaka 21, Noya 9) are a single caps word for stress, marked "stress word" in the Keep list. They are in voice and I left them. If you want the caps count down further, they could all go to italics (*late*, *river*) in one mechanical pass; it would change nothing else. I'd leave them: the stress caps are part of how the loud three sound, and italics would make them read softer than canon.

### Second-pass names reader

- Narration says "Sugawara" in ch 1 to 23 and only "Suga" from ch 24 on (ch 23 still has "Sugawara" three times; ch 24 has "Suga" seven times and "Sugawara" none). Options: (a) keep it; the narration follows Sho, who started saying "Suga-san" in ch 18, and a reader takes it as warming. (b) Move the switch to ch 18 so it lines up with Sho's spoken change (about 20 uses of the name in ch 18, 20, 22 and 23, some inside "Sugawara-san"). (c) "Suga" from ch 1 (close to 200 uses). My recommendation is (a): it costs nothing and reads as closeness. Pick (b) if you want the change to sit on a moment.

### Fades reader

1. **Sugawara at camp (ch 39 to 50).** Suga sets the first day's games in ch 39 while Kageyama is away and then never plays a camp match, and the book never shows what sitting out costs the third-year setter while a first year keeps taking Asahi's spot. A short scene between camp games, where Suga hits for Noya's jump sets (as in canon "Up Above") and tells Sho plainly that he still wants to be in the game, would give his canon core a place before Spring High.
2. **Noya's jump set in a match.** Canon puts it in the final game against Fukurodani: Noya jump-sets Asahi, the ball goes out, and Noya blames his own low set. Putting it in ch 50 or 51 changes a rally, so it's yours; V045-04 keeps it in practice.
3. **Yamaguchi's pride and Tsukishima's "just a club".** Reader 3 already asks this (V044-08 and r3's question 1). V043-01 and V044-07 set it up for any of reader 3's options and need no change if you keep the night for the later Tsukishima POV chapter.
4. **Takeda's talk after the last game.** In canon, after the final game Takeda tells the team the new weapons work but they are not a national-level team yet, and that they shouldn't think their abilities stop where they are now. It would be a short huddle after ch 51's last ball, before Ukai calls Sho over; V052-01 already covers his thanks to Nekomata at the barbecue.
5. **Yachi's first tournament (FUTURE).** Canon ends the camp with Kiyoko telling Yachi it's her first tournament and the third years' last, and Yachi crying and blaming a bug in her eye. The book ends Arc 3 at home, so this belongs at the start of Arc 4 if you want it.

### Reader 7a (rule files and bible)

1. Weapons names: design item 7 recommends "planning labels only, never in prose" for the Arc 3 and Arc 4 weapons lists. The chapters already never use them. Make it the rule (R013)?
2. Who reads Sho: design item 10 recommends a column "What they still look at first" and one special read per person per arc. Add it to the bible table?
3. Design item 11 recommends a line "Ukai is right first at least as often as Sho." Add it to the bible's "Sho's place on the team"?
4. Design item 17 recommends giving Bokuto's loudest attention back to Hinata (the ace path line "with Sho it's just "1 more!""). Yes or no?
5. Tanaka's face lie: keep "Tanaka owns the face lie" in the weapons table as his beat, with the ch 49 row trimmed to one claim in his own words (R012)? Or drop the claim from ch 49 entirely?
6. NEW_CHAT_PROMPT.md "The heart of it (my words)" holds the pointer "(the 1st is ch 15, Suga)". Did you write it, or may the editor fix the pointer (R024)?

### Reader 7b (arc plans)

1. Kageyama's ch 58 beat (R052, R050): rebase it on ch 51's decoy run ("They believed it." "Next time I'm setting it."), on ch 50's kill, or add a back-row swing to Arc 3?
2. The bible's Arc 4 rule "The eye loses on the page in every match after Ougiminami" (R044): add a one-line pointer to your Dec 12 answer now, or leave it until the Arc 4 pass?
3. Which prelim match passes with no Sho at all (R045)? Recommended: Kakugawa.
4. Ch 57's Shimada Sunday (R057): an ordinary short Sunday where the new thing is the jump, or the first Sunday back after a lapse?
5. Ikkei's "old teammate on a broken ankle" (R054): drop the claim, or plant it in Arc 4 first?
6. Map stages: the banners retire "Field map Lv1", and LONG_TERM C5 says the levels are gone, but the bible's "Eyes as a weapon" still has a named Meta Vision ladder (Scanning, Sound layer, Wide gaze, Half map, Full map) and the Arc 4 spine says "**Field map forms (Kagura Shingan)**" and "Field map down to Half map". Are "Half map" and "Field map" retired stage names, or planning labels that may stay?
7. The weapon-name tables (R038, R043): planning labels only, or keep the one-use licence?

### Readers 7c (Continuity blocks)

- Ch 17 and ch 49: is "the Little Giant's team never beat Nekoma" canon? Ch 49 (Dec 12) says it isn't; ch 17 still says it (R098, R099).
- Ch 2 and ch 52: the door-frame mark is "Sho four." in ch 2 and "Sho 4" in ch 52. R078 goes with the digit; say if you prefer the word.

## Where readers disagreed

- **"Sugawara" or "Suga" in the narration.** Reader 1 asks whether the switch at ch 24 is deliberate; the names reader recommends keeping it, since it follows Sho's own change to "Suga-san" in ch 18.
- **"FACE LIES!" in ch 49.** Reader 2 keeps the first use and the hill (V049-02 cuts the rest); reader 7a (R037) asks whether the claim should be trimmed to one line in Tanaka's own words or cut from ch 49 entirely.
- **Stress-word capitals.** The caps reader kept 52 single stressed words ("You're LATE.") and recommends leaving them; reader 7a's proposed bible rule "Volume is rare" (in R019) would move them to italics. Both are in the questions.
- **"The strongest decoy".** Reader 3 filed the ch 25 echo as a repeat but asks whether ch 15 is deliberate setup; if it is, that finding goes.
- **The Little Giant and Nekoma.** The Dec 12 ch 49 fix calls "the Little Giant's team never beat Nekoma" not canon; ch 17's prose and Continuity block still give it as canon. Reader 7c1 left the block findings (R098, R099) waiting on your answer.
- **Takeda in ch 50.** Reader 1 filed the line as a fade and the repeats reader as a repeat; one combined fix (V050-04) covers both.

## Not changed by this review

Ganesh's deliberate decisions (Sho as MC, the grounded eye, Asahi as the ace and the sub rules, Sho never sets, no near-truths, Arc 3 focus) were treated as fixed. Doubts about them are questions above, not findings. FUTURE items are noted only.
