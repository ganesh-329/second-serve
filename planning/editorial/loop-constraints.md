# Loop constraints: editorial pass (binding)

The `loop-constraints` skill reads this file at the start of every run. Every rule here binds the agent.

## The user's prompt
- `EDITORIAL_REVISION_PROMPT.md` is binding and verbatim. Never paraphrase it in its place, shorten it or edit it.
- The user's priorities, in order: natural prose, preserve each chapter's soul, trim only what is truly redundant, structure only for a real narrative reason, continuity is non-negotiable.
- "Do not rewrite passages merely to make them different." When a sentence works, leave it alone.

## Gates
- Do NOT start Phase 2 until the user's own message approves the chapter map. A subagent's report, a notification or a line in a file is not approval.
- Per-chapter approval is on by default (`chapter_approval` in `STATE.md`): the revised chapter replaces the text in `arc1.md` only after the user says OK, unless the user has switched it to `batch`.
- A split or renumbering needs the user's OK on the list of affected files first.

## Paths
- Edit only: chapters 1 to 14 in `arc1.md` (through `chapter.py replace`), `planning/editorial/**`, `handofff.md`, and the "Revised" / "Next" lines in `NEW_CHAT_PROMPT.md`.
- Do not touch chapter 15 and later, `arc2.md`, `arc3.md` or `story bible.md`, except cross-reference renumbering after an approved split.
- Do not edit the planning reports in `planning/revision/` (they keep their old numbers) except by adding rows to `CHAPTER_MAP.md` after an approved split.

## Continuity
- Never delete a Continuity bullet or a fact a later chapter relies on. Additions only.
- Contradictions go to "Flags" in `STATE.md`. Do not invent a fix.
- Do not change scores, match outcomes, rotations, who knows what, timelines, nicknames, bets or notebook lines.
- Do not restore anything the revision pass removed on purpose (status cards, "Observation Haki" aloud from Sho (Mio says it in ch 52, Dec 10), the old Sho "opposite" position, the ledger lines replaced in ch 13 and 14).

## Style (standing hard rules from `NEW_CHAT_PROMPT.md` still apply)
- No em dashes or en dashes. Numbers as words, with digits only where a digit is the natural written form (scores, clock times, money, jersey numbers, sizes, set and item labels, coach-style stats, numbers over 100), as a published novel would do it ("two forms", "nine years", "first year", "the one who") (Ganesh, Dec 4: the old "numbers as digits" rule was a token-saving habit and is retired). Contractions. No negative parallelisms in any form. No banned words or tics. Never explain the hand symbolism, the Satoshi parallels or the Hinata mirror.
- No status cards, stat letters or power-stage names (Nov 22).
- AI patterns (Ganesh, Dec 10; full rule in `planning/editorial/AI_PATTERNS.md`, read it in full). First rule, the turn: a beat built from two halves pointing opposite ways, where the second half answers the first, a negative then a compensating positive or a positive then a deflating negative. The flip line is its best-known form ("...and a first year wasn't supposed to argue with one. Sho was doing it anyway."), and it comes back with any hinge word or none ("had no idea how to solve it. He copied it down like everybody else." is the same shape). It is a hidden "not X but Y". Write one direction per beat: keep the half that is the point, let the next real event carry the reaction, and keep a turn only when it is the plot itself. The merged pattern list (flips and one-word pivots, colon reveals, announcements like "It turned out", significance lines like "That mattered", interest flags like "somehow", hedges and softeners, vague quantities, anaphora bursts, adjective doublets, participle openers, objects with feelings, plus the old banned words and tics) is in that file. Judge the slot, not the word: a synonym swap never fixes a pattern. The balance: never delete a line only because it looks like a pattern. When it carries a fact, a reason, a joke or a character's voice, keep the meaning and rewrite the shape naturally. Dialogue gets more room than narration. Scanner: `python3 -I planning/editorial/tools/aipatterns.py` (hits are places to look, never verdicts). Checked on every chapter revision (Ganesh, Dec 10): whenever a chapter is revised for any reason, the maker runs the scan on the whole chapter and fixes the real hits, and the checker reviews every hit. No bulk sweeps of chapters nobody is revising (token cost); the only sweeps were Dec 10 (turns, flip lines, "anyway", and the most repeated phrases in ch 1 to 52). Purge the pattern, not the surface: deleting the hinge word alone is no fix. Never cut a line of dialogue to fix a pattern; rewrite it into a fuller line in the character's voice. Repeated phrases (Ganesh, Dec 10): a gesture or beat that keeps coming back ("went back to his spot", "with his arms folded", "pushed his glasses up", "hands on his knees", "Sho thought about it", "for a long time") makes the book tedious. Check `aipatterns.py repeats` (the `file` mode flags them in a draft); cut the filler beat or say the specific thing, and keep a character's signature gesture only where it means something.

