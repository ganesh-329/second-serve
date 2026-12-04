# Review: chapter 9 "Grand King" (checker, report only)

Dec 4, 2026. Inputs: the original prose, extracted with `chapter.py extract 9` into a scratch folder; `revised/ch09.md`; `revised/ch09_cont.md`; `changelog/ch09.md`. Rubric: `EDITORIAL_REVISION_PROMPT.md` (binding), `loop-constraints.md`, `NEW_CHAT_PROMPT.md` (the Dec 4 numbers rule included), the Phase 1 ch 9 entry and the second read (points 1, 3, 7, 8), and the ch 7 and ch 8 reviews. I read the revision in full and diffed it line by line against the original (48 hunks). Each hunk is a number conversion or one of the change log's cuts and changes, and nothing falls outside those two groups. I also read the end of ch 8 as it now stands in `arc1.md` and the opening of ch 10.

## Verdict: REJECT

The revision is light, honest and mostly well aimed. Continuity, scores and the match outcome hold, and the author's decisions (the "Mm." thinning, the block quotes matched to the prose, the chapter number) are carried out correctly. It fails on the one piece of fresh prose, which is the piece the author asked me to judge hardest. The set 3 run-in still follows ch 8's template clause for clause, and one sentence in it is bookkeeping with a broken antecedent. The match-point fix also doesn't do what it was meant to do: as worded, it still lets a reader see an overlap fault. All three are small fixes inside two paragraphs and one sentence. None needs a continuity decision, so this is REJECT, not ESCALATE_HUMAN.

### Evidence
- **Mechanical.** `lint.py` on the prose: only the ten `---` scene breaks (a false positive). The block is clean too. No em or en dashes, banned words or banned tics. Prose went from 4,620 to 4,560 words by `chapter.py` (-1.3%; lint counts 4,564), matching the change log. The scene breaks are still ten. No paragraphs were merged, and no pronoun lost its noun.
- **Facts.** `chapter.py facts 9 revised/ch09.md` (against the old block in `arc1.md`): 57 of 64 lines and 25 of 27 scores. On the original prose: 62 of 64 and 23 of 27. The five extra line misses are the old block's digit spellings ("Bus is at 6.", "There's 2 of them now.", "That 1's wrong.", "Dinner 1st... A long 1.", "The old 1 was Golden Week."). All five are in the prose as words, and `ch09_cont.md` updates them. The other two ("Not so much after", "like an old man coming down a staircase") were missing from the original too. They are the second read's point 7, and the new block now quotes the prose. 18-16 and 19-16 were never on the page. I also swapped the new block into a scratch copy of `arc1.md` (the real file is untouched): **65 of 65 lines and 25 of 27 scores**, confirming the maker's claim. Every miss is explained.
- **Number rule.** Every remaining digit in the narration and dialogue is a score, "16-all", jersey number 4, a set label ("set 3", "in set 1") or "V.League". The notebook pages keep their digits, which follows the notebook policy (E2) and matches ch 6 in `arc1.md`. "Bus is at six" matches ch 7's approved "a little after six". Every "1" the maker turned into "one" is a count, ordinal or pronoun and reads as a published novel would print it.
- **Scores, servers, rotation (recomputed).** Start: Sho at P1, Hinata P2, Kageyama P3, Tanaka P4, Tsukishima P5, Daichi P6. The serve order after each side-out is Hinata, Kageyama, Tanaka, Tsukishima, Daichi, Sho.
  - Daichi serves at 12-11, so five side-outs have happened by then. At 14-13 Karasuno receive with Daichi at P1 and Sho at P2 (at the net, switching left).
  - The side-out at 15-13 puts Sho back on serve. Seijoh side out, Karasuno side out at 16-15, Hinata serves, Seijoh side out again: at 16-all Karasuno receive with Hinata at P1, Kageyama, Tanaka and Tsukishima in front, and Sho at P6, "the middle of the back row".
  - 17-16, then Kageyama serves 18-16 and 19-16, then 19-17. Tanaka's cross comes from P2 (front row), 20-17. Tanaka serves 21-17 and nets 21-18. Number 4 scores twice, 21-20. Daichi hits from P3 (front row), 22-20.
  - Tsukishima serves 23-20 and 24-20. Hinata is at P4, so his overpass kill is legal, and Kageyama is in the back row. 24-21.
  - At match point Karasuno receive with Tsukishima P1, Daichi P2, Sho P3 ("front row in the middle"), Hinata P4, Kageyama P5 and Tanaka P6, exactly as the block has it. Kindaichi swings on Karasuno's left at Hinata's block, and the quick goes to the right antenna. 25-23.
  - Every score and server is the block's, and the two new on-page scores (21-17, 23-20) fit.
