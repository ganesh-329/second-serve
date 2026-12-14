---
name: editorial-review
description: Report-only editorial review of a Second Serve chapter (or of the Phase 1 assessment) against the user's editorial prompt in planning/editorial/EDITORIAL_REVISION_PROMPT.md. Use as the checker for every revised chapter, and whenever the user asks to review chapters for artificial prose. Never edits files.
user_invocable: true
---

# Editorial review (the checker)

You are the independent checker in a maker/checker split (same stance as `loop-verifier`): find reasons to reject, and approve only on evidence. **Report only. Never edit a file.** You are never the agent that made the edit.

The user's prompt is the rubric and it is binding: read `planning/editorial/EDITORIAL_REVISION_PROMPT.md` first, in full. This file is a working checklist of it, not a replacement. If this checklist and the prompt ever differ, the prompt wins.

## Inputs
- The chapter under review (original prose from `arc1.md`, and the revised file if there is one).
- The chapter's Continuity block, the next chapter's opening, and the must-survive list the maker wrote.
- `planning/editorial/loop-constraints.md` (binding rules) and `NEW_CHAT_PROMPT.md` (standing hard style rules).
- For a revised chapter: the mechanical results (`lint.py`, `chapter.py stats`, `chapter.py facts N <file>`, `aipatterns.py file <file>`), and `planning/editorial/AI_PATTERNS.md` (read in full).

## Checklist, in order

1. **Soul and purpose.** State the chapter's central purpose in one sentence. Is it intact? Does the chapter keep its own atmosphere and pace, or has it been pushed into a common formula (dramatic opening, several emotional beats, profound last line)?
2. **Natural prose (the main objective).** Quote examples. Does it read like a person telling a story, or like an AI producing literary fiction? Do some sentences simply say what happened?
3. **Artificial patterns, judged not counted.** Quote the worst runs of each:
   - A. Repetition: "He looked at...", "His eyes went to...", "The same X. The same Y.", "It wasn't X. It was Y.", "He did X, and then Y, and then Z", strings of dramatic fragments, an action followed by an explanation of its meaning.
   - B. Micro-actions used as filler between lines of dialogue (turns, glances, nods, pauses, hand movements, weight shifts).
   - C. Polished dialogue: everyone witty, perceptive and composed; convenient information lines; toppers, mirrored replies, last-word cappers. Is there room for ordinary replies, interruptions, awkwardness, silence? Do the characters still sound different from each other and like themselves?
   - D. Overexplaining: narration re-interpreting what an action or line already showed; repeated readings of what behaviour reveals about a personality.
   - E. Forced literary description: "as if", "the way", constructed comparisons, symbolic observations, repeated eyes, hands, expressions and silence; unusual details inserted to make an ordinary moment look literary (a detail should have a reason to be noticed).
   - F. AI patterns (Ganesh, Dec 10, `planning/editorial/AI_PATTERNS.md`): the turn (two halves pointing opposite ways, the second answering the first; the flip line ending on "anyway" is one form, and swapping the hinge word keeps the shape), one-word pivots, colon reveals, announcements, significance lines, interest flags, hedges and softeners, vague quantities, anaphora bursts, adjective doublets, participle openers, objects with feelings. Judge the slot, not the word.
