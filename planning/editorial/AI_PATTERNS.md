# AI patterns: what to fix and how (Ganesh, Dec 10)

Ganesh, Dec 10: he keeps finding AI patterns in the chapters, and he also doesn't want good phrasing deleted just because it looks like one. This file is the full rule. Every maker, checker and rule file points here. It covers narration and dialogue in every chapter, interlude and notebook entry.

Scanner: `python3 -I planning/editorial/tools/aipatterns.py` (counts per chapter), `... show PATTERN [FIRST LAST]` (the lines), `... file PATH` (one draft). `lint.py` runs the same scan on a draft.

**When it runs (Ganesh, Dec 10).** Every time a chapter is revised, for any reason, the maker runs the scan on the whole chapter and fixes the real hits, and the checker reviews every hit (editorial-review 9a). Chapters nobody is revising are not swept in bulk, because a full sweep costs too many tokens. The exceptions were the Dec 10 sweeps of ch 1 to 52: turns, flip lines, "anyway", and the most repeated phrases.

## Read this first: the balance

1. **Judge the slot, not the word.** Before touching a line, ask what it does. If it carries a fact, a reason, a joke, a feeling the scene earned, or a character's voice, the meaning stays. Fix the shape by rewriting the line naturally. Never delete a line only because it matches a pattern, and never swap one word for a cousin and call it fixed.
2. **The repeated shape is the problem.** One "anyway" in a chapter is rarely what makes it read like AI. The same move every few pages is.
3. **Dialogue gets more room.** People really say "anyway", "here's the thing", "the good news is", "Still." Keep those when they sound like that character in that moment. Narration is where these patterns hurt most, and the scanner skips dialogue for most of them.
4. **Other rules win where they require wording.** The eye's "time seemed to slow" is the required way to describe it (grounded-eye rule), so it isn't a hedge. Continuity-protected lines stay; rephrase around them.
5. **Fixed means it reads naturally aloud.** A fix that leaves a line stiffer, vaguer or more clipped than before is worse than the pattern. Plain English and "never leave the reader guessing" still apply to every rewrite.

## Rule 1: the turn (Ganesh's first rule; the flip line is its best-known form)

**The pattern underneath.** A beat is built from two halves that point in opposite directions, and the second half exists to answer the first. First a negative (a lack, a rule, a cost, a failure, something that "wasn't"), then a positive that pushes back against it. Or the other way around: a positive, then a negative that cuts it down. The reader gets a little seesaw instead of an event.

Ganesh's reading (Dec 10): it's an advanced form of "not X but Y". The first half is the X, the second half is the Y.

**Why it keeps coming back.** Models are trained on writing where contrast reads as insight, so they attach a small reversal to ordinary beats to make them feel meaningful. When the marker word is banned, the same seesaw comes back with a different hinge. Ganesh caught exactly this on Dec 10: "had no idea. He wrote it down anyway." was "fixed" into "had no idea how to solve it. He copied it into his notebook like everybody else." The "anyway" was gone; the negative-then-compensating-positive shape was still there. So the check is on the shape, never on the hinge word.

**The shapes it takes:**
- The flip line: "...and a first year wasn't supposed to argue with one. Nagi was doing it anyway."
- Lack, then compensation: "He had no idea how to solve it. He copied it down like everybody else." / "It was small, and he said it anyway." / "The knee was fine. He let the water run anyway."
- Cost, then persistence: "It was just a wall. He turned his head anyway." / "The can had stopped being cold, and he kept it on his eyes."
- Expectation, then reversal: "He should have been tired. He wasn't." / "It shouldn't have worked. It did." / "Shoyo never had to look. But Shoyo was looking."
- Positive, then deflation: "He was fast. Not fast enough." / "It was a good set. Almost."
- The hinge words it hides behind: anyway, still, even so, all the same, though, but, yet, at least, instead, long after, kept (doing it), like everybody else, either way. With no hinge word at all, the shape still counts.