- **Clock.** Nothing new is known early. Sho decides "around 24-22, while he was watching the toss for the second time", and the second toss is indeed thrown at 24-22. Hinata's "That's what Tanaka-senpai said!" has its setup on the page (ch 7, `arc1.md` l.3353). Dad's Friday rules reading points back to ch 4. "Bus is at six" is a different day from ch 7's Monday.
- **Callback grep.** I grepped arc1, arc2, arc3 and the bible for: "Respect", "old man coming down", "Not so much after", "barely spinning", "embarrassed him", "1 into the corner", "seen that serve", "other people's matches", "about to say it", "with no tape", "remembers something", "Somebody will", "back of his head, and then", "on a thread", "hanging there", "come and get it", "Daichi slid", "half the back of the court". Every hit is the ch 9 original, its block, ch 8's own set 2 lines, or an unrelated use. Ch 10's "as if it were on a thread" (l.4321) calls back the 24-23 line, which stays. No later chapter calls back anything that was cut.
- **Ch 8 to ch 9 seam.** Ch 8 ends with Oikawa's long warm-up and his look along Karasuno's line, then *He watches like I do* and the Satoshi monitor line. Ch 9 opens "Oikawa warmed up for the whole of set 3", with the coach's "take it slow" (ch 8: "Take a long warm-up"). The join is clean in time and fact. The overlap is in the telling (finding 6). The set 3 run-in no longer copies any ch 8 sentence word for word, but it still copies ch 8's order of clauses (finding 1).

### Findings (most severe first)

1. [prose] [volleyball] **The new run-in still runs on ch 8's template (required).** Ch 8 (`arc1.md` l.3644 to 3646): "Then Daichi got a high ball on the right and put it off the tape and down, 22-19, and Tsukishima went back to serve. / His first serve Seijoh passed short, and Hinata put the overpass down. 23-19. His second hit the tape, rolled along it, and fell on Seijoh's side..." Revised ch 9, l.71 to 73: "Daichi hit one off the block and out, 22-20, and it was Tsukishima's turn to serve. / Seijoh passed the first one too hard. It carried back over the net, and Hinata jumped and hit it straight down. 23-20. The next one clipped the tape and dropped in."
   - The events are fixed by the block (Daichi off the block, the overpass, the tape ace). But the shape is still a choice, and the shape is ch 8's: the Daichi clause, the score, ", and Tsukishima [serve]", a paragraph break, then "first one" (Seijoh's pass error, Hinata puts it down, the score), then "next one" (the tape). Only the words have been swapped for synonyms. The change log says "ch 8's sentence shape" is gone, and it isn't. This is the "replace one sentence with another" the prompt warns about, in the stretch the second read called "the clearest case in the arc of the prose running on a template".
   - "It carried back over the net" also borrows the word for a ball-handling fault (a carry), which a volleyball reader will stumble on.
   - **Smallest fix:** end the Daichi sentence at "22-20." and don't hand the paragraph to Tsukishima with "it was his turn to serve". Tell his two points without the first/next pair. Fold them into one sentence, or tell them from where Sho now stands: he is at P3, right beside Hinata at the net when the pass comes back over, which ch 8 could not use. Use "came straight back over" (or similar) for the overpass. Keep it as plain as it is now, keep both scores, and add no reaction line (see the maker's flags below).

2. [prose] **"Karasuno won the first rally on his serve, 21-17, and his next one went into the net, 21-18." (l.71, required).** The sentence exists to put 21-17 on the page, and it reads like a box score. "his" has to be inferred: nobody has said Tanaka went back to serve. "his next one" grammatically means his next *rally*, and a rally can't go into the net. **Smallest fix:** "Tanaka served one point, 21-17, and put the next into the net, 21-18." It names the server, keeps both scores, and matches "Kageyama served two points" a line earlier.

