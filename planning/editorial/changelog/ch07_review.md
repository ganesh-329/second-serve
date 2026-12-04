# Review: chapter 7 "Blue castle" (checker, report only)

Dec 4, 2026. Inputs: original prose extracted with `chapter.py extract 7`, `revised/ch07.md`, `revised/ch07_cont.md`, `changelog/ch07.md`. Rubric: `EDITORIAL_REVISION_PROMPT.md` (binding), `loop-constraints.md`, `NEW_CHAT_PROMPT.md`, Phase 1 ch 7 entry and the second read. Every change was read in a full diff of the original against the revision.

Number rule: the author retired "numbers as digits" during this review (now `NEW_CHAT_PROMPT.md` line 52 and `CLAUDE.md`). The coordinator says a separate mechanical number pass runs on ch 7 after this review, so this report makes **no digit-vs-word findings**. The one thing I checked is that each "1" the maker changed to "one" is a real pronoun or idiom. Every one of them is, and none of the counts became "one". That work is still correct under the new rule.

## Verdict: REJECT

The revision is sound: light, honest and well aimed. Continuity, scores and the volleyball are untouched. It fails on 2 defects that would go into `arc1.md` as they stand: a paragraph merge caused by a cut, and a pronoun the cut left without its noun. Both are one-line fixes. 2 cuts also took out working sentences, and I recommend putting them back.

### Evidence
- **Mechanical.** Prose 4,847 to 4,680 words (-3.45%), matching the change log. Lint: 10 `---` scene breaks flagged as dashes (false positive). "I'm not done. When..." flagged as a negative parallelism (false positive: Tanaka cutting Hinata off, the same as in the original). "one" flagged as spelled out (the old rule; ignore). No em or en dashes in the prose or the block. No banned words. Of the banned tics, only "He hadn't said anything about the 2nd set" appears, a variant of "didn't say anything". It was in the original and the Continuity block quotes the fact (see finding 7).
- **Facts.** `chapter.py facts 7` on the revision: 44/49 lines, 13/27 scores. On the original prose: 46/49, 13/27. The 2 extra misses are "Because of the 1 thing." and Ennoshita's "late on the 1st 1..." line, which differ only in the "one" spelling. `revised/ch07_cont.md` updates both, so they clear once the new block goes in. The other 3 line misses ("not their real setter", "You're the hole.", "So hide me.") quote ch 8 and ch 4 and were missing from the original too. The 14 missing scores were also absent from the original. Every miss is explained in the change log, and I confirmed each explanation.
- **Scores, servers, rotation.** All 13 scores on the page are unchanged (0-1 to 10-25). I recomputed the side-outs against the block's serve order (Kageyama, Tanaka, Tsukishima, Daichi, Sho, Hinata; Sho at P1 at the start). Hinata serves at 1-3 with Sho at P6. Tanaka is at P1 and Sho front left at 4-8. "Turned the rotation 4 times" falls at 5-10. Daichi is at P1 for 7-17, with Kageyama setting from the front row and Tsukishima in the back. Hinata serves at 10-24 with Sho at P6 and Kageyama at P2. Everything holds, and no rally sentence was changed.
- **Clock.** Monday after practice ("Today was receive drills"), then Tuesday on the bus, then the match. "On Saturday" and "On Friday, after practice" point back to ch 4 and ch 6 as before. Nothing new was added, so nobody knows anything early.
- **Continuity.** All must-survive items are on the page: the bun, the lineup, "Ha? Decoys hit", the corner lines, the bus, the corridor, number 4 "doesn't hurry" and the stairs, "I'm hitting harder than him today", the left-foot landing, the arm circles, Kageyama watching the doors, the sinks report, the no-number shirt, Kunimi's glance, set 1, the ace line, Tanaka's talk, the cap, the read, Daichi's look, "Use it." Ch 8 still opens cleanly: its "He hasn't used it yet" needs "Use it.", and its "legs still humming from set 1" needs the humming, which stays without the bell.
- **Callback grep.** I grepped arc1, arc2 and arc3 for every cut phrase: "Watch this", "half a sentence", "waiting for the question", "who stops him", "took his turn in their line", "folded the hem", "bell keeps humming", "face the net" (the other hit is Asahi, ch 13), "real Tanaka ball", "strange thing to say", "looked at Sho steadily", "mouth stayed a little open", "hands on their knees". Each hit is the ch 7 original line, apart from generic phrases used for other characters. No later chapter calls back a cut phrase.
- **Chapter numbers in the block (verified, 0 stale).** I checked each one against the arc files and `CHAPTER_MAP.md`. Ch 8 has "not their real setter" (arc1 l.3482) and the "That 1 was too high" apology. Ch 9 has Hinata's "Everybody on this side of the net is on your side!" (l.3967) and Oikawa's "jacket, which had no number" (l.4101). Ch 10 has "get it for 50" (l.4747). Ch 16 has #13. Ch 29 has Kunimi saving his legs, recalled with Ennoshita's set 2 line. The maker is right: nothing needs a number fix.
- **Ennoshita's "Mm." (author decision: thin it, keep the quoted use).** The bun-scene "Mm. Eat. It gets cold." stays, as the block quotes it. The 2nd "Mm." is cut. **"Use it." stands without it.** "Thank you, Ennoshita-san." goes unanswered while Daichi's look crosses the gym. Then Ennoshita picks up his bottle and says "Use it." The speaker is clear from the action, and the gap reads as Ennoshita deflecting thanks, which suits him better than the grunt did. No new words were put in his mouth.