**How to write it naturally: one direction per beat.**
1. **Decide which half is the point, and keep only that half.** If the lack is the point (the joke is that a grown man has forgotten quadratics), say the lack and stop: "In math, the teacher wrote a quadratic on the board, and Nagi, with both lives' worth of school behind him, had no idea how to solve it." If the action is the point, say the action and drop the lack.
2. **Let the next real event carry the reaction.** "It was about a meter out. / The gym had gone quiet anyway." becomes "It was about a meter out." followed by the next paragraph, where Tanaka stops laughing. The reader sees the effect without a hinge.
3. **Cut the setup when the scene already shows it.** "He'd believed 4:30 a.m. was a rumor. / He got up anyway." loses the second line; the next paragraph already has him going downstairs.
4. **A real story turn stays.** If the turn is the event itself (he missed the first ball and dug the second; the plan failed and the score changed), that's plot, told in order. What goes is the decorative turn attached to a beat to make it feel deeper.
5. **Keep meaning that only the contrast carries.** If the whole point is a contrast nobody else sees (Suga's tiny hold that still produced a normal set), keep it, said plainly once.

**Quick test.** Cover the first half. Does the second half still say something? Then the first half may be decoration. Cover the second half. Does the first half need an answer? If it was only there to set up the answer, rewrite.

## Rule 3: repeated phrases (Ganesh, Dec 10)

When the same phrase keeps coming back, reading gets tedious. In this book the worst were stage business used as filler between lines: "went back to his spot" (48 times before the Dec 10 sweep), "with his arms folded" (33), "pushed his glasses up" (18), "bouncing on his toes" (16), "hands/elbows on his knees" (30), "Nagi thought about it" (15), "looked at his own hands" (14), "rubbed the back of his neck" (10), "came straight back down" (14), "with his whole body" (12) and the banned "for a long time" (15).

- Run `python3 -I planning/editorial/tools/aipatterns.py repeats` to see the book-wide list. The `file` mode flags any of those phrases in a draft.
- Purge the pattern, not the surface. If the gesture is filler, cut it; the dialogue or the next action carries the beat. If it means something, say the specific thing ("Asahi's ears went red" tells you he's embarrassed; "rubbed the back of his neck" for the fifth time tells you nothing).
- A signature gesture can stay where it matters (Tsukishima's glasses when his ears go pink; Ukai unfolding his arms as a signal), so it keeps its weight.
- Court geography (back row, end line, the other side of the net) repeats because volleyball needs it. The scanner skips it.

## Dialogue is never cut to fix a pattern (Ganesh, Dec 10)

If a spoken line carries a pattern ("You'll mop anyway."), rewrite it into a fuller line the character would really say ("First years mop every evening, Kiyose. That's not a trade."). Removing only the hinge word, or the whole line, is not a fix.

## Rule 2: the pattern list (merged and adapted for fiction)

This merges the old banned-tics list in `NEW_CHAT_PROMPT.md` with the list Ganesh shared (a Reddit post of the patterns Claude says it produces), cut down to what applies to a novel. Article-only items (whether-you're-X-or-Y openers, "modern", "In this article") are left out. Scanner column names are in brackets.

### A. Flips, pivots and reveals
- **The turn and the flip line** (Rule 1) [turn, flip, anyway_beat].
- **Negative parallelisms in any form** (old rule, still hard): "Not X. Y.", "X, not Y", "It wasn't X. It was Y.", concession then pivot, "didn't X, he Y" [negpar].
- **One-word pivot sentences**: "But." "Except." "Almost." "Still." "Mostly." A dramatic pause dressed as prose. Join it to the sentence it belongs to, or say the thing [pivot].
- **The colon reveal**: "The problem: Kageyama." "The catch: he'd have to jump." Write the sentence: "The problem was Kageyama." Better still, show the problem [colon_reveal].
- **Announcements and staged discovery** in narration: "Here's the thing", "The thing was", "The real question was", "The truth was", "It turned out", "Turns out". Just say it [announce].
- **The strawman**: "Everyone thought X. They were wrong." A belief raised only to knock it down [strawman].
- **Paired reveals**: "The good news... the bad news..." Fine from Ukai's mouth if that's how he'd say it; never as a narration template.

### B. Telling the reader what to think
- **Significance narration**: "That mattered.", "the part that mattered", "This was important because". Say what it was; the reader will feel why [significance].
- **Interest flags**: "somehow", "strangely", "oddly", "ironically", "surprisingly". Let the thing be strange without the label [flag].
- **The narrator explaining subtext or feelings** (old rule), and adverbs that name a feeling ("miserably", "warmly").
- **Instructing the reader's imagination** in narration: "Think of it as...", "Picture...". A coach can say it in dialogue [think_of].

### C. Hedges and softeners
- **Hedge stacking**: "seemed to almost", "a little bit somewhat". One hedge at most, and only when Nagi really can't tell.
- **"seemed to" / "appeared to"** when Nagi can see it plainly. If Akaashi thought before speaking, write "Akaashi thought about how to say it." (The eye's "time seemed to slow" is required wording and stays.) [hedge]
- **Softener sprinkle**: "a little", "slightly", "a bit", "kind of" on line after line.
- **Vague quantities**: "several", "a number of", "various". Nagi counts everything; when he would count, give the number [vague_qty].
- **Minimizers** in narration: "simply", "just" making a hard thing sound trivial.
- **Fake precision with a hedge**: "about 47 percent". Pick one: a real count or a plain estimate.

### D. Rhythm and structure
- **Anaphora bursts**: "Same hand. Same height. Same place." "No warm-up. No coach. No excuses." The rule of three in another outfit. Say it once, in one sentence [anaphora].
- **Lists of three for rhythm** rather than because there were three things.
- **Enumerating previews**: "There were three things wrong with the serve." Then the three. Start with the first one [preview].
- **Adjective doublets**: "flat and easy", "low and slow", "cold and patient", especially the same pair coming back chapter after chapter. Keep the adjective that does the work [doublet].
- **Participle openers** that delay the subject: "Looking at the board, Nagi..." Usually "Nagi looked at the board and..." reads better [ing_opener].
- **Runs of one-line stoic paragraphs**, strings of dramatic fragments, button endings, topper exchanges, mirrored replies, kids talking like writers (old rules).

### E. Objects with feelings
- "The gym held its breath", "the ball wanted to go cross", "the clock didn't care". Once in a long while is fine. Nagi's own body wanting something ("his legs wanted to go faster, so he let them") is a real feeling and can stay [object_wants].

### F. The old banned words and tics (unchanged, still hard)
- Words: delve, crucial, seamless, robust, vibrant, testament, highlight, leverage, showcase, enhance, tapestry, intricate, pivotal, realm, nuanced, meticulous, underscore, foster, embark, resonate, and the rest of the AI-word list in Ganesh's preferences [banned_word].
- Tics: "for a moment", "for a second", "for a while", "for a long time", "said nothing", "didn't say anything", "didn't look at", "without looking", "without turning", "very quietly", "filed", "Something in his chest", "That was all" [old_tic].

### G. The slot, not the word (the rule that holds the list together)
Ban lists decay because a banned word gets swapped for a cousin and the line stays just as fake. "For a moment" becomes "for a heartbeat". "Something in his chest" becomes "something in his throat". "It wasn't X. It was Y." becomes "Less X than Y." "He did it anyway" becomes "He did it regardless." All of these still fail.

So the check is on the slot the word fills. Ask what the line is doing:
- asserting weight or meaning without showing it,
- flipping an expectation for effect,
- filling a pause between lines of dialogue,
- naming a feeling the scene should show,
- explaining something the reader already saw.

If it's doing one of those and nothing else, it goes or gets real content, whatever word is in it. If it's also carrying a fact, a reason, a joke or a voice, rewrite it so that part stays.

## How the checker uses this

- Run the scanner on the draft and read every hit in context. A hit is a place to look, never a verdict.
- Quote each real problem, name what the slot is doing, and give a natural rewrite in the character's voice that keeps the meaning.
- Also list hits that stay and say why in a few words (plot fact, voice, required wording).
- A synonym swap counts as unfixed. Deleting a line that carried meaning counts as a new problem. Either is grounds to REJECT, the same as the pattern itself.
