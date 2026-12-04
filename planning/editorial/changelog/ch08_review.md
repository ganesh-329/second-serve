# Review: chapter 8 "Bottle cap" (checker, report only)

Dec 4, 2026. Inputs: the original prose, extracted with `chapter.py extract 8` into a scratch folder; `revised/ch08.md`; `revised/ch08_cont.md`; `changelog/ch08.md`. Rubric: `EDITORIAL_REVISION_PROMPT.md` (binding), `loop-constraints.md`, `NEW_CHAT_PROMPT.md` (the Dec 4 numbers rule included), the Phase 1 ch 8 entry with its second read, and `STATE.md` (E5: the negative-parallelism ban stays). I read the revision in full and ran a word-level diff of the original against it (85 hunks). Each hunk is either a number conversion or one of the cuts and changes in the change log, and nothing falls outside those two groups. I also checked the ch 7 to ch 8 seam in `arc1.md` and the ch 9 opening.

## Verdict: ESCALATE_HUMAN

The revision is light, honest and careful. No paragraphs were merged, no pronoun lost its noun, no scene was added, cut or moved, and every score, server and rotation holds. Taken by itself, the chapter could be approved. It goes to the author because of one decision the loop isn't allowed to make. Suga's "Not even the ball. Your feet." breaks a hard rule the author has confirmed (E5: the ban stays), and the Continuity block quotes that line word for word. The author's standing order is that quotes in the block change only where a number became a word. So the fix needs the author to choose between two of their own rules (finding 1). Everything else below is optional or advice.

### Evidence
- **Mechanical.** `lint.py`: only the ten `---` scene breaks (a false positive). It finds no dashes, banned words or tics in the prose or the block. Prose went from 4,435 to 4,333 words (-2.3%), matching the change log. Paragraphs went from 201 to 199: the only whole paragraphs removed are "Tanaka opened his mouth and shut it again." and the italic bus quote. I found no adjacent non-blank lines, so no paragraphs were merged. The scene-break count is still ten.
- **Facts.** `chapter.py facts 8 revised/ch08.md` (against the old block in `arc1.md`): 43 of 48 lines and 30 of 47 scores. The original prose scores 46 of 48 and 30 of 47. Three of the extra misses are digit spellings in the old block ("That 1 was too high...", "Next 1's mine.", "3 1st years and 2 guys..."). They appear in the prose as words, and `ch08_cont.md` updates them. The other two misses were already missing from the original. "Once. 1 good 1." runs across a dialogue tag, and "He knew that look" is a ch 16 line. The 17 missing scores are the block's flow listing points the prose passes over. All 17 are missing from the original too, and no score on the page changed. I checked every quote in the new block against the revised prose. The only misses are quotes split by dialogue tags or ellipses, and "the Great King" (the prose capitalizes "The"). Every miss is explained in the change log, and each explanation is correct.
- **Continuity block diff.** Only number words changed ("one", "six", "three first years and two", "first"), plus ch 17 changed to ch 16 twice. Paraphrases keep their digits (3 cm, 9-touch, jump 1, "Since about 7"), as the author decided. **The ch 16 change is right.** Kenma's "He knew that look. He'd worn it in a dark room in front of a monitor for 9 years." is at `arc1.md` l.7078. That is inside "## Chapter 16: Prime number" (l.6828 to 7117), and the notebook line "Watches like I do. That's 2." (l.7084) is in the same chapter. The other references hold. "Matching ch 1" points to l.173, "three first years joined and I borrowed two more". "Ch 9 melon bread" and the bus reads about the left foot are in ch 9 (l.4171 to 4303). The ch 7 references match the approved ch 7.
- **Scores, servers, rotation.** I recomputed set 2 from the block's start (Tsukishima P1, Daichi P2, Sho P3, Hinata P4, Kageyama P5, Tanaka P6):
  - Daichi serves at 1-2 to 2-2, and Sho serves at 3-3.
  - At 4-4, Hinata, Kageyama and Tanaka are in the front row, so Tanaka hits behind the decoy.
  - At 8-7, Tanaka's serve rotation has Tsukishima, Daichi and Sho in front. That makes Daichi's front-row hit and Sho's block legal, with Kageyama coming "out of the back row".
  - At 12-12 Sho is in front (P2, switching left). Sho serves from 13-12 to 14-13, and Tanaka is at P4 for 15-13.
  - At 15-15 the Hinata rotation puts Kageyama, Tanaka and Tsukishima in front, with Sho at P6, "in the middle of the back row", and Hinata in the back corner.
  - Kageyama serves 17-15 and 18-15. At 21-19, Sho is front left against Seijoh's right. Tsukishima serves 23-19 and 24-19 with Hinata in front. At 25-22 Kageyama sets from P5 and Sho runs the decoy from the front row.
  - Everything holds, and the maker touched no rally sentence. One pre-existing compression, which the block already notes: "After the timeout Tanaka went back to serve" skips 18-16 and 19-16 ("Tanaka's serve run bridges the timeout").