### Findings (most severe first)

1. [over-edit] **Paragraph merge (required).** Revised lines 201 and 202: `...It was cooler when he said it."` is followed directly by `"He's wrong," Hinata said.` with no blank line. Cutting "He folded the hem and unfolded it." took the paragraph break with it, so the two paragraphs render as one. **Fix:** put back the blank line between the two paragraphs. The cut itself is fine, because "He pulled at the hem" already carries the beat.

2. [over-edit] **Pronoun without its noun (required).** Revised line 35: `His head came up again, slowly, a little at a time.` The previous paragraph is Kageyama talking, so "His" now reads as Kageyama's head. The cut "Hinata looked at him." was the noun. **Fix:** "Hinata's head came up again, slowly, a little at a time." This repeats "Hinata's head came up" and "Hinata's head went down again" from lines 27 and 31, and the repeat is the joke. Don't add the look back.

3. [over-edit] **A working texture line was cut (recommended: restore).** Revised line 57: "Sho sat there with his own bun going cold in his hand." The original ended "...and half a sentence still in his mouth." That phrase is plain and concrete. It tells you that his "Ennoshita-san, I..." was cut off, and the chapter's last exchange ("Thank you, Ennoshita-san.") finishes it. With the 2nd "Mm." gone, that frame matters more. It isn't a capper, so put it back as it was.

4. [over-edit] **A working plain sentence was cut (recommended: restore).** Line 173 lost "He took his turn in their line like everybody else." It's a plain sentence that simply says what happened, of the kind the prompt asks for. It also sets up "doesn't hurry": the best hitter in the gym waits his turn like everybody else. Nothing about it was artificial. Put it back.

5. [prose] **Daichi's speech is now a run of fragments (optional).** Line 81: "2nd to last. Every day since you came. I noticed. Seijoh will notice too, by the 2nd set. So will your legs. It's a practice match. That's what they're for. I'm finding out." Cutting the doubled simile and "He looked at Sho steadily." was right. But the speech now strings 8 short sentences together, and the turn from bad news to "It's a practice match" has no beat. It's within his flat captain's voice, so this isn't a blocker. If the maker wants a beat, the smallest one is a plain tag after "So will your legs.", with no look and no simile.