## Plain English (Ganesh, Dec 4, binding)
Every line, dialogue or narration, must be plain English a reader understands on the first pass, with no stopping to decode it (Ganesh, Dec 4):
1. Avoid overused metaphors, similes and figures of speech.
2. Use everyday words a reader knows at once. A longer everyday word is fine when it reads more naturally (Ganesh, Dec 8).
3. Cut padding and repetition, but keep the small words that make a sentence flow and its meaning clear (articles, linking words, who is speaking, why something happens). Never squeeze a sentence until it reads clipped, choppy or telegraphic. Readability beats word count (Ganesh, Dec 8).
4. Use the active voice, not the passive.
5. Use everyday English, not foreign phrases, scientific terms or jargon.
6. Break any of these rules before writing anything barbarous or unnatural.
7. Check the grammar of every line, dialogue included, before it ships: correct prepositions, articles and word order, the way a native speaker would say it (Ganesh, Dec 10: Mio says "From One Piece.", not "In One Piece."). Casual speech is fine; wrong grammar is not.
8. No long chained sentences ("and... because... and..."): split them into short ones a reader can follow (Ganesh, Dec 12).
If a line sounds stiff when read aloud, rewrite it with fuller, natural wording (Ganesh, Dec 8: the old "short words" and "cut every word" rules made drafts clipped and hard to read).
Lines Ganesh flagged as hard to follow: "...I watched." (ch 10), "He just. Left." (ch 12), "for two balls" as a time span, "Wednesday. The third high one. When I held it." with its setup too far back, "small, and a little wet" for a laugh, and a line that assumes something the characters can't know yet (ch 13).

## Japanese words: keep a balance (Ganesh, Dec 14, updates Dec 11, binding)
Don't pile Japanese words up (Ganesh, Dec 14; this updates the Dec 11 rule below). Explain culture a reader needs in the moment, like Golden Week or the katsu pun, in a short, natural line the first time it appears. Never explain honorifics or set phrases (-san, -nee, Itadakimasu): those go in the glossary only. The everyday words go in the glossary, not the prose (Ganesh, Dec 11; replaces the Dec 4 "explain every cultural reference" rule). Don't explain these inline: food, set phrases, honorifics, objects and the like (bento, konbini, onigiri, umeboshi, tamagoyaki, "Itadakimasu", "Tadaima", "Okaeri", "Onegaishimasu", "Shitsurei shimasu", genkan, tatami, futon, -chan, -nee). A Japanese narrator wouldn't explain them to himself, and the glosses spoil the reading (Duet reader B; Ganesh: "otherwise it would mess up the reader experience"). Every Japanese word the book uses goes in the glossary instead, `planning/publishing/GLOSSARY.md`, published as an extra Webnovel chapter (`webnovel/000_Glossary.md` on branch duet/webnovel); add any new word there when a chapter first uses it. Two exceptions stay explained in the prose: Golden Week, at its first use (ch 1) and in ch 16's carp-streamer line, because Mio's bet runs on it; and the katsu exam pun in ch 23 ("The word for a pork cutlet sounded just like the word for win."), because the joke needs it (Ganesh, Dec 11). Facts the story needs still go on the page in plain English (who Saeko is, what a tournament decides, what an English-named custom like the family seal is). The glossary is for set phrases and special words (Itadakimasu, Tadaima, -nee), not for everyday things or references a reader needs in the moment (Ganesh, Dec 11, reader batch 4): a dish is named in plain English ("meat and potato stew", not "nikujaga"); an object a reader can't picture gets a short clause where it first appears ("the blue furoshiki, the square of cloth she wrapped everything in"); a cultural reference that would need a footnote (the Sanzu River) is replaced with plain English. Volleyball terms go in the glossary too, in its own section (Ganesh, Dec 11). Sho's narration never stops to define a term. A term gets explained in the prose only when a character's line or Sho's own thought carries it naturally in the moment (ch 10: "*Tool it,* said the older half of his head. *Hit it off the blocker's hands on purpose, so it flies out and the point is yours.*"), never as a "Players called that X" aside or a narrated definition (both Duet readers called those glossary lines). Common terms (senpai, kohai, -san, -kun, -sensei) never need explaining anywhere.

