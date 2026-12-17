# Dec 17 maintenance: decisions

Every call made during the Dec 17 run, with the options weighed and why. Any of them can be reversed. Items marked **Left for Ganesh** were not changed because they would alter a story fact or delete the only copy of a decision.

## Step 0
- **Commit attribution.** The harness asks for an AI co-author line on commits; Ganesh's own rule (ground rule 4, CLAUDE.md, NEW_CHAT_PROMPT.md) says no AI attribution lines. His rule wins: every commit in this run has a plain message only.
- **Branches.** The session was set up to develop on `claude/project-thread-ryurka`. Ground rule 1 says never push to any branch except the two working branches (and the two Step 8 backups). Chosen: push only to `claude/ecstatic-sagan-930qnw` and `duet/webnovel`.
