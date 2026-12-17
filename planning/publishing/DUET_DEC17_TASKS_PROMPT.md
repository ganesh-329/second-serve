# Duet task list, Dec 17: Second Serve maintenance and prep for Arc 4

You're working on "Second Serve", a Haikyuu!! reincarnation webnovel, in the GitHub repo ganesh-329/second-serve. Work through the steps below in order, start to finish, without waiting for me. Each step says exactly what to read, what to do and what you may change. Wherever there's a choice, you make it: pick the option that best fits the rules here and the story, apply it, and record it (see ground rule 6). Don't skip a step, don't merge steps, and don't do anything a step doesn't ask for. Stop and tell me only if git refuses something (ground rule 2), a merge conflicts, or a step truly can't be done as written.

## Ground rules (apply to every step)

1. **Branches.** There are two working branches.
   - `claude/ecstatic-sagan-930qnw` ("main" below): the book (arc1.md, arc2.md, arc3.md), the bible and every rule and planning file. All edits start here.
   - `duet/webnovel`: the same files plus `webnovel/`, the 99 published Webnovel chapters, and `reviews/chatgpt/` (my own review records; leave them alone).
   - Never push to any other branch. Never create a branch, except the two backup branches in Step 8. Never open a pull request.
2. **Never** force-push, rebase, reset, revert, cherry-pick, squash, amend a pushed commit or delete a branch. The only merge you may run is the one in Step 6 (main into duet/webnovel). If git asks for anything else to get a push through, stop and tell me.
3. **Pull before every commit** (`git pull` on the branch you're on). Other sessions push to these branches.
4. **One task per commit.** Plain commit messages that say what changed, for example "Arc 4 power system: rewritten to match the Dec 14 CORE". No AI co-author or attribution lines.
5. **Line endings.** arc1.md, arc2.md, arc3.md and most rule files use CRLF. Keep each file's existing line endings: read and write with Python using `newline=''`, and never let an editor convert them. The Webnovel files use LF.
6. **Decide and record.** You make every call yourself. Write each one, with the options you weighed and why you chose, in `planning/maintenance/2026-12-17/DECISIONS.md` as you go, so I can read and reverse any of them later. Two limits: never change a story fact (an event, a score, who knows what, a canon outcome) beyond what a step asks for, and never delete anything that holds the only copy of a decision or fact. Log those as "Left for Ganesh" in DECISIONS.md and move on.
7. **Never fabricate.** Don't invent sources, numbers, quotes or test results. When you didn't check something, say so.
8. **Report as you go.** After each step, post a short note in this chat: what you did, the commit hash, and anything that needs me. Keep it under ten lines.

## Step 0: Set up and check the latest commits

1. Clone the repo (or fetch if you already have it) and check out both branches.
2. Record the latest commit hash and message on each branch.
3. List every commit since Dec 12 on both branches: `git log --since=2026-12-12 --format='%h %ad %an %s' --date=short` on each. Read the full diff of every commit made by Ganesh Krishna (on Dec 16 there are: "Align active instructions with December 14 CORE" on both branches, "Add repository cleanup audit" on both, and the `reviews/chatgpt/` records on duet/webnovel). Note what each one changed.
4. Compare every file outside `webnovel/` and `reviews/` between the two branches: `git diff --stat origin/claude/ecstatic-sagan-930qnw origin/duet/webnovel -- . ':!webnovel' ':!reviews'`. Expected result: no differences, apart from this prompt file (`planning/publishing/DUET_DEC17_TASKS_PROMPT.md`), which is only on main. List any others you find.
5. Read, in this order: `CLAUDE.md`, `NEW_CHAT_PROMPT.md`, `handofff.md`, `planning/PROJECT_INSTRUCTIONS.md`, the CORE section at the top of `story bible.md` (Dec 14, Sho and the eye; it wins over every older eye rule), `planning/future/LONG_TERM_DIRECTION.md`, `planning/arc4/BRIEF.md`, `REPO_CLEANUP_AUDIT.md`.
6. Create the folder `planning/maintenance/2026-12-17/` on main. Write `README.md` there with the two commit hashes, the commit list from item 3 (one line each), and the result of item 4. Commit and push ("Dec 17 maintenance: starting point").
7. Post your Step 0 note and go straight on to Step 1.

## Step 1: Check the cleanup audit (report only, change nothing)

`REPO_CLEANUP_AUDIT.md` was written by ChatGPT on Dec 16. Check every row in its three tables against the actual repo. My own quick check, as a starting point (verify each one yourself; don't copy my verdicts):

| Audit item | My quick check |
|---|---|
| planning/arc4/BRIEF.md has old status cards, stages, old chapter refs | Correct. Line 46 still carries a full status card and "Field map Lv1". |
| planning/arc4/05_power_system.md lines 14, 24, 224, 289 to 307 | Correct: "Full awakening Lv1", "about 3 clean reads per set", a status card sample. Handled in Step 2. |
| planning/arc3/05_power_system.md superseded | Probably correct; check what unique facts it holds. |
| handofff.md line 71 (ch 43 clinic, "adapted like any muscle", "June was 100") | Check against ch 43 as it stands after the Dec 14 fixes. |
| story bible heights and Satoshi's reach 345 vs 330 | Heights look consistent (187 April, 188 July, 190 nationals). The 330s I found in the bible are other things (a planned chapter's porch light). Check for any real 330 reach left. |
| PENDING_PASSES.md lists passes already done | Partly out of date: its status line already says both passes ran on Dec 12. Check what's genuinely still open. |
| planning/automation/RUN.md | Already marked FINISHED at the top. Probably nothing to do. |
| planning/editorial/STATE.md | Correct: says "Last updated Dec 4, phase 2". Stale. |
| planning/editorial/tools/__pycache__/ | Correct: two compiled cache files are tracked in git. Safe to delete. |
| Archive planning/reviews/full_review/ and eye_and_sho/ | Risky. Live files point into them: the bible cites full_review's DECISIONS.md, PENDING_PASSES.md and handofff.md send readers to eye_and_sho/design.md, and the open training research to-do (Step 3) lives only in eye_and_sho/design.md. |
| Archive planning/editorial/changelog/ | Risky. Continuity blocks in arc1.md and arc2.md cite changelog/plain_english_13-19.md. |
| Archive planning/editorial/revised/ | Old intermediate drafts. Deleting them removes the risk of an edit landing in a stale draft. Check that nothing live points to them. |
| planning/revision/ | Keep CHAPTER_MAP.md; the old reports are history. |
| DUET_*_PROMPT.md | Completed prompts; harmless to keep. |
| "Do not merge branches merely to synchronise documentation" | Clashes with the workflow in NEW_CHAT_PROMPT.md step 10 and CLAUDE.md, where main is merged into duet/webnovel after every chapter edit. Flag it. |

For every row:
1. Open the file and the exact lines it names. Quote what's there.
2. For any path proposed for archiving or deleting, search the whole repo on both branches for references to it (`git grep -n "<path or file name>"` on each branch). List every reference with file and line.
3. Give a verdict: **Correct**, **Partly correct** or **Wrong**, with one or two sentences of evidence.
4. Give a recommendation: **Delete**, **Keep**, **Fix in place** (say what), or **Extract then delete** (say what moves where, and which references must be updated first).

Rules for the recommendations:
- Never recommend deleting a file that a live file still points to, unless you also list each pointer and its replacement.
- Deleting is safe in the sense that git keeps every old version. Broken references are the real cost, so count them.
- Everything the audit doesn't mention but you find stale or duplicated goes in a short "Also found" list.

Save it as `planning/maintenance/2026-12-17/CLEANUP_CHECK.md`, commit and push. **Don't delete, move or edit anything in this step;** the deletions happen in Step 8, after the other work. Post a short summary and go on to Step 2.

## Step 2: Rewrite planning/arc4/05_power_system.md to match the Dec 14 CORE

1. Read the CORE section at the top of `story bible.md` in full, and every other eye rule in `CLAUDE.md`, `NEW_CHAT_PROMPT.md` and `planning/PROJECT_INSTRUCTIONS.md`. CORE wins over all of them and over everything older.
2. Read `planning/arc4/05_power_system.md` in full, plus `planning/arc4/BRIEF.md`, `07_training.md` and `08_continuity.md` for what depends on it.
3. Make a list of every statement in 05_power_system.md and sort it into three groups:
   - **Keep:** training measurements, reach and jump numbers, injury and knee rules, anything a later chapter or plan file relies on, as long as it agrees with CORE.
   - **Rewrite:** anything about the eye or the map that's useful but phrased in the old way (read budgets like "3 clean reads per set", "on command", growth by counts).
   - **Remove:** status cards, stat letters, named stages ("Full awakening", "Conditioned", "Lv1", "Field map Lv1"), and anything CORE contradicts.
4. Rewrite the file so it reads as one current plan. Keep its section structure where it still makes sense. Keep the dated override banner at the top, updated to say the file now follows CORE (Dec 14) as of Dec 17. Facts must match CORE exactly: the eye came with the ball to the face in ch 1, Satoshi never had it, it's unexplained; it costs stamina and mental pressure; before nationals it sometimes doesn't come even when he asks; active control comes only at nationals; the ch 29 nosebleed is the one exception; no images of any kind.
5. Do the same for every line `REPO_CLEANUP_AUDIT.md` flags in `planning/arc4/BRIEF.md` (the status card on line 46, the stages, the old chapter references). Change only those lines.
6. Search the rest of `planning/arc4/` for the removed terms (`git grep -n -i "status card\|Lv[0-9]\|awakening\|Conditioned\|Field map\|clean reads" planning/arc4`). Fix each live use the same way. A line inside a dated "overridden" banner that only names the retired terms is fine; leave it.
7. Save a short changelog of what you kept, rewrote and removed as `planning/maintenance/2026-12-17/POWER_SYSTEM_CHANGES.md`.
8. Commit and push ("Arc 4 power system and brief: match the Dec 14 CORE"). Post your note and go on.

## Step 3: Training research for Sho

The to-do (Ganesh, Dec 12) is in `planning/reviews/eye_and_sho/design.md`, near line 512. Read it. It asks for a sourced reference file for Sho's plans: jump and approach; reach; hang time; safe strength work for a growing teenager; landing and knee care; serves; blocking; receive; recovery; food for growth (practical food for a 15 to 17 year old athlete in Japan: rice, protein, timing); the Japanese high-school season.

1. Read `planning/arc4/02_ace_science.md` and `planning/arc4/07_training.md` first. They already hold some research with tags like `[web: URL]`, `[memory]`, `[estimate]`. Don't repeat what's there; build on it and correct it where your sources disagree.
2. Search the web. Prefer primary and expert sources: sports-science papers and reviews, national federations (FIVB, USA Volleyball, the Japan Volleyball Association), youth strength and conditioning position statements (NSCA, UKSCA, the American Academy of Pediatrics), sports dietitians and Japanese sources for the school season and food. Check publication dates.
3. Write `planning/arc4/11_training_research.md`. For each topic: the main facts in plain English, what they mean for Sho (a 15-year-old, 187 to 190 cm, growth plates still open, a past life that tore an ACL at 20), concrete numbers where they exist, and the source for every fact. Tag every fact `[web: URL]`, `[memory]` (known but not checked this session), `[estimate]` or `[unsure]`. Never present a guess as a fact.
4. End the file with a short list: where a current chapter or plan file says something these sources contradict (quote it with file and line). Don't change those files.
5. In `planning/reviews/eye_and_sho/design.md`, change the to-do line's "Not started." to "Done Dec 17: planning/arc4/11_training_research.md." Change nothing else in that file.
6. Commit and push ("Arc 4: training research for Sho"). Post your note and go on.

## Step 4: Draft the chapter changes (proposals only)

Three changes to story text. In this step you draft them and choose; Steps 5 and 6 apply them.

**How the book and the Webnovel files fit together.** The Webnovel chapters on duet/webnovel are the book's chapters cut into shorter pieces, with the prose copied word for word. `planning/publishing/tools/webnovel_map.tsv` lists every Webnovel file, its book chapter, and the opening words of its first and last paragraphs. Every cut ends on a hook, so the first and last paragraphs of a Webnovel chapter matter.

**4a. Trim WN 009 (book chapter 4).**
- The target: WN 009 from about 2,574 words down to about 2,340, by trimming the matching stretch of book chapter 4. Count words with `len(text.split())` on the Webnovel file, heading included (the same way `webnovel.py` counts).
- An earlier session saved a trim as a patch outside the repo. You can't reach it, so draft your own.
- How to trim: cut padding, repeated beats and lines that re-explain what a scene already shows. Keep every plot beat, every score, every line a later chapter relies on (check ch 4's Continuity block and search later chapters for any line you cut), every joke and every character's voice. Never cut dialogue to save words; rewrite a line fuller only if it needs fixing. Don't touch the first or last paragraph of WN 009 unless the trim really needs it; if it does, say so, because that moves a cut.
- Follow the style rules (below). A cut that leaves a paragraph unclear or choppy is worse than no cut.

**4b. WN 089's ending.** It ends on a quiet bedtime paragraph ("Sho lay with his aching fingers folded on his chest ... and didn't count anything at all."). A Webnovel chapter must end on something the reader wants answered, never on a quiet wrap-up. Draft two or three options for a stronger last beat, using what's already in the chapter (prefer moving the cut or trimming the tail over writing new prose). For each option say which lines change and where the cut sits. Then choose the best one.

**4c. A short Ushijima beat at the end of WN 099** (the last chapter of Arc 3, book chapter 52). Draft two or three options: a few lines, no new scene, that point toward Arc 4 and Shiratorizawa without explaining anything. Then choose the best one. Read `planning/arc4/BRIEF.md`, the bible's Arc 4 outline and `planning/future/LONG_TERM_DIRECTION.md` first, so nothing contradicts the plan (Ushijima and Shiratorizawa are the Spring High prelim final; Sho never sets; the eye follows CORE; nobody suspects his other life). Check ch 52's Continuity block and the in-story clock: nobody can know what hasn't happened yet.

**Style rules for every drafted line.** Read and follow: "Plain English", "Japanese words", "Style rules", "Lessons from my corrections" and "Working with Ganesh" in NEW_CHAT_PROMPT.md; "Fix with a story beat, not a patch" in CLAUDE.md; all of planning/editorial/AI_PATTERNS.md. In short: plain everyday English that reads well aloud; no em dashes or en dashes; no "not X but Y" shapes in any form, including the turn (a negative half answered by a positive half); numbers as words except scores, times, money and jersey numbers; contractions; "around", never "round", for direction; nothing that leaves the reader guessing; a long sentence is fine if it's easy to follow, split only the ones that tangle.

**Write the proposals** in `planning/maintenance/2026-12-17/CHAPTER_PROPOSALS.md`. For every change give:
- the book file and chapter, and the Webnovel file;
- **Old:** the exact text, copied character for character from the arc file, long enough to be unique in it;
- **New:** the replacement;
- the word count of the Webnovel chapter before and after;
- whether it touches the first or last paragraph of a Webnovel chapter (a cut).

Run `python3 -I planning/editorial/tools/aipatterns.py file <a draft file holding your New text>` and fix any real hits. Commit and push the proposals file ("Dec 17: chapter proposals for WN 009, 089 and 099").

Record your choices in DECISIONS.md (with the options you turned down), post a short summary in the chat, and go straight on to Step 5.

## Step 5: Apply the chosen chapter changes to the book

Apply the options you chose in Step 4, exactly as written in CHAPTER_PROPOSALS.md.

1. On main, pull. For each chosen change, open the arc file with Python (`newline=''`), confirm the Old text appears exactly once, replace it with the New text, and write it back. If Old appears zero times or more than once, stop and tell me.
2. If a change alters a fact listed in that chapter's Continuity block, update the block to match. If it alters something a later chapter relies on, drop that part of the change and log it as "Left for Ganesh".
3. Add a line to `handofff.md` under a "Dec 17" entry: which chapters changed and why, one line each.
4. Commit and push one commit per chapter ("Ch 4: trim (WN 009 to about 2,340 words)" and so on).

## Step 6: Copy the same changes into the Webnovel files

1. Check out duet/webnovel and pull.
2. Merge main into it: `git fetch origin claude/ecstatic-sagan-930qnw && git merge --no-edit FETCH_HEAD`. This is the only merge you may run. If it reports conflicts, stop and tell me; don't resolve them yourself.
3. From the repo root of the duet/webnovel checkout, run `python3 -I planning/publishing/tools/webnovel.py check webnovel`. It never changes a file. It prints, for each Webnovel file that differs from the book, the paragraph as it is now ("Webnovel now") and as the book has it ("Book says").
4. Copy each change it lists into the right Webnovel file by hand, exactly as the book has it. Keep the file's LF line endings and its title line.
5. If the report has a CUT line (a change touched the first or last paragraph of a Webnovel chapter), apply it the way the chosen proposal says, then run `python3 -I planning/publishing/tools/webnovel.py map webnovel` to record the new cut, and check that `planning/publishing/tools/webnovel_map.tsv` changed only in the rows you expected.
6. Run `check` again. Repeat until it says "0 Webnovel files differ from the book".
7. Commit and push duet/webnovel ("Webnovel: WN 009 trim, WN 089 ending, WN 099 Ushijima beat").
8. If `map` changed `webnovel_map.tsv`, switch back to main, pull, copy the same file there, commit and push ("Webnovel map: new cut after WN ..."), so both branches carry the same map.

## Step 7: Upstream files must not contradict each other

"Upstream" means the files that steer every future session: the CORE section of `story bible.md` and the rest of the bible's live rules, `CLAUDE.md`, `NEW_CHAT_PROMPT.md`, `planning/PROJECT_INSTRUCTIONS.md`, `handofff.md`, `planning/arc4/BRIEF.md`, `planning/future/LONG_TERM_DIRECTION.md`, `planning/future/PENDING_PASSES.md`, `planning/editorial/loop-constraints.md`, `planning/editorial/AI_PATTERNS.md`, `REPO_CLEANUP_AUDIT.md`, and every `SKILL.md` under `.claude/skills/`.

1. For each topic below, collect what each upstream file says (quote it, with file and line), then compare:
   - the eye (origin, cost, when it comes, control, nosebleed, images, the word "ghost");
   - Sho's role (ace being built, never sets, who he subs for, never excessively competent, spotlight and private talks);
   - no near-truths, and "in a past life" said once (ch 2);
   - Satoshi's facts (analyst years, height, reach, number, Osaka and Sendai, the knee);
   - heights and reach (Sho 187 in April, 188 in July, 190 at nationals; canon's reach scale);
   - chapter numbering (Arc 1 ch 1 to 19, Arc 2 20 to 36, Arc 3 37 to 52, Arc 4 53 to 74);
   - the story calendar (canon's 2012) and the Arc 4 calendar;
   - Japanese words and the glossary; volleyball terms;
   - the style rules (dashes, negative parallelism, numbers as words, "around", AI patterns, chained sentences, shouting);
   - startup reading order and which old files are history, not required reading;
   - the book and Webnovel workflow (edit the book first, copy to Webnovel, `webnovel.py check`, merging main into duet/webnovel), including the audit's "do not merge branches merely to synchronise documentation";
   - approval rules (what needs my OK before pushing).
2. Write every contradiction to `planning/maintenance/2026-12-17/UPSTREAM_CHECK.md`: the topic, both quotes with file and line, their dates, which one is current and why.
3. Fix the clear ones on main: where one side is newer and dated (CORE, Dec 14, beats everything older about the eye; otherwise the later dated decision wins), change the older text to agree. Change only the contradicting words, keep each file's line endings, and keep a dated override banner where a file is history.
4. Where the dates are missing or the two are equally new, choose the version that agrees with CORE, the chapters as they stand and the most recent handofff.md entry, fix the other to match, and record it in DECISIONS.md. Where the fix would change a story fact, don't fix it; log it as "Left for Ganesh".
5. If any of these files differ between the branches after your fixes, bring duet/webnovel up to date with the Step 6 merge procedure (merge main into duet/webnovel, then `check` must still say 0).
6. Commit and push ("Upstream files: remove contradictions (Dec 17)"). Post your note.

## Step 8: Cleanup

1. Before deleting anything, push a backup of each branch as it stands: `git push origin claude/ecstatic-sagan-930qnw:backup/before-dec17-cleanup` and `git push origin duet/webnovel:backup/before-dec17-cleanup-webnovel`. These create new branches and are the only branch creation allowed in this run. If either push fails, skip the deletions and tell me.
2. Delete only what Step 1 marked **Delete** or **Extract then delete**. Never delete the book, the Webnovel files, the bible, the glossary, anything under planning/arc4/ or planning/future/, the publishing tools and map, CHAPTER_MAP.md, or anything a live file still needs. For each path: first update every live reference to it (point it at the file that now holds that information, or remove the pointer if nothing is needed), then delete with `git rm -r`. If a decision or fact lives only in a file you're deleting, move it into the right live file first and say where.
3. For `__pycache__`: `git rm -r --cached planning/editorial/tools/__pycache__`, then add a `.gitignore` at the repo root with `__pycache__/` and `*.pyc` (or add those lines if one exists).
4. Run `git grep -n` for every deleted path name on both branches. The result must be empty apart from historical commit messages and dated history notes. Fix any live reference that's left.
5. Commit on main ("Cleanup: remove ... Dec 17"), push, then bring duet/webnovel up to date with the Step 6 merge procedure. Leave `reviews/chatgpt/` on duet/webnovel untouched.

## Step 9: Finish

1. Update `handofff.md` on main: a "Dec 17" line listing what was done in Steps 2 to 8, with commit hashes, and what's still open. Make sure its "Next" line is still true.
2. Run the two final checks and paste their output in your last message:
   - from the duet/webnovel checkout, `python3 -I planning/publishing/tools/webnovel.py check webnovel` (must say 0);
   - `git diff --stat origin/claude/ecstatic-sagan-930qnw origin/duet/webnovel -- . ':!webnovel' ':!reviews'` (must be empty).
3. Commit and push. Send me one short final message in plain, simple words: what's done, the commits, and the "Left for Ganesh" items.

## Not in this run

- My read-through of the novel: I'm doing it myself. Don't start any manuscript review.
- The CORE upstream change and the reach scale: already pushed.
- The Mio balcony trim: parked for Arc 4.
- Arc 4 chapters: none get written in this run.
