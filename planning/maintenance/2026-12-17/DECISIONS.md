# Dec 17 maintenance: decisions

Every call made during the Dec 17 run, with the options weighed and why. Any of them can be reversed. Items marked **Left for Ganesh** were not changed because they would alter a story fact or delete the only copy of a decision.

## Step 0
- **Commit attribution.** The harness asks for an AI co-author line on commits; Ganesh's own rule (ground rule 4, CLAUDE.md, NEW_CHAT_PROMPT.md) says no AI attribution lines. His rule wins: every commit in this run has a plain message only.
- **Branches.** The session was set up to develop on `claude/project-thread-ryurka`. Ground rule 1 says never push to any branch except the two working branches (and the two Step 8 backups). Chosen: push only to `claude/ecstatic-sagan-930qnw` and `duet/webnovel`.

## Step 1: cleanup audit check

- Deletions marked for Step 8: only `planning/editorial/revised/` (stale Dec 4 drafts, no live pointer) and the tracked `planning/editorial/tools/__pycache__/` (plus a root .gitignore). Options weighed: archive more of the history folders the audit lists, or delete only what nothing live needs. Chose the narrow set: full_review, eye_and_sho and changelog hold the only copies of decisions or are cited by the book's Continuity blocks, so removing them would break pointers or lose facts.
- STATE.md and PENDING_PASSES.md: fix in place, not delete. Both have many live pointers; PENDING_PASSES holds the only copy of the reader threads list and Ganesh's Dec 11 eye messages.
- handofff.md lines 70 and 71: only "16 days" is stale (the book says 9 since the Dec 14 calendar change); the clinic wording still matches ch 43. Fix in Step 7.
- Audit line "Do not merge branches merely to synchronise documentation": it conflicts with Ganesh's Dec 12 rule (CLAUDE.md, NEW_CHAT_PROMPT step 10). His older own rule plus today's prompt win; reword the audit line in Step 7.
- Generic loop skills (budget-negotiator, install-loop, loop-budget, loop-triage) unused by any rule file: kept; removing tooling is his call, not cleanup. Listed in CLEANUP_CHECK.md.

## Step 2: Arc 4 power system and brief