3. [volleyball] **The overlap fix is ambiguous on a jump serve (required).** l.153: "He served. As the ball left his hand, Daichi slid over until he was covering almost half the back of the court..." On this serve the ball leaves Oikawa's hand at the toss: l.107 says "Oikawa tossed with his right hand", then four steps and a jump before contact. Overlap is judged at the moment of the serve hit. Read literally, Daichi (P2) is already sliding behind Tsukishima (P1) about a second before contact, which is the fault the change was meant to remove (the author's decision: "happens after the serve"). The new block bullet has the same wording ("as the serve leaves Oikawa's hand"). **Smallest fix:** "He served. The moment his hand hit the ball, Daichi slid over..." (or "At the contact, Daichi slid over..."). In `ch09_cont.md`, say "only at Oikawa's contact". That is a wording fix to the maker's own addition, so it's allowed. "To get the ball past Daichi's arms" still holds, because Daichi had called "I'll take more court" before the serve.

4. [continuity] **The maker's flag 1, "barely spinning": a real contradiction, for the author (does not block the prose).** The block's serve bullet says the toss is "barely spinning". The prose never says so. The notebook calls it a "Jump spin serve", and ch 23 describes Oikawa's toss as "It went up high and out in front of him, spinning" (`arc2.md` l.1973). So the block contradicts a later chapter. Removing those words is a change to a Continuity bullet, which the additions-only rule leaves to the author. Recommendation: the author OKs deleting ", barely spinning" from the bullet. It goes in `STATE.md` Flags. The prose needs nothing.

5. [prose] **A new run of one-line paragraphs at the spread (optional).** Moving the slide out of "They spread out." left l.145 to 149 as three single-line paragraphs in a row: "They spread out." / "Sho closed his mouth." / "A captain had looked at his own team and known where the hole was." That's the dramatic-fragment run the style rules warn about, and it ends on a capper. The last line is now block-quoted, so keep its words. If the maker wants to soften it, join "Sho closed his mouth." and the captain line into one paragraph, with no new words.

6. [structure] **The seam re-tells ch 8's last page (optional, pre-existing).** Within about 30 lines of each other: ch 8 has "Oikawa started stretching on the sideline behind the Seijoh bench... waving at the balcony every so often. Then, bent over his own knee, he looked up..." (l.3788). Ch 9 has "He stretched on the strip of floor behind the Seijoh bench... looked up at the balcony and waved" and "Oikawa, bent over his own knee, smiled at the floor" (l.5, l.9). A short recap after a chapter break is normal, and these are working original sentences, so I don't require a change. The one real echo is "bent over his own knee". The author can drop it from ch 9 l.9 if he wants. **Don't cut "with a tape and a remote" (l.13)**, even though it follows ch 8's Satoshi monitor line. Now that the narrated spread and "on tape 1,000 times" are gone, it's the only video "tape" left before the notebook's "No tape. Remember that." It is the setup for that line.

7. [style] **"Tsukishima's face didn't change. His hands, Sho noticed, went flat against his thighs." (l.97, optional, pre-existing).** This is the "didn't X / Y" contrast shape. It's mild, and the hands are the beat, so "Tsukishima's hands, Sho noticed, went flat against his thighs." would keep it. The block doesn't quote the line. It was in the approved Nov 22 text, so this is advice only.

### The maker's flags, judged
- **Flag 1, "barely spinning":** see finding 4. The maker was right not to touch it and right to raise it, and it is worse than the maker thought, because ch 23 contradicts it.
- **Flag 2, Tsukishima no longer reacts to his tape ace:** accepted, and add nothing. The removed line was a word-for-word copy of ch 8, which keeps it. Tsukishima's reactions in this chapter belong at match point (the flat hands at l.97, the jaw and the reset feet at l.139, "Don't." at the bottles), where they matter. A new beat would be fresh invented prose in the stretch that is already the weakest. Nothing later calls back the cut line.
- **"Respect." replaced by the narration line in the block:** accepted. The author decided that the prose wins. "Respect." appears nowhere else in arc1 to 3, so nothing breaks. One cost for the author to know about: the block now pins an action-then-meaning sentence ("A captain had looked at his own team...") as a quote, so trimming it later will need his OK.
- **Flag 3, -1.3% against -4%:** accepted as honest. -4% is an orientation, and most of what's left is protected or block-quoted.

