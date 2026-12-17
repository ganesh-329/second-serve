# Prompt 06: Finish the rewrite and publish it

Read `planning/rewrite/prompts/00_START_HERE.md` in full first. Start only after Ganesh has approved all three arcs on `rewrite/v2`.

## Step 1: Whole-book check
1. On `rewrite/v2`: rerun every audit category over ch 1 to the end of Arc 3 as one book (CLOCK, KNOWLEDGE, PLACES, MATCHES, CANON, NAGI, THREADS, PEOPLE). Write `planning/rewrite/audit/FINAL_CHECK.md`. Every H-ID must be fixed or carry Ganesh's own decision to keep it. Fix anything new you find, with the chapter checks from prompt 05 Step 2.4 to 2.9.
2. Check every `KNOCK_ON.md` item is closed.
3. Run `chapter.py check`, the lint tool and `aipatterns.py repeats` across the three arcs. Fix the real hits.

## Step 2: Bring the rest of the repo into line
1. Bible: chapter tables, outlines, Soul sheet, Nagi's table, POV chapters, Canon and divergence, the new Satoshi section (only what Ganesh approved), family, world.
2. `planning/arc4/`: every file. The Arc 4 plan starts after the new Arc 3; renumber its chapters, update every fact the rewrite changed (Oikawa's tell, the Satoshi facts, side stories that continue, the genius-gap beats planned for Arc 4, Takeda-sensei's and Mio's POV chapters). Log each change.
3. Rule files (CLAUDE.md, NEW_CHAT_PROMPT.md, PROJECT_INSTRUCTIONS.md, handofff.md): chapter ranges, examples that quote changed lines, the current job.
4. `planning/publishing/GLOSSARY.md`: every Japanese word the rewritten chapters use is in it, and no word the book no longer uses.
5. Write the new short version of Ganesh's settings box (his project instructions) in `planning/rewrite/SETTINGS_BOX.md`, with the new arc ranges and the name, for him to paste.
6. Commit and push rewrite/v2.

## Step 3: Rebuild the Webnovel files
1. Check out `rewrite/v2-webnovel` and merge `rewrite/v2` into it.
2. Re-split the new book into Webnovel chapters by the rules in `planning/publishing/DUET_WEBNOVEL_PROMPT.md` (Ganesh's Dec 11 split rules: parts of 1,500 to 2,500 words, at least 1,200; split only at scene breaks; no prose changes; each part its own title; each part ends on a hook). Chapters that didn't change keep their old split and title where possible, so readers aren't confused.
3. Write the files into `webnovel/` (LF endings), rebuild `planning/publishing/tools/webnovel_map.tsv`, and run `webnovel.py check` until 0 files differ. Rebuild `000_Glossary.md` from GLOSSARY.md.
4. Write `planning/publishing/REPUBLISH_GUIDE.md` for Ganesh: a table of every Webnovel chapter (old number and title, new number and title, status: unchanged, edited, new, removed, renumbered), the order to upload them, and a short author's note announcing the revised edition. Ganesh uploads by hand; never claim anything was published.
5. Commit and push rewrite/v2-webnovel.

## Step 4: Merge after Ganesh's OK
1. Post the final report (Step 5) and ask Ganesh to approve the merge.
2. **Only after his OK in his own words:** create backups `backup/before-v2-merge` (from main) and `backup/before-v2-merge-webnovel` (from duet/webnovel) and push them. Then merge `rewrite/v2` into main and `rewrite/v2-webnovel` into duet/webnovel (`--no-edit`; no force, no rebase). Run `chapter.py check` and `webnovel.py check` on the merged branches. Push.
3. Leave the rewrite branches in place (never delete a branch).

## Step 5: Final report
Under twenty lines: chapters before and after; new, revised and kept chapters; holes found and fixed (ChatGPT's that held up, and ours); the Webnovel changes; anything still open; where everything lives. Update PROGRESS.md and handofff.md.
