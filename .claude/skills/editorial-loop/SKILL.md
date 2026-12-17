---
name: editorial-loop
description: The loop that carries out the Second Serve editorial pass: Phase 1 assessment, then (after the user approves the chapter map) one chapter per iteration through plan, build, test, reflect, improve with a separate checker. Use when running or resuming the editorial pass.
user_invocable: true
---

# Editorial loop

Full procedure: `planning/editorial/LOOP.md`. Binding rules: `planning/editorial/loop-constraints.md` (read it at the start of every run, as the `loop-constraints` skill requires). State: `planning/editorial/STATE.md`. Tools: `planning/editorial/tools/` (`python3 -I ... chapter.py stats | extract | replace | check | facts`, `lint.py`).

## Every run starts the same way

1. Read `loop-constraints.md` and `STATE.md`. If `paused: yes`, stop and say so.
2. Read `EDITORIAL_REVISION_PROMPT.md` again. Do not work from memory of it.
3. Decide the step from `STATE.md`:
   - `phase: 1`, assessment not started: run Phase 1, then stop (the approval gate).
   - `phase: 1`, assessment delivered: wait for the user's approval. Do nothing else.
   - `phase: 2`, `structure_approved: yes`: take the next `queued` chapter.
4. Tell the user what you are about to do before you change `arc1.md`.

## One chapter (Phase 2)

Plan, build, test, reflect, improve, deliver, in the order set out in `LOOP.md`:

- **Plan:** extract the chapter, read its Phase 1 entry and Continuity block and the next chapter's opening, grep later chapters for callbacks, write the must-survive list.
- **Build (maker):** the smallest edits that repair real problems. When a sentence works, leave it alone. No new scenes. Continuity additions only; contradictions go to `STATE.md` Flags. Use `systematic-debugging` when something fails: find the cause before changing text. Use the `minimal-fix` stance: the smallest change, never a rewrite for its own sake.
- **AI patterns (Ganesh, Dec 10):** AI patterns (Ganesh, Dec 10; full rule in `planning/editorial/AI_PATTERNS.md`, read it in full). First rule, the turn: a beat built from two halves pointing opposite ways, where the second half answers the first, a negative then a compensating positive or a positive then a deflating negative. The flip line is its best-known form ("...and a first year wasn't supposed to argue with one. Nagi was doing it anyway."), and it comes back with any hinge word or none ("had no idea how to solve it. He copied it down like everybody else." is the same shape). It is a hidden "not X but Y". Write one direction per beat: keep the half that is the point, let the next real event carry the reaction, and keep a turn only when it is the plot itself. The merged pattern list (flips and one-word pivots, colon reveals, announcements like "It turned out", significance lines like "That mattered", interest flags like "somehow", hedges and softeners, vague quantities, anaphora bursts, adjective doublets, participle openers, objects with feelings, plus the old banned words and tics) is in that file. Judge the slot, not the word: a synonym swap never fixes a pattern. The balance: never delete a line only because it looks like a pattern. When it carries a fact, a reason, a joke or a character's voice, keep the meaning and rewrite the shape naturally. Dialogue gets more room than narration. Scanner: `python3 -I planning/editorial/tools/aipatterns.py` (hits are places to look, never verdicts). Checked on every chapter revision (Ganesh, Dec 10): whenever a chapter is revised for any reason, the maker runs the scan on the whole chapter and fixes the real hits, and the checker reviews every hit. No bulk sweeps of chapters nobody is revising (token cost); the only sweeps were Dec 10 (turns, flip lines, "anyway", and the most repeated phrases in ch 1 to 52). Purge the pattern, not the surface: deleting the hinge word alone is no fix. Never cut a line of dialogue to fix a pattern; rewrite it into a fuller line in the character's voice. Repeated phrases (Ganesh, Dec 10): a gesture or beat that keeps coming back ("went back to his spot", "with his arms folded", "pushed his glasses up", "hands on his knees", "Nagi thought about it", "for a long time") makes the book tedious. Check `aipatterns.py repeats` (the `file` mode flags them in a draft); cut the filler beat or say the specific thing, and keep a character's signature gesture only where it means something.
- **Plain English (Ganesh, Dec 4):** every line, dialogue or narration, must be plain English a reader gets on the first pass: no overused figures of speech, everyday words a reader knows at once (a longer everyday word is fine when it reads more naturally), no padding or repetition, active voice, everyday English, and never barbarous or unnatural. Keep the small words that make a sentence flow and its meaning clear; never squeeze a line until it reads clipped, choppy or telegraphic; readability beats word count; if a line sounds stiff read aloud, rewrite it fuller and natural (Ganesh, Dec 8). Fix original lines that fail this too, plainly and in the character's voice. Grammar check (Ganesh, Dec 10): every line, dialogue included, must have correct grammar, prepositions and articles, as a native speaker would say it (ch 52: "From One Piece.", not "In One Piece."); casual speech is fine, wrong grammar is not. No long chained sentences ("and... because... and..."): split them into short ones (Ganesh, Dec 12).