### Cuts I accept (don't put these back)
- The narrated spread ("He'd been about to say it... no 9 years of other people's matches, nothing."). "Sho closed his mouth." shows it, and the notebook records it.
- "on tape 1,000 times" and "for 9 years" (the second read's point 3). Both host sentences still stand.
- The closing thread simile. The image stays once, at 24-23, where ch 10 calls it back.
- "the way a mouth goes when it remembers something". "There's two of them now" keeps the canon backstory readable without the narration hinting at it.
- "Sho looked at the back of his head, and then".
- Three of Ennoshita's four "Mm."s, per the author. The kept one is the quoted one, and "in the same voice" still has its referent. Dropping the "Mm." after "Yes." leaves Sho turning the question straight back, which reads naturally, and no new words were put in Ennoshita's mouth.
- Daichi's slide moved after the serve, in principle. Only the timing word is wrong (finding 3).
- The match-point paragraph split itself.

### What to keep (don't touch)
- Oikawa's warm-up and *He's shopping*, with the list line.
- The three tools, told as rallies, and "Satoshi would have hit those down into the floor."
- The 16-all stuff and the parallel walk-back with Tanaka's grin.
- "with no visible feeling about it".
- Match point as it stands, apart from finding 3, including Hinata's "Aim at me instead!" and Tanaka's choked sound.
- The step back at twenty, and Kageyama's "mouth fighting something it was losing".
- Suga's flick; "Don't."; "I know when the bus is."; the two bottles.
- Takeda's speech and "That was too poetic."
- The gate, whole, through "...I watched."
- The bus reads, "Last year I wasn't out there much", and "That one's wrong."
- The short walk home, Mio's sock, the genkan step, Dad's libero question, the bet.
- The notebook pages, untouched, and the new plain last line.

### Soul, Sho, length
- **Soul.** The chapter's purpose is intact: Oikawa's serve and what it costs Tsukishima, Sho asking for the serve and finding out what that request means to Kageyama, Ennoshita's reads, and the first door check at home. Its long, rally-driven pace and the quiet family close are its own, and no formula was imposed. The chapter now ends on a plain line, which is better.
- **Sho.** His body still limits him: the tape is around his eyes, he tools because he can't hit over, both feet cost him half a beat, and he can't get up off the step. Daichi beats him to the spread. The read on Kageyama's eyes is Ennoshita's. There are no eye events, no status cards, and no Satoshi parallel explained beyond the protected ace line and the step back.
- **Length.** -1.3% is honest. Nothing worthwhile was cut.

### If REJECT: next step for the maker
1. Rework the l.71 to 73 run-in so it stops following ch 8's order of clauses (finding 1), with the l.71 sentence fixed as in finding 2. Keep every score and server. Recompute and state them in the change log as before. Add no Tsukishima reaction.
2. Change l.153's timing to the contact, and the matching words in the block's new bullet (finding 3).
3. Optional: findings 5 to 7. Log finding 4 in `STATE.md` Flags for the author.
4. Re-run lint and facts (and the scratch-copy facts check against `ch09_cont.md`), then resubmit. No other Continuity change is needed.

## Attempt 2

Dec 4, 2026. Inputs: the original (`chapter.py extract 9` into a scratch folder), ch 8 as approved (`chapter.py extract 8`), `revised/ch09.md`, `revised/ch09_cont.md`, the change log's "Attempt 2" section, and my attempt-1 findings above. The attempt-1 revision survives in a scratch copy of `arc1.md` from the first review, so I diffed attempt 1 against attempt 2 directly, not only against the original.

## Verdict: APPROVE

### Evidence
- **Scope of the change.** Attempt 1 to attempt 2, prose: exactly four hunks, l.71, l.73, the l.147 join and l.151. The block: one hunk, the added overlap bullet's timing words. Nothing else moved. Original to attempt 2 is still the attempt-1 set of hunks plus these.
- **Mechanical.** `lint.py` on the prose: only the ten `---` scene breaks (false positive). On the block (scratch copy with the heading renamed so lint reads it): one hit, "a goal, not day 2" in the ch 10 flag, which is word for word in the original block and outside this pass. No em or en dashes in either file. Prose 4,620 to 4,556 words (`chapter.py` counter, -1.4%; lint 4,560), as the change log says.
- **Facts.** `chapter.py facts 9 revised/ch09.md` against the live block: 57 of 64 lines, 25 of 27 scores, the same seven line misses and the same two scores (18-16, 19-16) as attempt 1, all explained in the change log. I swapped `ch09_cont.md` into a scratch copy of `arc1.md` with `chapter.py replace` (the real `arc1.md` is untouched, mtime 07:15): **65 of 65 lines, 25 of 27 scores**, the two being 18-16 and 19-16, which were never on the page.
- **Set 3, recomputed from the start to match point.** Serve order after each side-out: Hinata, Kageyama, Tanaka, Tsukishima, Daichi, Sho.
  - Start: Sho P1, Hinata P2, Kageyama P3, Tanaka P4, Tsukishima P5, Daichi P6; Seijoh serves.
  - 12-11 Daichi serving (Sho P2, front), 13-11, 14-11; Seijoh 14-12, 14-13 on their serve; Karasuno receive with Daichi P1 and Sho P2 at the net, Tanaka (P5) passes, Kageyama (P4) sets, 15-13.
  - Sho serves; to 16-15 and Hinata serves; Seijoh side out, 16-all: Hinata P1, Kageyama P2, Tanaka P3, Tsukishima P4, Daichi P5, Sho P6 (front row Kageyama, Tanaka, Tsukishima; Sho "the middle of the back row"). Stuff, 17-16.
  - Kageyama serves 18-16, 19-16 (tape); Seijoh 19-17. Tanaka from P2, 20-17.
  - Tanaka serves: Tanaka P1, Tsukishima P2, Daichi P3, Sho P4, Hinata P5, Kageyama P6. 21-17, net 21-18. Number 4 twice, 21-20. Daichi from P3, front row, 22-20.
  - Tsukishima serves: Tsukishima P1, Daichi P2, Sho P3, Hinata P4, Kageyama P5, Tanaka P6. Hinata (P4) is front row and beside Sho (P3), so "Hinata, next to Sho at the net" is right, and his overpass kill is legal. 23-20, tape 24-20. Tip behind Hinata, 24-21.
  - Seijoh serve, Oikawa on for Kunimi; Karasuno receive in the same rotation, exactly the block's. Aces on Tsukishima (P1) 24-22, 24-23. Kindaichi on Karasuno's left at Hinata (P4), Tanaka (P6) digs, the quick, 25-23. Every score, server and front/back row position holds.
- **Overlap.** "He served. The moment his hand hit the ball, Daichi slid over..." Daichi (P2) stays in front of Tsukishima (P1) and right of Sho (P3) until contact, which is when overlap is judged. Legal. "his hand" is Oikawa's ("He served."). The block bullet now says "only at Oikawa's contact with the serve". Prose and block agree.

### Findings
1. [prose] **Finding 1 (run-in template): fixed.** Ch 8 l.237 to 239 hands the paragraph over with ", and Tsukishima went back to serve" and then counts "His first serve... His second...". Attempt 2 ends the Daichi sentence at "22-20.", drops the hand-off and the first/next pair, drops "carried", and tells the overpass from Sho's own spot at the net ("Hinata, next to Sho at the net, jumped and hit it down"), which ch 8 could not. What is left in common is the order of events, and the block fixes that. It reads as plain telling, with no reaction line added. Accepted.
2. [prose] **Finding 2: fixed** with the suggested wording, "Tanaka served one point, 21-17, and put the next into the net, 21-18." The server is named, and both scores are on the page.
3. [volleyball] **Finding 3: fixed** in prose and block, as above.
4. [prose] **Finding 5: fixed with no words added.** "Sho closed his mouth. A captain had looked at his own team and known where the hole was." The words are identical to attempt 1, the block quote still matches, and the three-fragment run is now two paragraphs.
5. [imagery] **Optional, not blocking.** "dropped in on Seijoh's side" (l.73) repeats the end of ch 8's matching sentence ("fell on Seijoh's side") and l.65's "came straight back down on Seijoh's side". Also "came straight back over" (l.73) follows l.65's "straight into them. It came straight back down" eight lines earlier. "clipped the tape and dropped in." would remove both echoes. Optional; I would not reopen the chapter for it.
6. **Carried, unchanged.** Finding 4 ("barely spinning") is with the author. Findings 6 and 7 were optional, and the maker skipped them, which is allowed.

### Nothing new broke
In the changed lines: no dashes, no negative parallelisms, no tics; digits only in scores; no merged paragraphs beyond the join finding 5 asked for; no pronoun lost its noun ("this one" follows "Tsukishima served again"). The l.71 paragraph has two Tanaka sentences in a row ("Tanaka put Karasuno back on serve... Tanaka served one point..."). That is plain and fine for a routine stretch.
