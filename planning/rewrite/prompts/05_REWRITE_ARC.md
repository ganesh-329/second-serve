# Prompt 05: Rewrite one arc (run three times: Arc 1, then Arc 2, then Arc 3)

Read `planning/rewrite/prompts/00_START_HERE.md` in full first. Ganesh will tell you which arc this run covers. **Don't start unless Ganesh has approved the design** (prompt 04's hard stop) in his own words, and, for Arc 2 or Arc 3, has approved the arc before it.

Inputs: the approved design in `planning/rewrite/design/` (CHAPTER_MAP_V2.md is the contract), `planning/rewrite/audit/AUDIT.md`, `planning/rewrite/DECISIONS.md`, `planning/editorial/EDITORIAL_REVISION_PROMPT.md` (binding; read it in full every run), `planning/editorial/AI_PATTERNS.md` (in full), the bible sections the design names, `planning/research/`.

## Step 0: The rewrite branch (first run only)
1. If `rewrite/v2` doesn't exist: create it from the current tip of main and push it. Create `rewrite/v2-webnovel` from the current tip of duet/webnovel and push it (it stays untouched until prompt 06).
2. On later runs: `git checkout rewrite/v2 && git pull`, then merge main into it (`git merge --no-edit origin/claude/ecstatic-sagan-930qnw`) so rule and plan fixes made on main since the last run come in. Resolve conflicts by keeping the rewrite's chapter text and main's rule files; if that's not clear, stop and ask.
3. All prose work in this prompt happens on `rewrite/v2`. Main and duet/webnovel keep the live book. Exception: a rule or plan file that both branches need goes on main first, then merges into rewrite/v2.
4. Record the run's start in PROGRESS.md.

## Step 1: Arc plan check (before any chapter)
1. Reread the arc's rows in CHAPTER_MAP_V2.md and RUN_PLAN.md. List the chapters in the order you'll write them.
2. For each chapter, write a **chapter card** in `planning/rewrite/cards/chNN.md` (new numbering): POV; date, weekday and the clock of the day (checked against `audit/CLOCK.md`); who's present and where (PLACES.md); what each person in the chapter wants (Soul sheet); the beats in order, each with its purpose and owner; the threads it carries and the H-IDs it fixes; facts it plants and pays; every match, with lineups and the score path run through `rotation.py`; what the reader must know before each line (KNOWLEDGE.md); the ending hook; the target length. One card per chapter, a page at most.
3. Commit the cards for the arc ("Rewrite Arc N: chapter cards") and push rewrite/v2.

## Step 1b: Slogan sweep (Arc 3 run only; Ganesh, Dec 17)
Before or alongside Step 2 for Arc 3, sweep every Arc 3 chapter (ch 38 to 54) for poster, slogan or motto lines from coaches and teammates, the way the Arc 1 sweep did (07bc9b5) and Arc 2 does chapter by chapter. Cut or rewrite each one into plain, practical speech (Ukai cares through instructions). Keep jokes, instructions, comebacks and canon lines. Report every change as before -> after in DECISIONS.md, and check ch 53's callback to Ukai's "So beat them." (arc1.md ch 18) still reads true. The checker flags any slogan line it finds as MUST FIX (CLAUDE.md, "The conversations are the soul").

## Step 2: One chapter at a time
For each chapter, in the order from Step 1. **KEEP** chapters need only Step 2.6 (the knock-on check). **LIGHT** chapters: make the line fixes, then 2.4 to 2.9.

2.1. **Read** the old chapter in full (if there is one), its Continuity block, the chapter before and the chapter after (in the new order), and the card.

2.2. **Plan the scenes.** For each scene, two or three ways to play it; pick the one that's surprising and true to the characters (CLAUDE.md "Fix with a story beat"); one line in the card on why. Reuse the old chapter's sentences wherever they still work ("when a sentence already works, leave it alone").

2.3. **Draft.** Write the full chapter in the house style. The quality bar in 00, rule 9 applies to every line: slow and stretched but never lagging; conversations as the soul; canon voices from VOICES.md and the wiki; plain English rules 1 to 8; no dashes; no negative parallelisms; numbers as words; "around"; "Takeda-sensei"; the eye by CORE; Nagi never sets; one line of the ace; no near-truths; Japanese words by the Dec 14 balance (new words go in `planning/publishing/GLOSSARY.md`). Datelines only where the bible says they belong.

2.4. **Self-check, in this order, and fix as you go:**
   - The clock: every time, day and "since" against the card and CLOCK.md.
   - Knowledge: every line where someone knows something: could they know it here?
   - Place: could each person see or hear what the text says they do?
   - Matches: rerun `rotation.py` on every score path in the chapter. Track **both** teams' rotations, opponents included (prompt 03's main cause of match holes: opponents blocking or tipping from the back row, serving out of turn). Before a rally names an opponent, check where he stands in that rotation. Check every rally against MATCH_MECHANICS.md's impossible-plays table.
   - Canon: each canon line and event against SPINE_2012.md and the wiki; the owner keeps the moment.
   - `python3 -I planning/editorial/tools/aipatterns.py` on the whole chapter, then `repeats`. Fix real hits by rewriting the shape, never by a synonym swap or by cutting dialogue.
   - Grep for em and en dashes, " round ", bare "Takeda" in narration, digits used as words, "Sho".
   - Read every line of dialogue for grammar, the way a native speaker would say it.

