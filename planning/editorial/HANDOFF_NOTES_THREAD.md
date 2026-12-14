# Handoff: applying Ganesh's chapter notes (written Dec 10 by the thread "Revise Second Serve from chapter 6")

Read this before anything else in the new thread. Then follow CLAUDE.md's reading order (NEW_CHAT_PROMPT.md, handofff.md, the bible sections it lists), `planning/editorial/AI_PATTERNS.md` in full, and the section "Working with Ganesh: likes, dislikes and process" in CLAUDE.md. That section lists his taste and the workflow, and is binding.

## What this thread is for
Ganesh reads the book and sends line notes per chapter, through the coordinator or straight into this thread. For each batch:
1. Find each quoted line (`grep -n` in arc1.md, arc2.md or arc3.md). Arc files are CRLF: edit with Python, `newline=''`, and assert one exact match per replacement.
2. Fix it in house style. Most notes are one of these: the reader is left guessing, something happens with no visible reason, a cut lost the joke, a line isn't needed, or it reads like polished AI prose.
3. Grep later chapters, the bible and the Continuity blocks for anything that depends on the old line, and fix the knock-ons in the same batch.
4. Write `/mnt/project-files/second-serve/notes/chN_changes.md` with before, after and a one-line "why" for each change (models: `ch3_changes.md`, `ch4_25_changes.md`). Attach it to a short reply.
5. Wait for his OK. Then `git fetch` and merge, run `python3 -I planning/editorial/tools/chapter.py check 1 52` (it must print "round trip OK"), commit only the files for that batch, and push. No AI co-author lines.
6. If he adds a general rule, put it into every rule file in one commit (list in NEW_CHAT_PROMPT.md "Rule changes").

## Where things stand (Dec 10, 07:30 UTC)
- Line notes done and pushed: ch 1 and 2 (42e14b2), ch 3 (eee4858), ch 4 (7f41b47). Next: ch 5, when he sends it.
- Ch 27 Mio line: Ganesh asked to cut "behind them Mio sat down". The timeline thread ("Rebuild the story timeline from the wiki") owns ch 26 to 28 and was asked to carry it as: "On the far side the girls screamed Oikawa's name." and later "The drums stopped. Mio was on her feet." (ch 30 says she sat down each time, so ch 27 just doesn't narrate it). Check that it landed when that thread pushes.
- Other threads edit the same branch (timeline; "Align bible and plans with Ganesh's decisions"). Pull before every commit. Don't push a chapter another thread owns; message that thread instead.

## The old editorial-pass drafts (ch 16 to 51): stale, not committed
- Drafted, checked and fixed Dec 5, still awaiting Ganesh's OK. They exist only as uncommitted files in the old container and as copies in `/mnt/project-files/second-serve/`: `revised/chNN_revised.md` and `revised/chNN_changelog.md`, `pending/chNN_cont.md` and `pending/chNN_review.md`. The ledger with their rows and the "on approval" flags is `handoff/STATE_with_pending_drafts.md`. The committed STATE.md still says "queued" for ch 23 to 51.
- Since Dec 5 the arc files changed a lot (around for direction, AI-pattern turn and flip sweeps, the "anyway" and repeated-phrase purges, Takeda-sensei, canon fixes, interludes). The drafts predate all of that. Never `chapter.py replace` one as it stands, or those fixes are lost. If Ganesh wants a draft, port its changes onto the current chapter text, or redo the chapter.
- Ch 52's light pass was never started. Ganesh paused the pass ("Stop for now", Dec 5) and moved to his own line notes. (Later on Dec 10 the pass was closed: handofff.md "Next (editorial pass): done". This file is a snapshot of Dec 10 morning.)

## Gotchas
- `chapter.py` tools: `stats`, `extract N OUTDIR`, `replace N PROSE CONT`, `check 1 52`, `facts N PROSE`. `planning/editorial/tools/lint.py FILE` runs the dash, tic and AI-pattern scans ("---" scene breaks are false hits).
- Ikkei's court tool is always "crossing out" in Sho's head. "for nine years" is not a tic.
- Rate limits can kill agents. Resume them with a message after the reset.
- The Stop hook asks you to commit any uncommitted change. Ignore it while changes wait for Ganesh's OK.