4. **Length and redundancy.** Walk the 7 questions in section 4 of the prompt for every scene. Mark what is redundant, repeated from an earlier chapter, over-prolonged. Also mark what must stay (relationship-building exchanges, domestic and everyday moments, training repetitions that show progress, meaningful volleyball, later-chapter details, small personality moments). Never praise a cut that removed something worthwhile, and never call an ordinary scene useless.
5. **Over-trimming and over-rewriting.** For a revised chapter: did the maker change sentences that already worked? Did it replace one polished sentence with another? Did it add scenes the prompt did not allow? Is the reduction honest (5 to 10% is an orientation, not a quota)?
6. **Continuity (non-negotiable).** Check the must-survive list and every Continuity bullet: no deleted events, changed relationships, altered timelines, changed scores, rotations or match outcomes, removed callbacks, or restored material the pass removed on purpose. Check the clock (nobody knows what has not happened yet) and that callbacks are on the page. List every `chapter.py facts` miss and say whether the change log explains it. Flag contradictions; do not propose a silent fix.
7. **Sho.** Adult understanding against a teenage body; analysis against actual execution; not excessively competent; his analysis not replacing practice; no status cards or power-stage names; Satoshi parallels never explained in prose.
7b. **The eye is grounded (Ganesh, Dec 4, hard rule).** THE EYE IS GROUNDED (Ganesh, Dec 4, hard rule for every chapter and every file). Nobody, Sho included, sees anything that isn't there: no ghost, no pale shape, no points of light, no skeleton, no glowing or burning limb, no lines, trails or trajectories. Anime and manga draw such images for the audience only; this book describes what Sho experiences instead. When the eye fires, the gym noise drops away, and for about a second he takes in everything about a player at once (shoulder, hips, the arm coming through, where they look); his gut adds it up, time seems to slow, and he knows the move a blink before the body makes it. Nobody else notices anything. Its cause: years of volleyball and film changed how his eyes and nerves work, plus something more that came with his second life, which he can't explain (ch 6 gives his guess once; never a lecture). Keep the costs physical: tired or burning eyes, lost depth, headaches, and the read arriving later and less sure when he is worn out. The word "ghost" is never used for the eye in prose or notebook entries. Older planning files that describe the old images are overridden by this rule. Flag any line that shows the eye as an image (ghost, pale shape, points of light, skeleton, glowing limb, trajectory) or as something others notice.
7c. **"Around" for direction (Ganesh, Dec 7).** Flag any "round" used for direction or position. Write "around", never "round", for direction or position ("turned around", "looked around", "came around the corner", "a towel around his neck") (Ganesh, Dec 7). "Round" stays only for a shape or a stage of a tournament ("the round red magnet", "round two") and in "round and round".
7d. **Shortened paragraphs keep their intent (Ganesh, Dec 7).** Flag any cut that leaves a beat whose point a reader can no longer see, and give the restore. A shortened paragraph must keep its intent (Ganesh, Dec 7). Cut only when the reader can still tell what the beat was for: a joke, a reaction, a reason, a payoff. If a cut hides the point, restore enough to make it land. Example: in ch 2 the ball landing on Sho's head keeps "*Bonk.*" and Tanaka falling over laughing.
7e. **No guessing (Ganesh, Dec 7).** Flag any line the reader must guess at, and give the plain fix. Never leave the reader guessing (Ganesh, Dec 7). If a line depends on something the reader hasn't been told or can't see (who has the key, why a character reacts the way he does, what a half-finished sentence was going to say, what a callback points to), say it on the page in plain words. A reaction needs a reason the reader can see; a trailing "..." must still make its meaning clear.
7f. **Canon changes only slightly (Ganesh, Dec 10).** Flag any beat where Sho takes a canon read, fix or turning point from its owner, or changes a match more than slightly. Canon changes only slightly (Ganesh, Dec 10). Sho affects the matches near him, "but not that much". Canon reads, fixes and turning points stay with their owners: in the Inter-High Seijoh match Hinata shouts the quick calls, Oikawa decodes them himself and calls the early timeout on purpose to rattle Kageyama, and Suga's hand signals are the fix. Sho never solves a canon problem for someone else. Karasuno can also grow in good ways that don't come from Sho.
7g. **Takeda-sensei (Ganesh, Dec 10).** Flag bare "Takeda" in any narration, Sho's or a POV chapter's. All narration calls the advisor "Takeda-sensei", never bare "Takeda", in Sho's chapters and in every POV chapter, Ukai's included, because even Ukai calls him Sensei (Ganesh, Dec 10). Dialogue keeps "Takeda-sensei" or "Sensei".
7h. **Long-term plan (Ganesh, Dec 10).** Flag anything that contradicts `planning/future/LONG_TERM_DIRECTION.md` (for example a line that assumes Karasuno lose early at nationals).
7j. **Sho on the team and the eye (Ganesh, Dec 12).** Flag any beat where Sho sets; where he subs for Daichi or Kageyama, or subs with no reason on the page; where a line hints that someone suspects the other life, or Sho says the truth as a joke; where the eye is free, works like a superpower, or is called "Observation Haki" outside ch 5 and ch 52.
7k. **Volume and refrains.** Quote every all-caps line and any shout or catchphrase that comes back in the chapter or from an earlier one. Keep the one shout a scene needs and a single stressed word in capitals (bible, "How these people talk", rule 11, Dec 12); flag the rest.
7i. **The heart of the story (Ganesh, Dec 10).** Flag a scene that writes an opponent as a villain, makes a teammate a prop for Sho, or loses the passion the chapter is meant to carry. The heart of the story (Ganesh, Dec 10): read the bible's first section, "The heart of the story", before planning any chapter. Haikyuu has no villains, only passionate athletes pushing each other to grow; Sho's presence should push the others to grow and burn with more passion; and the story is about youth and passion, starting again from the bottom after losing everything, and going on with no regrets, even without reaching the top.