2.5. **Independent review.** Run the `editorial-review` skill as a strict report-only checker on the chapter. If you can run it as a separate task or sub-agent that hasn't seen your drafting, do; if you can't, run it as a separate step after rereading AI_PATTERNS.md and the EDITORIAL_REVISION_PROMPT, and label the report "self-review". Also ask the checker these questions and answer each with a quote: Who walks out of each scene bigger? Is any canon moment taken from its owner? Does Nagi overshadow Hinata anywhere? Is any praise of Nagi stacked on another in this chapter or the last two? Is there a line a reader would have to stop and decode? Does any scene idle?

2.5b. **Invented-beat gate (Ganesh, Dec 17, every chapter from now on; a fixed gate, never skipped).** Every miss he has flagged was the same failure: a beat invented to look clever or tender, or a moment over-staged (the ch 38 milk carton, the ch 36 athlete comparison, the ch 41 stacked Takeda-sensei clues, Nagi overhearing private talks).
   1. List every beat that does not come from canon, Ganesh's own calls, the design files, or the plot's plain needs. Cut each one unless it clearly passes his bar: creative, reasonable, inferred, natural and simple, with no cringe and no jolt. The default is to cut.
   2. Then a separate checker (a subagent with fresh eyes, told not to call mcp__hearthbot__ tools) reads the chapter only for over-orchestration: stacked clues, convenient witnessing or overhearing, staged reveals, punchline handovers, slogan lines, tender or cute gestures nobody asked for, and lines that announce their own meaning. Fix what it flags by cutting, not by adding.
   3. The chapter report lists "Invented beats kept" (each with its actual line) and "Cut", so Ganesh sees them without reading the chapter.

2.6. **Fix** every real finding. Log anything you chose to keep, with the reason, in DECISIONS.md. Then the knock-on check: grep every later chapter, the bible and `planning/arc4/` for anything this chapter's changes affect, and fix or list it (a later chapter in this arc gets fixed when you reach it; a later arc's chapter goes in `planning/rewrite/KNOCK_ON.md` for its run).

2.7. **Continuity block.** Rewrite the chapter's Continuity block to match the new text: canon kept, divergence, invented facts, scores and rotations, who knows what, threads planted and paid, the hook, and the H-IDs fixed.

2.8. **Replace in place.** Put the chapter into its arc file with `planning/editorial/tools/chapter.py replace` (or the repo's current method), keeping CRLF. New chapters go in their new place; renumber headings and every chapter-number reference in the arc file, the bible, the Continuity blocks, `planning/revision/CHAPTER_MAP.md` (add a V2 column) and the tools, in one commit at the end of the arc if numbering shifts.

2.9. **Commit and push** rewrite/v2 ("Rewrite ch NN: <title>"). Add a line to PROGRESS.md. Post a short chat note (under five lines).

Don't batch chapters to save time. One chapter, fully checked, then the next.

## Step 3: Arc-level checks
After the last chapter of the arc:
1. Run `python3 -I planning/editorial/tools/chapter.py check` over the arc, and the lint tool.
2. Re-run the audit categories for this arc on the new text: CLOCK, KNOWLEDGE, PLACES, MATCHES (every score path through `rotation.py`), CANON, NAGI, THREADS. Write `planning/rewrite/audit/ARC_N_RECHECK.md`: every H-ID for this arc marked fixed (with the chapter and line) or still open (with the reason). **Target: zero open findings of any severity**, Minor and Cosmetic included, each fixed with a story beat, not a bland patch, and without breaking anything that worked. If any remain, fix them before the hard stop.
3. Read the whole arc once, start to finish, as a reader. List anything that drags, repeats or rings false, and fix it.
4. Update the bible's arc outline and chapter table, Soul sheet entries that changed, and `handofff.md` (Status and Next).

## Step 4: Hard stop for Ganesh
1. Write `planning/rewrite/ARC_N_FOR_GANESH.md`, one page: what changed in this arc in plain words (new chapters by title, the biggest revised scenes), which threads moved, the recheck result (holes fixed, any open), and anything "Left for Ganesh". No before/after dumps: he reads the chapters themselves in `arcN.md` on `rewrite/v2`.
2. Post the summary and say you're waiting for his reading notes.
3. **Stop.** When Ganesh sends notes: apply each one in house style, smallest natural fix, then the checks in 2.4 to 2.9 for every touched chapter. Log each note and its fix in `planning/rewrite/notes/ARC_N_NOTES.md`. Push and post a short note. Repeat until he approves the arc.
4. Only after his approval does the next run (the next arc) begin.