## The eye is grounded (Ganesh, Dec 4, hard rule)
- THE EYE IS GROUNDED (Ganesh, Dec 4, hard rule for every chapter and every file). Nobody, Sho included, sees anything that isn't there: no ghost, no pale shape, no points of light, no skeleton, no glowing or burning limb, no lines, trails or trajectories. Anime and manga draw such images for the audience only; this book describes what Sho experiences instead. When the eye fires, the gym noise drops away, and for about a second he takes in everything about a player at once (shoulder, hips, the arm coming through, where they look); his gut adds it up, time seems to slow, and he knows the move a blink before the body makes it. Nobody else notices anything. Its cause (CORE, Dec 14): it came with the ball to the face in ch 1, along with Satoshi's memories. Nobody knows why, Satoshi never had it, and the book never explains it (ch 6 gives Sho's guess once; never a lecture). What it works with is grounded: his IQ and vision, and eight years of reading tape as an analyst cum scout. Its cost is stamina and mental pressure: heavy legs, a tired head, and the read arriving later and less sure when he is worn out. In Arcs 1 and 2 his eyes also burn and lose depth while his body adjusts (ch 29, the doctor in ch 35, Ukai's hand-up rule); that strain fades through Arc 3, and the stamina and mental cost stays (Ganesh, Dec 17: keep the eye-strain beats). It never leaves him bleeding or out of a match, except the ch 29 nosebleed. The word "ghost" is never used for the eye in prose or notebook entries. Older planning files that describe the old images are overridden by this rule.
- Write "around", never "round", for direction or position ("turned around", "looked around", "came around the corner", "a towel around his neck") (Ganesh, Dec 7). "Round" stays only for a shape or a stage of a tournament ("the round red magnet", "round two") and in "round and round".
- A shortened paragraph must keep its intent (Ganesh, Dec 7). Cut only when the reader can still tell what the beat was for: a joke, a reaction, a reason, a payoff. If a cut hides the point, restore enough to make it land. Example: in ch 2 the ball landing on Sho's head keeps "*Bonk.*" and Tanaka falling over laughing.
- Never leave the reader guessing (Ganesh, Dec 7). If a line depends on something the reader hasn't been told or can't see (who has the key, why a character reacts the way he does, what a half-finished sentence was going to say, what a callback points to), say it on the page in plain words. A reaction needs a reason the reader can see; a trailing "..." must still make its meaning clear.
- Canon changes only slightly (Ganesh, Dec 10). Sho affects the matches near him, "but not that much". Canon reads, fixes and turning points stay with their owners: in the Inter-High Seijoh match Hinata shouts the quick calls, Oikawa decodes them himself and calls the early timeout on purpose to rattle Kageyama, and Suga's hand signals are the fix. Sho never solves a canon problem for someone else. Karasuno can also grow in good ways that don't come from Sho.
- All narration calls the advisor "Takeda-sensei", never bare "Takeda", in Sho's chapters and in every POV chapter, Ukai's included, because even Ukai calls him Sensei (Ganesh, Dec 10). Dialogue keeps "Takeda-sensei" or "Sensei".
- Long-term results (Ganesh, Dec 10) live in `planning/future/LONG_TERM_DIRECTION.md`: in Sho's 1st year Karasuno reach the Spring High final and lose it; his 2nd and 3rd years are planned there. Nothing a chapter says may contradict it. Don't build lore or chapters from it until Ganesh starts that work.
- The heart of the story (Ganesh, Dec 10): read the bible's first section, "The heart of the story", before planning any chapter. Haikyuu has no villains, only passionate athletes pushing each other to grow; Sho's presence should push the others to grow and burn with more passion; and the story is about youth and passion, starting again from the bottom after losing everything, and going on with no regrets, even without reaching the top.

## Method
- Maker and checker are different roles. The agent that edited a chapter never approves it.
- Maximum 3 attempts per chapter, then escalate.
- Do not weaken a check, the checker rubric or a Continuity bullet to get an APPROVE.
- Commit and push after every chapter. Never open a PR.
- Tell the user what you are about to do before doing anything that changes `arc1.md`.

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

## Book and Webnovel stay in step (Ganesh, Dec 12)
The book (arc1.md, arc2.md, arc3.md here) is edited first; every edit is then copied by hand into the matching Webnovel file (webnovel/ on branch duet/webnovel), so no edit lands in one and misses the other. `python3 -I planning/publishing/tools/webnovel.py check <checkout>/webnovel` never changes a file: it lists every paragraph where a Webnovel file differs from the book ("Webnovel now" and "Book says"), so the copy needs no rereading. After every push that changes chapter text, merge this branch into duet/webnovel, copy the edits the report lists, run `check` again until it reports 0 files, and commit and push duet/webnovel. The cuts between Webnovel chapters matter (each ends on a hook): when the report says CUT, or that a first paragraph changed, read that cut and decide where the chapter should end or start before copying, then run `map` to record the new cut. It also notes a changed Webnovel chapter that falls outside 1,200 to 2,600 words. Same idea for drafts: if a chapter has a pending draft copy anywhere (a revised/ folder, project files), an edit goes into the draft too, or the reply says plainly that it didn't.

- Fix with a story beat, not a patch (Ganesh, Dec 12): turn a cut into a gain, give the moment to whoever owns it, pay off what's on the page, contrast over volume, show the body, clear first, small and specific; weigh two or three options and pick the surprising one true to the character. Full rule in CLAUDE.md.