- **Clock.** Nothing was added. Sho is never told Kunimi's or Iwaizumi's names ("the pale boy", "number 4"), Oikawa is named only by Kageyama, and the extra bottle pays off on Oikawa's arrival. Nobody knows anything too early.
- **The ch 7 seam.** Ch 7 ends with Daichi's eyes going to Ennoshita, then to Sho, and Ennoshita's "Use it." Ch 8 opens with the change of ends ("Ennoshita had sat down again" on the new bench), the bottle lifted three centimeters, "Same six," the legs "still humming from set 1" (ch 7 keeps the humming), and *He hasn't used it yet. Give him the set.* The seam is clean. Ch 9's opening ("the bottle Ennoshita had loosened", Oikawa's long warm-up) depends on nothing the maker cut.
- **Callback grep.** I grepped arc1, arc2 and arc3 for: "used to have that", "having that again", "to the gram", "pros like that", "hitters on tape", "reached his eyes", "player's frown", "face hadn't already", "I waited 3/three years", "opened his mouth and shut it", "in the same voice", "rewind button", "behind his/the head", "He knew that look", "watches like I do". Every hit is the ch 8 original, its block, the ch 7 bus original, or an unrelated use (Tanaka's mouth in ch 10 and arc2; "rewind button" in ch 1 and arc3; Asahi's hand "behind his head" in ch 13; Ennoshita's "in the same voice" in ch 9, which is one more reason the ch 8 cut is good). Ch 16's "monitor for 9 years" and "Watches like I do. That's 2." work alone and still have *He watches like I do* to call back. No later chapter calls back a cut phrase.

### Findings (most severe first)

1. [style] [continuity] **"He's been watching your feet all set, you know," Sugawara said to Sho. "Not even the ball. Your feet."** (l.343). This is the "Not X. Y." form that `NEW_CHAT_PROMPT.md` names, and the author confirmed the ban on Dec 4 (E5). The maker left it because the block quotes it word for word. That was the right thing for a maker to do. It also means the chapter can't go into `arc1.md` clean without the author's ruling. **The decision:** let the ban win and change the line in the prose and the block together, or keep it as Suga's speech. If the ban wins, the smallest fix is the maker's: "He's been watching your feet all set, you know. Just your feet." "Just" keeps the joke (the odd thing to watch), and ch 9's left-foot read only needs "watching your feet". A weaker case for the same ruling, in Hinata's block-quoted line at l.299: "Everybody goes with you, and you don't even get the ball, and it's still yours!" This is a concession-then-pivot. It's softer, it's in Hinata's voice, and lint doesn't flag it. My advice is to keep it. Decide both in one go.

2. [over-edit] **Recommended: "Satoshi had done it through a monitor, with his thumb on the rewind button: a quick, friendly pass over a whole team, to see who would break first."** (l.395). Putting the thought before the memory is within the author's decision ("change the delivery of the explicit parallels"), and I accept it. But the maker rewrote the sentence when only "for nine years" needed to go, and "done it" is a weaker verb whose antecedent is vague ("it" has to mean "watches like that"). **Fix:** keep the new order and the original words: "Satoshi had looked at people like that through a monitor, with his thumb on the rewind button: a quick, friendly pass over a whole team, to see who would break first." No change to the block is needed.

3. [dialogue] **"He did."** (l.327), which replaces Ennoshita's "Mm." The author asked for the "Mm." to be thinned, and this puts new words in his mouth (ch 7 managed without). I accept it. Dropping the reply would put two Sho lines next to each other. "He did." is flat, short and admits only what's true, which is Ennoshita, and the block doesn't quote the reply. It's noted here so the author can see that it's a new line.

4. [prose] **The cut of "Satoshi used to have that."** (the maker's flag 2, l.217). I judge the cut acceptable. Ch 7 already says "Satoshi had hit like that at twenty" about the same number 4, one chapter earlier, so "again" in *I'm having that again* is readable. The italic ace line now follows the hidden hand directly. It's the explicit parallel Phase 1 named. Don't use the maker's fallback "He'd had that once." It would only swap one plain sentence for another. If the author wants Satoshi named, restore the original four words exactly.

5. [style] **Optional, for consistency across the arc:** "You didn't, in set 1." (l.317, block-quoted) is a set label in speech. The rule allows the digit, and ch 6's narration uses "set 1", but ch 7's dialogue says "by the second set". If the author wants spoken set numbers as words, "in set one" is a number-only change the block may follow. Decide it once for the arc, the way the ch 7 review handled "after 6". It doesn't block this chapter.

6. [prose] **Optional: surviving marks of shaping (low, no action needed).**
   - "his legs went on aching as if they hadn't noticed" (l.323), echoed by "and his legs went on aching" in the last paragraph (l.397). It's one echo too many: keep the last one and simplify the first.
   - Long "and... and... and" chains open the chapter (l.3, l.9). Here they are the house rhythm, and at l.139 and l.281 they do the fatigue work, so leave them.
   - "It was an honest frown, the frown of somebody who'd hit that ball cross..." (l.215) still interprets the frown after the triplet cut. It's acceptable.
   - Seven "as if"s remain. Most are small jokes in voice (the coach "as if he'd been asked to", "as if that were good news"). "As if it had embarrassed him" is the line the second read says ch 9 copies, and the maker rightly leaves that fix to ch 9.

### Cuts I accept (don't put these back)
- "because there wasn't anything to say that his face hadn't already said" (narration explaining the nod).
- "Satoshi had known pros like that, the ones who worked out to the gram what they needed to spend." (an analytic aside). "Sho liked this one." now ends the scene plainly.
- ", the way he'd watched hitters on tape for 9 years" (the "on tape" tic). "the old way" plus the desk-chair line two paragraphs later carry it.
- "a player's frown" (from the triplet) and "It was the real 1, the 1 that reached his eyes." (a stock phrase).
- The italic re-quote of the bus, *I waited 3 years... For a team.* The huddle speech says it in Hinata's own voice, and the ch 7 bus has the original.
- "Tanaka opened his mouth and shut it again." This is the cross-chapter Tanaka tell from the second read, and "said Tanaka" now carries the speaker. The comic beat survives in "Yes, senpai. I copied it." / "Next one's mine."
- "Kageyama looked at him. Then he" (shortens the look chain to the look that matters).
- The three Ennoshita "Mm."s and "Then, in the same voice:". The block quotes none of the "Mm."s, so this follows the author's decision. The bench beat at 9-7 and "He drank." both read clearly.

### What to keep (don't touch)
- The opening through "Sho was fairly sure of it."
- The apology, with Kindaichi holding "the look he'd made for Hinata" and his neck going red.
- "who had nothing to do with that rally and looked faintly puzzled"
- "It was small, and he said it anyway."
- The 8-7 rally through "His thighs gave him what they had." and "like somebody holding a door for a stranger"
- "You're coasting." / "...And?"
- "Kiyose. Legs?" with Satoshi's *fine* (a ledger line, kept whole) and "Since about 7-all."
- *Stealing is learning*
- "decided he had never wanted less to be asked for his opinion"
- The 16-15 dig
- The set point, told point by point, through "He made it come up first."
- "Can you go?" / "Run it. All the way. Like it's yours."
- "Tch", "the most effort Sho had heard him put into anything"
- The bottle-cap scene
- Oikawa's arrival and look, and the last line

### Soul, Sho, length
- **Soul.** The chapter's purpose is intact: in set 2 Sho learns to spend his legs, Karasuno finds its shape around the decoy, and Oikawa arrives. The chapter keeps its own pace, long and rally-driven with a quiet bench scene, and no formula was imposed.
- **Sho.** He stays inside his body's limits. His jumps are lower, one is a full hand short, he gets stuffed, his block is late at 21-19, and his legs fold at the end. The read at 8-7 is Ennoshita's. The dig is a read his feet pay for. There are no eye events, no status cards, and no Satoshi parallel explained beyond the protected ledger lines.
- **Length.** -2.3% is under Phase 1's -6%, honestly so. Most of the chapter's exchanges are block-quoted, and the author's priority is to change less. Nothing worthwhile was cut to meet a number.

### Next step
- **Author:** rule on finding 1 (and, optionally, the Hinata line and finding 5). If the ban wins, the maker changes l.343 and the same quote in `ch08_cont.md`, and nothing else.
- **Maker, optional before the author's OK:** finding 2 (restore "looked at people like that" in the new order) and the first "legs went on aching" in finding 6. Then re-run lint and facts. No other Continuity change is needed.
