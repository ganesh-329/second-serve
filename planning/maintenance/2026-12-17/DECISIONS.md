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
