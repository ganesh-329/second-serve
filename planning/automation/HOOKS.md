# Chapter-done notification

Files: `.claude/settings.json` (the hook) and `.claude/hooks/chapter-done-notify.sh` (the script).

## What fires it

A `PostToolUse` hook on the Bash tool with `"if": "Bash(git push *)"`. After a successful push, the script reads the last 200 commit subjects. Any chapter with a subject starting `Ch N done:` (or the older `Ch N editorial revision into`) that it hasn't announced yet gets announced once. The list of announced chapters lives in `.git/chapters-notified`, so it is never committed. On its first run the script records the chapters already done and announces nothing.

Tested Dec 4 with Claude Code 2.1.336: a real `git push` through Claude fired the hook and printed "Second Serve: chapters 7, 8, 9, 10 fully revised and pushed." A second run stayed silent.

## Where it works

Hooks in `.claude/settings.json` only run in:
- Claude Code on your computer (terminal or desktop app) opened on a clone of the repo, or
- a claude.ai/code session started on this repository alone, outside a project.

They **don't run in project threads** (the docs say a cloud thread in a project skips repository hooks), so start the `/goal` or `/loop` from one of the two places above. Claude Code asks you to trust the folder the first time; hooks run after that.

## Channels

| Channel | When it works | Setup |
| --- | --- | --- |
| Line in the Claude Code transcript | Always | None |
| Desktop notification | Local run on macOS, Linux or Windows | None (macOS may ask to allow notifications for your terminal) |
| Phone push via ntfy.sh | Anywhere the machine can reach ntfy.sh | Install the ntfy app, subscribe to a long random topic name, and set `NTFY_TOPIC` to it (shell profile locally, or the cloud environment's variables plus `ntfy.sh` in its allowed domains). Anyone who knows the topic can read it, so make it hard to guess. |
| Claude's push notification | Cloud sessions and Remote Control | None. RUN.md step 7 tells Claude to send one per chapter. It is Claude's own tool and backs the hook up. |
