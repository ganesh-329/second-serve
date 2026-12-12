# Prompt for Claude Code: apply the eye and Sho review

Ganesh pastes the block below into Claude Code, in his checkout of the repo. Before that he fills in SKIP (fix IDs to leave out, comma-separated; empty means apply everything). The only optional fix is D004-03.

```
Task: apply the eye and Sho review to the book and to the Webnovel files. A script makes every edit. Your job is to run it in order, check each result and report. Don't commit, push, merge, rebase, reset or stash anything on either branch. I review and commit myself.

SKIP=""

Setup
1. In this repo: git checkout claude/ecstatic-sagan-930qnw, then git pull. Run git status. If any file other than something under planning/editorial/tools/__pycache__/ is modified or untracked, stop and show me.
2. Check that planning/reviews/eye_and_sho/apply/fixes.json exists. Tell me the output of git log -1 --oneline.
3. Webnovel folder, a separate worktree so the two branches never share a folder:
   - If ../ss-webnovel already exists: it must be on duet/webnovel with a clean git status. Then git -C ../ss-webnovel pull. If it's on another branch or not clean, stop and show me.
   - If it doesn't exist: git fetch origin duet/webnovel, then git worktree add ../ss-webnovel duet/webnovel. If git says there is no local branch duet/webnovel, use git worktree add --track -b duet/webnovel ../ss-webnovel origin/duet/webnovel.
   Never check out duet/webnovel in this folder.

Read first, but don't edit: planning/reviews/eye_and_sho/SUMMARY.md and design.md Part 4 with its Decisions log. They explain every fix. The script prints which fixes are drafts I read before committing.

Apply (A = python3 -I planning/reviews/eye_and_sho/apply/apply_fixes.py --book . --wn ../ss-webnovel)
4. Dry run: $A --part all --dry-run --skip "$SKIP". It must end with "0 failed". If it doesn't, stop and show me the FAILED lines.
5. Apply one part at a time: $A --part arc1 --skip "$SKIP", then arc2, then arc3, then bible. Each must end with "0 failed" and show nothing under "LANDED IN ONLY ONE PLACE". If one fails, stop and show me its output. A rerun is safe: fixes already in show as "already".
6. Webnovel cuts, in this order (check stops on Webnovel 095 until map has run):
   python3 -I planning/publishing/tools/webnovel.py map ../ss-webnovel/webnovel
   python3 -I planning/publishing/tools/webnovel.py check ../ss-webnovel/webnovel
   check must say "0 Webnovel files differ from the book".
7. python3 -I planning/editorial/tools/chapter.py check 1 52 must say "round trip OK".
8. $A --verify --skip "$SKIP" must say "0 with problems".
9. python3 -I planning/editorial/tools/aipatterns.py 1 52. Expected new hits compared with before: ch 15 negpar (Kageyama's "Not once. Not on my sets.") and ch 27 old_tic ("He didn't look at Ukai."). Both are kept on purpose. Don't fix them; report any other new hit.
10. git status and git diff --stat in both folders. Expected in this folder: arc1.md, arc2.md, arc3.md, story bible.md, handofff.md, planning/revision/CHAPTER_MAP.md, planning/publishing/tools/webnovel_map.tsv (and the __pycache__ file). Expected in ../ss-webnovel: about 67 files in webnovel/, with 083_Moonrise.md deleted and 083_Kuroos_hands.md new. Run file arc1.md "story bible.md" handofff.md: all three must still say CRLF.

Rules
- Don't edit any chapter, Continuity block, bible line or Webnovel file by hand. The script owns every edit. If something fails, stop and report; don't work around it.
- Don't touch planning/reviews/ or any file the script doesn't change.
- This run covers chapters 1 to 52 only. Anything design.md marks FUTURE or puts under "Future (after Arc 3)" is not part of it; don't act on it.
- If a step fails twice, stop.

Report, short:
- The git log -1 line from step 2.
- For each part: the counts of applied, already, skipped and failed, plus any FAILED or one-place lines word for word.
- The results of steps 6 to 9, word for word.
- The two git status lists from step 10.
- The script's "Drafts Ganesh reads before he commits" and "Optional" lines.
```

## What Ganesh decides before or after the run

- **SKIP:** D004-03 is the only optional fix (Satoshi's height said in ch 4).
- **Drafts to read before committing:** D013-05 (ch 13, "It's shy, Coach. It doesn't like first steps."), D029-07 and D029-08 (ch 29, Ukai's beat at 21-20), D042-05 (Hinata's tempo), D044-05 (Tsukishima's night), D045-03 and D045-04 (the ch 45 third), D051-03 (Tanaka at match point). A draft he wants changed can be edited by hand after the run; then copy the same edit into the Webnovel file and rerun `webnovel.py check` until it says 0.
- **Webnovel 095 "Either life":** its title line is cut by D050-03. It needs a new title from him; rename the file and its first line, then run `webnovel.py map`.
- **Webnovel 025 "Forty yen":** its last line, the hook, becomes the new ch 13 joke.
- **After committing:** CLAUDE.md's "Book and Webnovel stay in step" says to merge claude/ecstatic-sagan-930qnw into duet/webnovel after a push that changes chapter text. The Webnovel files are already done, so the merge should only bring the arc and planning files across.