- **Japanese words (Ganesh, Dec 11; updated Dec 14):** Don't pile Japanese words up (Ganesh, Dec 14, updates the Dec 11 rule): explain culture a reader needs in the moment, like Golden Week or the katsu pun, in a short, natural line the first time it appears; never explain honorifics or set phrases (-san, -nee, Itadakimasu), which go in the glossary only. never explain a Japanese word in the prose; add it to `planning/publishing/GLOSSARY.md` instead. Golden Week and the ch 23 katsu pun are the two exceptions. The glossary is for set phrases and special words (Itadakimasu, Tadaima, -nee), not for everyday things or references a reader needs in the moment (Ganesh, Dec 11, reader batch 4): a dish is named in plain English ("meat and potato stew", not "nikujaga"); an object a reader can't picture gets a short clause where it first appears ("the blue furoshiki, the square of cloth she wrapped everything in"); a cultural reference that would need a footnote (the Sanzu River) is replaced with plain English. Volleyball terms go in the glossary too (Dec 11); explain one in the prose only when a character's line or Nagi's own thought carries it naturally, never as a narrated definition.

- **The eye is grounded (Ganesh, Dec 4, hard rule):** THE EYE IS GROUNDED (Ganesh, Dec 4, hard rule for every chapter and every file). Nobody, Nagi included, sees anything that isn't there: no ghost, no pale shape, no points of light, no skeleton, no glowing or burning limb, no lines, trails or trajectories. Anime and manga draw such images for the audience only; this book describes what Nagi experiences instead. When the eye fires, the gym noise drops away, and for about a second he takes in everything about a player at once (shoulder, hips, the arm coming through, where they look); his gut adds it up, time seems to slow, and he knows the move a blink before the body makes it. Nobody else notices anything. Its cause (CORE, Dec 14): it came with the ball to the face in ch 1, along with Satoshi's memories. Nobody knows why, Satoshi never had it, and the book never explains it (ch 6 gives Nagi's guess once; never a lecture). What it works with is grounded: his IQ and vision, and eight years of reading tape as an analyst cum scout. Its cost is stamina and mental pressure: heavy legs, a tired head, and the read arriving later and less sure when he is worn out. In Arcs 1 and 2 his eyes also burn and lose depth while his body adjusts (ch 29, the doctor in ch 35, Ukai's hand-up rule); that strain fades through Arc 3, and the stamina and mental cost stays (Ganesh, Dec 17: keep the eye-strain beats). It never leaves him bleeding or out of a match, except the ch 29 nosebleed. The word "ghost" is never used for the eye in prose or notebook entries. Older planning files that describe the old images are overridden by this rule.
- **"Around" for direction (Ganesh, Dec 7):** Write "around", never "round", for direction or position ("turned around", "looked around", "came around the corner", "a towel around his neck") (Ganesh, Dec 7). "Round" stays only for a shape or a stage of a tournament ("the round red magnet", "round two") and in "round and round".
- **Shortened paragraphs keep their intent (Ganesh, Dec 7):** A shortened paragraph must keep its intent (Ganesh, Dec 7). Cut only when the reader can still tell what the beat was for: a joke, a reaction, a reason, a payoff. If a cut hides the point, restore enough to make it land. Example: in ch 2 the ball landing on Nagi's head keeps "*Bonk.*" and Tanaka falling over laughing.
- **No guessing (Ganesh, Dec 7):** Never leave the reader guessing (Ganesh, Dec 7). If a line depends on something the reader hasn't been told or can't see (who has the key, why a character reacts the way he does, what a half-finished sentence was going to say, what a callback points to), say it on the page in plain words. A reaction needs a reason the reader can see; a trailing "..." must still make its meaning clear.
- **Canon changes only slightly (Ganesh, Dec 10):** Canon changes only slightly (Ganesh, Dec 10). Nagi affects the matches near him, "but not that much". Canon reads, fixes and turning points stay with their owners: in the Inter-High Seijoh match Hinata shouts the quick calls, Oikawa decodes them himself and calls the early timeout on purpose to rattle Kageyama, and Suga's hand signals are the fix. Nagi never solves a canon problem for someone else. Karasuno can also grow in good ways that don't come from Nagi.
- **Takeda-sensei (Ganesh, Dec 10):** All narration calls the advisor "Takeda-sensei", never bare "Takeda", in Nagi's chapters and in every POV chapter, Ukai's included, because even Ukai calls him Sensei (Ganesh, Dec 10). Dialogue keeps "Takeda-sensei" or "Sensei".
- **Long-term plan (Ganesh, Dec 10):** Long-term results (Ganesh, Dec 10) live in `planning/future/LONG_TERM_DIRECTION.md`: in Nagi's 1st year Karasuno reach the Spring High final and lose it; his 2nd and 3rd years are planned there. Nothing a chapter says may contradict it. Don't build lore or chapters from it until Ganesh starts that work.
- **The heart of the story (Ganesh, Dec 10):** The heart of the story (Ganesh, Dec 10): read the bible's first section, "The heart of the story", before planning any chapter. Haikyuu has no villains, only passionate athletes pushing each other to grow; Nagi's presence should push the others to grow and burn with more passion; and the story is about youth and passion, starting again from the bottom after losing everything, and going on with no regrets, even without reaching the top.
- **Test:** `lint.py` (it includes the AI-pattern scan), `chapter.py stats` (word delta), `chapter.py facts N <file>`, then the checker: a separate report-only agent given the `editorial-review` skill, the revised chapter, the original, the must-survive list and the mechanical results. The maker never approves its own chapter.
- **Reflect and improve:** on REJECT, repair the cause and re-test. Maximum 3 attempts; then mark `escalated` and stop.
- **Deliver:** `revised/chNN.md` (the complete revised chapter) (a new pass makes the `revised/` folder again; the Dec 4 drafts in it were deleted on Dec 17) and `changelog/chNN.md` (significant cuts, structural changes, continuity adjustments, flags), update `STATE.md`, commit and push. In `per-chapter` mode stop for the user's OK, then `chapter.py replace N`, `chapter.py check`, update `handofff.md`, commit and push. Never open a PR.