6. [structure] **The bench scene now ends on its italic line (optional).** Lines 226 to 228 end on *Don't play like you owe somebody.*, which is the more emphatic kind of scene ending. Before, it ended on the plain "Sho turned round to face the net." Cutting the contradictory hands-and-elbows postures was a real fix. Removing the plain last line, though, swapped a plain ending for a stronger italic one. Either version is acceptable.

7. [style] **A variant of a banned tic, left from the original (optional).** Line 420: "He hadn't said anything about the 2nd set." The Continuity block records the fact ("hasn't said anything about set 2"), but the prose wording can change, for example "He hadn't mentioned the 2nd set." The number pass may touch this line anyway, so it can be done there.

8. [prose] **Artificial patterns that survived (low; no action needed for approval).** Line 318: "Kageyama looked at his own hands, and then at Sho, and nodded once." is a look chain that ends the scene, and ch 8 repeats it ("Kageyama, who was looking at his own hands"). Line 290: "Sho went back to his spot and said it to himself twice." still ends its scene on a capper. Kindaichi's flat mouth is used twice, at lines 163 and 254 (the block lists it, so keep one). None of these is bad. They are the main remaining marks of an author shaping each moment, and the maker may leave them under "leave working sentences alone".

### Cuts I accept (so the maker doesn't put them back)
- "He seemed to have been waiting for the question since the bench." The instant answer and "I told him before I told you" already show it.
- Daichi's "said it the way he'd say the time" and "He looked at Sho steadily." The simile stays once, for Kageyama, where it fits his bluntness.
- Hinata's double "as if" on the bus, now "Hinata nodded hard." Plain and in voice.
- Tanaka's "Watch this." and the demonstration hit (Phase 1's recommendation). His boast still pays off at 1-3 with "HARDER THAN HIM." Tanaka's bouncing on his toes also went, a filler action. (His warm-up energy is a little thinner now. That's acceptable.)
- "His mouth stayed a little open." (a mouth tic). "Kageyama looked at him." before "Nobody knows who you are." "It was." Tanaka's "He turned his head." in the middle of his talk (borderline: it marked him turning to Hinata, but the speech carries that without it).
- The contradictory bench postures, and the bell simile (the humming stays).
- Ennoshita's "He wants to be the one who stops him." Kageyama's "He watches me. Every time." already shows why, nothing later calls it back, and Ennoshita's speech now ends on "Every time.", which echoes Kageyama.
- The scene break folded between the warm-up and the sinks report. The time is continuous and Phase 1 suggested it.
- The 2nd "Mm.", per the author's decision.

### What to keep (don't touch)
The Sakanoshita opening; "Aoba Johsai looked like money."; "It was the least sorry thing Sho had ever heard."; "Sho bowed. He didn't know what else to do with it."; the 7-17 rally with the jumps counted; "When he hit it, it stayed hit."; the head-hit scene; Tanaka's talk; the cap and the read; the ending as it now stands.

### Soul
The chapter's purpose (Sho is given the left wing and Daichi's reason for it; set 1 shows what his body can't do yet; Ennoshita's gift) is intact. So are its pace and atmosphere. No formula was imposed, no scene was added, moved or cut, and the reduction is honest. Sho stays within limits: he is late, lands on 1 foot, swings at air and gets his best ball dug. The read belongs to Ennoshita. There are no eye events, no status cards, and no Satoshi parallel explained in prose beyond the protected ace line.

### If REJECT: next step for the maker
1. Put back the blank line before `"He's wrong," Hinata said.` (finding 1).
2. Change line 35 to "Hinata's head came up again, slowly, a little at a time." (finding 2).
3. Recommended: restore "and half a sentence still in his mouth" and "He took his turn in their line like everybody else." (findings 3 and 4).
4. No Continuity change is needed. Re-run lint and facts and resubmit. Findings 5 to 8 are optional.

## Attempt 2 (Dec 4, 2026)

