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