## Speaking to the user

Plain, short, direct English. After each chapter: what changed (word delta, what was cut and why), what the checker found, what was flagged, what is waiting on them. Do not paste the chapter back into chat; give the path, and the change log.

## Do not

- Start Phase 2 without the user's own approval of the chapter map.
- Touch chapter 15 or later, `arc2.md`, `arc3.md` or the bible (except approved renumbering).
- Split or renumber without the user's OK on the list of affected files.
- Weaken a check or drop a Continuity bullet to get an APPROVE.
- Treat a quiet, ordinary scene as a useless one.

## Working with Ganesh: likes, dislikes and process (Ganesh, Dec 10)

Collected from his notes and corrections, Dec 4 to 10. They apply in every thread.

What he likes and dislikes in the prose:
- Direct, slightly fuller lines over clipped, oblique ones. His test: "If I don't understand, then other readers won't either." Fix the line; never defend it.
- Every beat must keep its point after an edit: a joke keeps its punchline ("*Bonk.*" and Tanaka falling over laughing), a reaction keeps a reason the reader can see, a callback points to something on the page.
- Nothing random: a chant, a blush, a bow or a joke needs a cause in the scene (ch 4 "baldy" chant, ch 3 Tanaka's embarrassment over buns he asked for).
- No lines that say what isn't needed (ch 27 "behind them Mio sat down").
- Polished "AI" description reads false to him ("at exactly the right angle"). Plain and specific beats elegant.
- He loves Karasuno's passion and the canon characters' growth; Nagi adds to it and never takes it over.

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

- Fix with a story beat, not a patch (Ganesh, Dec 12): see CLAUDE.md. Weigh two or three options for every fix and pick the surprising one that is true to the character; keep it clear and small.