- **Which source wins where 05 and the bible disagreed** (Sho's minutes in the final, where the "1 more" falls, Kakugawa, the knee date, set 3 score, 189 Nov or Oct). Options: keep 05's numbers and flag them, or follow the bible. Chose the bible, because the bible says its Arc 4 outline wins over the reports, and Ganesh's Dec 12 and Dec 14 calls are already in it.
- **Name for the prelims map.** Options: keep "Field map Lv1", or use the bible's "the full map". Chose "the full map", because levels are retired and the bible already uses it.
- **Map imagery** (board, dots, paused screen). Removed, because CORE and the Dec 4 hard rule say nobody sees anything that isn't there. The map is written as knowledge.
- **Stat letters across all Arc 4 reports**, not only 05 and BRIEF. The task asked for live uses of the listed terms; stat letters are the same retired system (Nov 22), so the plain-word fix was applied wherever one was live. No story fact changed: each letter became the plain skill it stood for.
- **08_continuity *188. Aug.*** changed to *188. Jul.*, matching the bible, arc3 and Ganesh's Dec 12 height call. This corrects a planning note; no chapter changed.
- **BRIEF line 65 "Use digits for numbers"** left for Step 7, because the audit did not flag it for Step 2.
- **Source-list mentions of "Status card plan"** left, marked retired. They record what the report authors read, and removing them would change history.

## Step 3: training research

- **Scope.** Options: a full survey repeating 02 and 07, or a file that adds only what is new and corrects what is wrong. Chose the second, as the task asked ("build on and correct them, don't repeat them"). Topics 02 already covers well (youth strength safety, the knee moment, the shoulder, the 12-week gains) are pointed to, not rewritten.
- **The 3rd-year reach.** The 345 target is kept as Ganesh set it. The file only notes that it needs a jump touch of about 86 to 93 cm at about 192 cm, more than Satoshi's, so it should land late in the 3rd year. That is a planning note, not a change to his call.
- **Net height.** The JVA rulebook read today is the 2026 edition. The file says plainly that the 2012 rule may differ.
- **Contradictions** in 02 and 07 are listed in section 13 and left unchanged, as the task says.
- **design.md.** Only "Not started." was changed, to "Done Dec 17: planning/arc4/11_training_research.md.". The file is CRLF and was written with newline=''.
- Running aipatterns.py touched a tracked .pyc file; that change was discarded with git restore (not committed). The cache is removed in Step 8.

## Step 4: chapter proposals

- **WN 009 target.** Reached 2,358, 18 over "about 2,340". Every further cut took dialogue, a score or a joke, so I stopped. Narration only was cut; the Dec 15 held trim was not reused because it cut a "Sorry, Tsukki" line.
- **WN 009, Tanaka's quick line** kept: it is his voice, and the glossary may not cover the term yet.
- **WN 009, Sho seeing Kageyama's face** dropped, so that moment stays Kageyama's (CORE: some private moments happen without Sho).
- **WN 089 ending.** Options: move the cut back one scene, end on Hinata deciding, or write a new line. Chose moving the cut: no new prose, and WN 089 ends on "Karasuno hadn't won a game all week." The Webnovel tool keeps each file inside one book chapter, so the futon scene moves from the end of book ch 47 to the start of ch 48, word for word, with its Continuity line. Ending on Hinata would need Tanaka's sleep-talk moved or cut (dialogue is never cut).
- **WN 099 Ushijima beat.** Options: one *SHO 2* line, a line after the magnet, or Sho keeping the newspaper square. Chose the *SHO 2* line: no new scene, uses what is on the page, and keeps the magnet as the arc's last image. Left out "Left-handed", because the Arc 4 plan has Sho meet the left-handed spin on court.
- **Knock-on:** ch 52 Continuity and planning/arc4/06_soul.md line 23 (SHO 2, page 1) get *Ushijima.* in Step 5.

## Step 5: applied to the book

- **Two cuts from the proposal were put back while applying ch 4.** "said Kageyama's name, quietly" (without it, the shouting stops for no reason the reader can see) and "Tanaka tied it at 10-10, and Kageyama served an ace into the corner" (without it the score jumped from 9-9 to 10-11, and the ch 4 Continuity block lists both). WN 009 ends at 2,376 words, 36 over "about 2,340". I chose a clear rally over the last 36 words.
- **Ch 4 Continuity:** "Satoshi jumped 68 cm" corrected to 86 cm, matching the prose (Ganesh's Dec 14 call), and the 12-12 and 13-12 note now says those rallies are told in one line.
- **Ch 47 and 48:** the futon scene moved with its Continuity line; ch 48's first Continuity line says the chapter opens on night 7.
- **Ch 52:** *Ushijima.* added to page 1 of *SHO 2* in the prose, the ch 52 Continuity block and planning/arc4/06_soul.md line 23.
- **Commits:** 2dc4535 (ch 4), 4b6bace (ch 47 and 48), 811127b (ch 52), bdd5267 (handofff). `chapter.py check 1 52`: round trip OK.

## Step 6: Webnovel

- **Merge:** main into duet/webnovel, no conflicts (4266627). Edits copied by hand into WN 009, 089, 090 and 099 (f6b723b).
- **The cut after WN 089.** Options: end WN 089 on "Karasuno hadn't won a game all week." and open WN 090 on the futon scene (the book's new ch 47/48 boundary), or keep the futon scene at the end of WN 089. I chose the first: it is what the Step 5 move was for, and WN 089 now ends on its hook. `map` recorded it; the map was copied back to main (af61005). Word counts: WN 009 2,376; 089 1,239; 090 1,658; 099 2,503. `check`: 0 files differ.
- **Missed knock-on, fixed:** the Ushijima line also belonged on page 1 of SHO 2 in planning/arc4/08_continuity.md and BRIEF.md, and handofff's ch 52 line had "*188. Aug.*" where the book says "*188. Jul.*" (2507f8e).

## Step 7: upstream contradictions

- Full table in `UPSTREAM_CHECK.md`. Fifteen contradictions fixed on main; one left for Ganesh (eye burn in Arcs 1 and 2).
- **Eye burn sentence.** Options: put it back in NEW_CHAT_PROMPT to match CLAUDE.md and the bible, or take it out of CLAUDE.md and the bible to match NEW_CHAT_PROMPT. I took it out: Ganesh's own Dec 16 commit removed it, which is the latest dated decision, and it agrees with CORE's "stamina and mental pressure". The chapters and the bible's growth table were left alone (story facts).
- **Old wording kept as history** where it is a dated record of his words (LONG_TERM_DIRECTION Dec 12 note, the audit's sync sentence): a bracketed dated update was added instead of rewriting his text.
- **08_continuity.md "16 days":** outside the Step 7 file list, but it states a book fact the Dec 14 calendar changed. Fixed the three state lines; left the old Nov fix note at line 207 as history.
- **Not changed:** retired stage names inside old arc3/ and revision/ banners (they quote the retired names on purpose); CLAUDE.md's finished editorial section.

## Step 8: cleanup

- **Backups pushed first:** `backup/before-dec17-cleanup` at e978dcf (main) and `backup/before-dec17-cleanup-webnovel` at bbd4fae (duet/webnovel). Both on GitHub before anything was deleted.
- **Deleted:** `planning/editorial/revised/` (22 Dec 4 drafts and a `.gitkeep`) and the two tracked files in `planning/editorial/tools/__pycache__/` (untracked only). Root `.gitignore` added with `__pycache__/` and `*.pyc`. Nothing else was marked Delete or Extract then delete in Step 1.
- **Grep after deleting, both branches.** What remains: changelogs and checker reviews from Dec 4 (records of that pass), the finished RUN.md, STATE.md's ledger (history banner), full_review records, the DUET prompts, the Step 1 check and this file, the audit's own table, and arc2.md 3894, which already says the ch 26 draft "does not exist". Two live procedure lines name `revised/chNN.md` as where a new pass saves its drafts (editorial-loop SKILL.md, LOOP.md). They point to an output folder, not to the deleted drafts. I added a short note that a new pass makes the folder again, and kept the lines, because they still describe the procedure.

## Step 9: handofff

- **Where the Dec 17 line went.** Options: extend the existing Dec 17 chapter-changes bullet, or add a second Dec 17 bullet under it. I added a second bullet: the first one tells a reader what changed in the story, and mixing in the maintenance hashes would bury that.
- **Next line.** Rewritten as "Next (Dec 17)". The old line listed 05_power_system's CORE rewrite as still open (done in Step 2) and kept "spike reach 318" (324 since the Dec 14 reach call). It now names what's open: Ganesh's read-through, the design.md FUTURE items, the reader threads in PENDING_PASSES.md and the eye-strain question.
- **Height history.** The Dec 12 to 14 line said "188 in August"; it now notes the 188 moved to July with the Dec 14 calendar (the book says *188. Jul.*).