Inputs: original re-extracted with `chapter.py extract 7`, `revised/ch07.md`, `revised/ch07_cont.md`, the change log's "Attempt 2" section. I read a full token diff of the original against the revision (119 hunks) and sorted every hunk into a number conversion, an attempt-1 cut I already accepted, or an attempt-2 fix. Nothing fell outside those three groups. Number rule applied: `NEW_CHAT_PROMPT.md` (Dec 4), with ch 1 to 6 in `arc1.md` as the model ("first year", "three-meter line", "Four,").

## Verdict: APPROVE

### Evidence
- **Mechanical.** `lint.py`: only the 10 `---` scene breaks (false positive) and Tanaka's "I'm not done." (false positive, the same as in the original). Number words are no longer flagged, so lint matches the new rule. Prose 4,847 to 4,700 words (-3.0%). No em or en dashes, and no banned words.
- **Facts.** `chapter.py facts 7` (it reads the old block in `arc1.md`): 44 of 49 lines and 13 of 27 scores, the same misses as attempt 1. Two are the old block's digit spellings ("Because of the 1 thing.", "late on the 1st 1..."), and both clear with the new block. Three quote ch 8 and ch 4. The 14 scores were missing from the original too. I also checked every quote in the new `ch07_cont.md` against the revised prose. Its misses are the same set as the old block against the original, all caused by quotes that run across a dialogue tag. The five updated quotes are on the page word for word: "...it was four." (l.93), "Two sets. It's an away game." (l.133), "...jump for every one." (l.207), "Second to last... by the second set. So will your legs" (l.81) and "late on the first one and early on two of them... The one off his fingers was good." (l.427). The block's diff against the original has only those quote edits. The paraphrases keep their digits.
- **Scores.** The 13 scores in the prose are identical in order and value (0-1 to 10-25).

### (a) Attempt-1 findings
1. Fixed. The blank line before `"He's wrong," Hinata said.` is back (l.202).
2. Fixed. "Hinata's head came up again, slowly, a little at a time." (l.35). The noun is restored and no look was added back.
3. Fixed. "...and half a sentence still in his mouth." is back word for word (l.57).
4. Fixed. "He took his turn in their line like everybody else." is back word for word (l.173).
5. The tag reads naturally. `So will your legs," said Daichi. "It's a practice match.` gives the turn its beat, and "said Daichi" is the chapter's normal tag (l.43, l.153). No look and no simile were added.

### (b) Number pass
- Only number tokens changed. Every non-number hunk is one of the attempt-1 cuts accepted above or one of the fixes in (a).
- The conversions are right: counts, ages ("maybe twenty-six", "at twenty"), ordinals ("first year", "third trip", "sixth day"), durations ("three seconds", "twelve years"), "three-meter line" (as in ch 2 to 6), the jump count "That was one." to "That was four.", "twos and threes", "six on six" and "HIT YOU WITH ONE!" (caps kept).
- The digits left are all correct to keep: the 120, 100 and 240 yen prices, "a little after 6" (a clock time), jersey number 4 (eight times), every score and the chapter heading.
- The pronoun "one" survived the pass with no count turned back into a digit.
- The notebook line *Tanaka-kun: kind* is untouched, and the chapter has no other notebook entry. Italics, caps and paragraph breaks are intact.

### (c) Nothing new broke
- No dash or negative parallelism was added. The only tic is the old "He hadn't said anything about the second set" (l.421), which was optional finding 7 in attempt 1 and is still optional.
- No pronoun lost its noun.
- No paragraphs merged beyond attempt 1's accepted "He stopped. It was more words..." (l.301).
- The scene-break count is ten, which matches the one fold that was accepted.

### Findings (all optional, none blocking)
1. [style] "It was Monday, a little after 6" (l.23). The rule allows digits for clock times, and ch 9 uses the same form (`arc1.md` l.4619). A published novel would still write "a little after six" for a loose hour. Decide this once for the whole arc, not in ch 7 alone.
2. [style] Attempt-1 findings 6 to 8 still stand as optional, unchanged.

### What to keep
Everything listed under attempt 1, plus the four restorations and the plain "said Daichi" tag.
