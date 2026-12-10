# AI patterns: what to fix and how (Ganesh, Dec 10)

Ganesh, Dec 10: he keeps finding AI patterns in the chapters, and he also doesn't want good phrasing deleted just because it looks like one. This file is the full rule. Every maker, checker and rule file points here. It covers narration and dialogue in every chapter, interlude and notebook entry.

Scanner: `python3 -I planning/editorial/tools/aipatterns.py` (counts per chapter), `... show PATTERN [FIRST LAST]` (the lines), `... file PATH` (one draft). `lint.py` runs the same scan on a draft.

**When it runs (Ganesh, Dec 10).** Every time a chapter is revised, for any reason, the maker runs the scan on the whole chapter and fixes the real hits, and the checker reviews every hit (editorial-review 9a). Chapters nobody is revising are not swept in bulk, because a full sweep costs too many tokens. The one exception was the Dec 10 sweep of flip lines in ch 1 to 50.

## Read this first: the balance

1. **Judge the slot, not the word.** Before touching a line, ask what it does. If it carries a fact, a reason, a joke, a feeling the scene earned, or a character's voice, the meaning stays. Fix the shape by rewriting the line naturally. Never delete a line only because it matches a pattern, and never swap one word for a cousin and call it fixed.
2. **The repeated shape is the problem.** One "anyway" in a chapter is rarely what makes it read like AI. The same move every few pages is.
3. **Dialogue gets more room.** People really say "anyway", "here's the thing", "the good news is", "Still." Keep those when they sound like that character in that moment. Narration is where these patterns hurt most, and the scanner skips dialogue for most of them.
4. **Other rules win where they require wording.** The eye's "time seemed to slow" is the required way to describe it (grounded-eye rule), so it isn't a hedge. Continuity-protected lines stay; rephrase around them.
5. **Fixed means it reads naturally aloud.** A fix that leaves a line stiffer, vaguer or more clipped than before is worse than the pattern. Plain English and "never leave the reader guessing" still apply to every rewrite.

## Rule 1: the flip line (Ganesh's first rule)

**The pattern.** One sentence states a norm, rule, cost or expectation. Then a short line flips it for effect, usually ending on "anyway".

> *Senpai* was what a first year called an older student in his club, and a first year wasn't supposed to argue with one. Sho was doing it anyway.

Ganesh's reading: it's an advanced form of "not X but Y". The first sentence is the X (what should happen), the flip is the Y (what happened), and the pair exists to tell the reader "this is notable" instead of letting the scene show it.

**Other shapes of the same move:**
- "Nobody had asked him to. He did it anyway."
- "It was small, and he said it anyway."
- "This one wasn't his. He heard pieces anyway."
- "He should have been tired. He wasn't." / "It shouldn't have worked. It did."
- A standalone paragraph like "But Shoyo was looking." after a line about everyone else.
- "Which was the point." / "That was the problem." tacked on after a setup.

**Why it reads as AI.** The setup sentence often exists only to set up the flip. The flip is a drumbeat line, the same rhythm every time. And the narrator is explaining the social rule and then underlining that it got broken, which is telling the reader how to feel about it.

**How to write it naturally** (pick whichever keeps the meaning):
1. **Let the action carry it.** Show what he does and how the other person takes it. Tanaka's face, Daichi's pause or a laugh tells the reader a first year just pushed back. No narrator line needed.
   - Before: "It's 6:10, senpai." *Senpai was what a first year called... Sho was doing it anyway.*
   - After: "It's 6:10, senpai." Tanaka stared at him, then at the clock, then laughed. (Or whatever Tanaka would really do.)
2. **Give the real reason, tied to what he wants.** If the reader needs to know why he breaks the norm, say the want plainly: "Sho wanted the last twenty minutes of the gym, so he said it to Tanaka's face."
3. **Fold a useful fact into the action.** "He let the water run anyway." can become "He let the water run over the knee that was fine," if the point is the habit that isn't his.
4. **Keep plain "anyway" when it's information, not a punch.** "Kageyama served anyway." right after Daichi says "wait" is plot: the reader needs to know he ignored it. Keep lines like that, or join them to the next action so they stop sounding like a beat.

**Quick test.** Read the two sentences aloud. If the second sounds like a drumbeat, or if cutting the first loses nothing but the setup, rewrite.

## Rule 2: the pattern list (merged and adapted for fiction)

This merges the old banned-tics list in `NEW_CHAT_PROMPT.md` with the list Ganesh shared (a Reddit post of the patterns Claude says it produces), cut down to what applies to a novel. Article-only items (whether-you're-X-or-Y openers, "modern", "In this article") are left out. Scanner column names are in brackets.

### A. Flips, pivots and reveals
- **The flip line** (Rule 1) [flip, anyway_beat].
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
- **Hedge stacking**: "seemed to almost", "a little bit somewhat". One hedge at most, and only when Sho really can't tell.
- **"seemed to" / "appeared to"** when Sho can see it plainly. If Akaashi thought before speaking, write "Akaashi thought about how to say it." (The eye's "time seemed to slow" is required wording and stays.) [hedge]
- **Softener sprinkle**: "a little", "slightly", "a bit", "kind of" on line after line.
- **Vague quantities**: "several", "a number of", "various". Sho counts everything; when he would count, give the number [vague_qty].
- **Minimizers** in narration: "simply", "just" making a hard thing sound trivial.
- **Fake precision with a hedge**: "about 47 percent". Pick one: a real count or a plain estimate.

### D. Rhythm and structure
- **Anaphora bursts**: "Same hand. Same height. Same place." "No warm-up. No coach. No excuses." The rule of three in another outfit. Say it once, in one sentence [anaphora].
- **Lists of three for rhythm** rather than because there were three things.
- **Enumerating previews**: "There were three things wrong with the serve." Then the three. Start with the first one [preview].
- **Adjective doublets**: "flat and easy", "low and slow", "cold and patient", especially the same pair coming back chapter after chapter. Keep the adjective that does the work [doublet].
- **Participle openers** that delay the subject: "Looking at the board, Sho..." Usually "Sho looked at the board and..." reads better [ing_opener].
- **Runs of one-line stoic paragraphs**, strings of dramatic fragments, button endings, topper exchanges, mirrored replies, kids talking like writers (old rules).

### E. Objects with feelings
- "The gym held its breath", "the ball wanted to go cross", "the clock didn't care". Once in a long while is fine. Sho's own body wanting something ("his legs wanted to go faster, so he let them") is a real feeling and can stay [object_wants].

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
