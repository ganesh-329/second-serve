# Rewrite series: progress log

One line per finished step, with its commit. On a resume: `git pull`, read this file, carry on from the last finished step. Prompts live in `planning/rewrite/prompts/`.

## Prompt 01: Research (started Dec 17, 2026)
- Step 0: research folder, README and both logs created (8ec3378).
- Step 1: RULES_2012.md and sources/README.md (5687d59; card rules quoted and third set tagged unsure, 3de404e).
- Step 2: MATCH_MECHANICS.md (7ed6b2e).
- Step 3: rotation.py, MATCH_LOG_FORMAT.md, TOOL_TEST.md and two logs; ch 4 set 1 has one score error between 6-7 and 10-10 (6bfd5ae).
- Step 1, sources: the PDFs could not be saved at first (e6203af); after the network opened, three saved (a37503e), the 2009-12 text written out with pages (99d4107), README pointer (5aed191).
- Ganesh's ch 4 idea (change only the summary paragraph) tested: does not fit; the two-number fix does (bd92c17).
- Step 4: canon_spine/SPINE_2012.md and canon_spine/VOICES.md; technical time-outs settled in RULES_2012.md (2fa23bc).
- Step 5: satoshi_world/BACKGROUND.md (0803dca).
- Step 6: README index and the handofff.md Status line (this commit); then main merged into duet/webnovel.

## Prompt 02: Rename and Dec 17 notes (started Dec 17, 2026)
- Step 0: backups pushed: backup/before-nagi = eda6a1a (main), backup/before-nagi-webnovel = e1ae843 (duet/webnovel). Webnovel check before start: 0 files differ.
- Step A1: rename map written (planning/rewrite/RENAME_MAP.md), committed alone.
- Step A2: book and bible renamed (6a4346b): arc1 1,218, arc2 977, arc3 989 names, bible 317; Shoyo and every other sho- word unchanged; line endings kept; chapter.py check 1 52 round trip OK. Rules, plans, research, tools, skills renamed (this commit).
- Step A2 (Webnovel): main merged into duet/webnovel, 92 files renamed (dcc4a01), webnovel.py check: 0 files differ.
- Step A3: planning/publishing/RENAME_NOTE.md (author's note and the re-upload list) (this commit).