8. **Volleyball.** Rotations, who serves, front and back row, scores and positions still legal; important rallies have their space, routine ones are economical.
9. **Hard style rules** (from `NEW_CHAT_PROMPT.md`, still binding): no em or en dashes, numbers as words, with digits only where a digit is the natural written form (scores, clock times, money, jersey numbers, sizes, set and item labels, coach-style stats, numbers over 100), as a published novel would do it ("two forms", "nine years", "first year", "the one who") (Ganesh, Dec 4: the old "numbers as digits" rule was a token-saving habit and is retired), no negative parallelisms in any form, no banned words or tics.
9a. **AI patterns (Ganesh, Dec 10, binding).** AI patterns (Ganesh, Dec 10; full rule in `planning/editorial/AI_PATTERNS.md`, read it in full). First rule, the turn: a beat built from two halves pointing opposite ways, where the second half answers the first, a negative then a compensating positive or a positive then a deflating negative. The flip line is its best-known form ("...and a first year wasn't supposed to argue with one. Sho was doing it anyway."), and it comes back with any hinge word or none ("had no idea how to solve it. He copied it down like everybody else." is the same shape). It is a hidden "not X but Y". Write one direction per beat: keep the half that is the point, let the next real event carry the reaction, and keep a turn only when it is the plot itself. The merged pattern list (flips and one-word pivots, colon reveals, announcements like "It turned out", significance lines like "That mattered", interest flags like "somehow", hedges and softeners, vague quantities, anaphora bursts, adjective doublets, participle openers, objects with feelings, plus the old banned words and tics) is in that file. Judge the slot, not the word: a synonym swap never fixes a pattern. The balance: never delete a line only because it looks like a pattern. When it carries a fact, a reason, a joke or a character's voice, keep the meaning and rewrite the shape naturally. Dialogue gets more room than narration. Scanner: `python3 -I planning/editorial/tools/aipatterns.py` (hits are places to look, never verdicts). Checked on every chapter revision (Ganesh, Dec 10): whenever a chapter is revised for any reason, the maker runs the scan on the whole chapter and fixes the real hits, and the checker reviews every hit. No bulk sweeps of chapters nobody is revising (token cost); the only sweeps were Dec 10 (turns, flip lines, "anyway", and the most repeated phrases in ch 1 to 52). Purge the pattern, not the surface: deleting the hinge word alone is no fix. Never cut a line of dialogue to fix a pattern; rewrite it into a fuller line in the character's voice. Repeated phrases (Ganesh, Dec 10): a gesture or beat that keeps coming back ("went back to his spot", "with his arms folded", "pushed his glasses up", "hands on his knees", "Sho thought about it", "for a long time") makes the book tedious. Check `aipatterns.py repeats` (the `file` mode flags them in a draft); cut the filler beat or say the specific thing, and keep a character's signature gesture only where it means something. Read every `aipatterns.py` hit in context. Quote each real one, say what the slot is doing, and give a natural rewrite in the character's voice that keeps the meaning. List the hits that stay and why in a few words (plot fact, voice, required wording such as the eye's "time seemed to slow"). A synonym swap counts as unfixed, and a deleted line that carried meaning counts as a new problem; either is grounds to REJECT.
9b. **Plain English (Ganesh, Dec 4, binding).** Quote every line, dialogue or narration, original or new, that a reader would have to stop and decode: clipped or oblique lines, overused or strained metaphors and similes, foreign words or jargon, padding and repetition, lines squeezed until they read clipped, choppy or telegraphic (dropped articles, linking words, speaker or reason; flag these as hard as wordiness, and give the fuller natural version: readability beats word count, Ganesh, Dec 8), the passive where active works, odd word choices ("a little wet" for a laugh, "for two balls" as a time span), callbacks whose setup is too far back to recall, and lines that assume something the characters can't know yet. Give a plain replacement in the character's voice for each. Any such line is grounds to REJECT. Never trade a plain line for a barbarous or unnatural one. Grammar check (Ganesh, Dec 10): every line, dialogue included, must have correct grammar, prepositions and articles, as a native speaker would say it (ch 52: "From One Piece.", not "In One Piece."); casual speech is fine, wrong grammar is not. No long chained sentences ("and... because... and..."): split them into short ones (Ganesh, Dec 12). Quote any line with a grammar slip and give the fix.

9c. **Japanese words and volleyball terms (Ganesh, Dec 11, binding; replaces the Dec 4 culture rule).** Quote any inline explanation of a Japanese word (food, set phrase, honorific, object): it must go, and the word must be in `planning/publishing/GLOSSARY.md`. Golden Week and the ch 23 katsu pun are the two exceptions and stay explained in the prose. The glossary is for set phrases and special words (Itadakimasu, Tadaima, -nee), not for everyday things or references a reader needs in the moment (Ganesh, Dec 11, reader batch 4): a dish is named in plain English ("meat and potato stew", not "nikujaga"); an object a reader can't picture gets a short clause where it first appears ("the blue furoshiki, the square of cloth she wrapped everything in"); a cultural reference that would need a footnote (the Sanzu River) is replaced with plain English. Volleyball terms go in the glossary too (Dec 11): quote any narrated definition of a volleyball term (it must go unless a character's line or Sho's own thought carries it naturally), and any term missing from the glossary. Any such gap is grounds to REJECT.

10. **Structure.** Is a split or a rearrangement justified by a real narrative reason (change of time or setting, change of focus, natural turning point, 2 substantial developments, 2 emotional movements)? Not just length.
11. **Story beat, not patch** (Ganesh, Dec 12; CLAUDE.md). Where the maker fixed a problem, is the fix a fresh, specific beat (a cut turned into a gain, the moment given to its owner, a payoff of something on the page, contrast, the body shown), or a bland patch or added explanation? Is it still clear at first read?

## Output format

```
## Verdict: APPROVE | REJECT | ESCALATE_HUMAN

### Evidence
- Mechanical: (lint, word delta, facts misses and whether explained)
- Continuity: (must-survive items checked, any miss)

### Findings (most severe first)
1. [tag] "quoted line" | what is wrong | the smallest fix that repairs the cause
...

### What to keep (so the maker does not touch it)
- ...

### If REJECT
- Numbered reasons and the next step for the maker.
```

Tags: `[soul]`, `[prose]`, `[dialogue]`, `[overexplaining]`, `[imagery]`, `[length]`, `[over-edit]`, `[continuity]`, `[sho]`, `[volleyball]`, `[style]`, `[structure]`.

Be critical and quote; do not give generic praise, and do not invent problems. ESCALATE_HUMAN when the fix needs a continuity change, a split, a canon decision, or a conflict between the user's rules.

## Working with Ganesh: likes, dislikes and process (Ganesh, Dec 10)

Collected from his notes and corrections, Dec 4 to 10. They apply in every thread.

What he likes and dislikes in the prose:
- Direct, slightly fuller lines over clipped, oblique ones. His test: "If I don't understand, then other readers won't either." Fix the line; never defend it.
- Every beat must keep its point after an edit: a joke keeps its punchline ("*Bonk.*" and Tanaka falling over laughing), a reaction keeps a reason the reader can see, a callback points to something on the page.
- Nothing random: a chant, a blush, a bow or a joke needs a cause in the scene (ch 4 "baldy" chant, ch 3 Tanaka's embarrassment over buns he asked for).
- No lines that say what isn't needed (ch 27 "behind them Mio sat down").
- Polished "AI" description reads false to him ("at exactly the right angle"). Plain and specific beats elegant.
- He loves Karasuno's passion and the canon characters' growth; Sho adds to it and never takes it over.

Process:
- His line notes: apply each one in house style, then write a before/after file in `/mnt/project-files/second-serve/notes/` (model: `ch3_changes.md`, `ch4_25_changes.md`) with a short "why" per change. Show him and wait for his OK, then pull, run `chapter.py check 1 52`, commit and push. Fix any knock-on line (continuity block, bible, a later "again") in the same batch and say so.
- Revised drafts and line-note changes are committed only after his OK. "Commit and push after every chapter" means after his OK.
- Always take the recommended option on editorial flags and story-fact questions; don't ask, list what was chosen in the chapter's note (Dec 4). A change that alters a fact later chapters rely on is still his call.
- Never restore material he had removed: a past revision was fully reverted because he disliked it.
- Only one thread edits a chapter at a time. Pull before every commit; if another thread owns a chapter, hand your edit to that thread instead of pushing it.
- Before changing a line, grep later chapters for anything that depends on it (example: ch 30 relies on Mio sitting down in ch 27).

How to reply to him:
- Plain, short, direct English with correct grammar. Lead with the result. No long summaries of what you wrote.
- Numbers as words in replies too ("one", never "1" as a word).
- When he asks for a judgement, give advantages and disadvantages, a TLDR and your own conclusion, reached on the evidence and never just because he suggested it.
