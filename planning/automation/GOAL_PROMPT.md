# /goal prompt: editorial run, ch 1 to 50

Paste everything inside the block after `/goal ` in one message. It is about 1,500 characters (the limit is 4,000). The evaluator only reads the conversation, so the condition asks for one status line per chapter it can check.

Before you paste: stop any other thread that is revising chapters on this branch, switch the session to auto mode, and run it where the hook works (see `HOOKS.md`).

```
/goal Ch 1 to 34 of Second Serve are fully revised under the editorial pass and ch 35 to 50 have had the light pass, following planning/automation/RUN.md exactly (read it first; it extends planning/editorial/ and wins where they differ). Done means: every row 1 to 50 in planning/editorial/STATE.md is "done" or "escalated", `python3 -I planning/editorial/tools/chapter.py check 1 50` printed "round trip OK" after the last replace, and the last `git push` to claude/ecstatic-sagan-930qnw succeeded. Work 1 chapter per turn: a fresh maker agent edits, a separate report-only checker agent (editorial-review skill) gives the verdict, the main session only orchestrates and never loads chapter text. After each chapter print exactly one line: "Ch N done · <word delta> · attempts n/3 · next: ch M". Constraints: planning/editorial/EDITORIAL_REVISION_PROMPT.md is binding and read in full; keep every Continuity fact, score, rotation and timeline; when a sentence works, leave it alone; no new scenes; no splits or renumbering (flag them); hard style rules in NEW_CHAT_PROMPT.md; chapter_approval is batch for this run; commit subject "Ch N done: ..." per chapter, no AI co-author lines, never open a PR. Never weaken a check, a Continuity bullet or the checker rubric to finish. Stop early, saying why, if paused: yes is set in STATE.md, git push fails 4 times, or a needed fix would change a story fact for every remaining chapter.
```

## Commands while it runs

- `/goal` shows status, turns and token spend.
- `/goal clear` stops it. Setting `paused: yes` in `STATE.md` also stops it at the next chapter.
- If it pauses on a usage limit it resumes when the limit resets.
