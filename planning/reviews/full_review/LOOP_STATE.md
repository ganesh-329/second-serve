# Loop state: full review

Read this first on every resume, then check it against `git log` on claude/ecstatic-sagan-930qnw.

## Goal
Every file Ganesh's prompt lists under "Where to save" (cards/, findings/, by_chapter/ch01-ch52, rules_audit.md, audit.md, patterns.md, TRACKER.md, webnovel_map.md, SUMMARY.md, README.md) written in this folder, merged, and pushed. Then one short message to Ganesh.

Made against: claude/ecstatic-sagan-930qnw b28d5c6, duet/webnovel d79734a (see README.md).

## Definition of done
- Reader 1-5: cards and findings files for every character, each findings file ending with Keep and Fan notes by arc; check_old.py reports 0 problems.
- Auditor (split in three by arc): presence, caps, repeats, honorifics per arc.
- Part B (split: 7a rules and bible, 7b arc plans, 7c1-7c3 Continuity blocks): findings in the Part B shape, check_old.py 0 problems.
- Merge: real IDs (V/R/P), duplicate lines combined into one fix, WN filled by script, by_chapter for all 52 chapters, TRACKER.md with every finding "open", patterns.md, audit.md, rules_audit.md, webnovel_map.md, SUMMARY.md, README.md. check_old.py 0 problems on by_chapter and rules_audit.md.

## Status (Dec 12, 2026)
- Reader 1 (third years, staff): done
- Reader 2 (second years): done, pushed 5e109b2
- Reader 3 (first years): done, pushed 5e66b85
- Reader 4 (other schools): done
- Reader 5 (original characters): done, pushed 4ab416d
- Auditor arcs 1-3: done (raw output, not yet merged)
- Part B 7a, 7b, 7c1, 7c2, 7c3: done (raw output, not yet merged)
- Wave 2 (added after a check of the first-pass counts: readers filed 70 Part A findings, while the audit found about 260 all-caps lines and many silent stretches): r8 caps pass for Tanaka, Noya, Hinata; r9 caps for Bokuto, Lev and the rest plus honorific slips; r10 book-wide repeats and narration patterns; r11 faded characters. Outputs in /home/user/work/out/wave2/ (copied to /mnt/project-files/full_review_work/out/wave2/). Done: 134 findings (r8 29, r9 25, r10 58, r11 22), check_old 0 problems.
- Merge: done. 203 chapter findings (V IDs) and 165 rules findings (R IDs), seven duplicate pairs combined, 22 patterns. All files written: findings/ (real IDs, plus narration.md), by_chapter/ch01-ch52, TRACKER.md, rules_audit.md, audit.md, patterns.md, webnovel_map.md, SUMMARY.md, README.md. check_old.py: 658 Old fields, 0 problems. Scripts: /home/user/scripts (render, build, build2, build3, build4), copies in /mnt/project-files/full_review_work/.

Raw reader outputs that aren't in the repo yet (notes, audit tables, Part B findings, tools) are kept in /mnt/project-files/full_review_work/ so a new session can resume.

## Next step
Nothing left in the review. Send Ganesh the one short message (files, five worst problems, who fades, questions waiting, final commit hash). Apply work waits for his word.

## Lessons
- Dec 12, 11:00 UTC: four readers stopped on a usage limit mid-run. Their files on disk survived; finishing agents picked up from each notes file's progress line. Keep progress lines in every notes file.
- Dec 12: the first pass of readers was conservative on volume (one over-the-top Tanaka finding against about ninety caps lines). A second wave checks each counted problem line by line, so the main worry in the prompt is covered with drafted fixes.

## Chapter pass (Dec 12, after Ganesh's OK of the rules)
Goal: apply every V finding and the chapter Continuity findings R077-R165, his calls winning (DECISIONS.md), mirror each prose change to webnovel/ on duet/webnovel, commit locally on both branches, push nothing until he OKs the change list (he did; pushed Dec 12).

Status:
- Done. Book: 7607ad0 (drafted fixes), c9aa298 (his calls, Continuity quote updates, bible moonrise line), then the tracker commit. Webnovel: c421ba2, b8f1134. All local; nothing pushed.
- Tests: chapter.py check 1 52 round trip OK; webnovel.py check 0 differ; aipatterns same totals as before but for one doublet in a new line (fixed); CRLF kept; no webnovel file crossed the tool's 1,200 to 2,600 length notes.
- Change list for Ganesh: /mnt/project-files/full_review/chapter_changes_for_review.md, diffs beside it.

Next step: none. Ganesh OKed the change list and both branches were pushed on Dec 12 (book through b74b69c, webnovel through 0627366). The review is closed.
