# Eye pass and Sho depth pass: review files

Report only. Nothing in the chapters, the bible or any other file has been changed. Every finding here waits for Ganesh.

## Versions the findings were made against

- claude/ecstatic-sagan-930qnw: a582d53a407ca44cd3a17a60bc839fe87cb73706 (Dec 12, "PENDING_PASSES: add final Duet reader notes")
- duet/webnovel: 8814da260bdbef2d26d043d30c933a69d3d87872 (Dec 12, "WN: final reader notes (invitation reprint, Suga setup, Hanamaki tag)")

The brief was Ganesh's pasted text of `planning/future/PENDING_PASSES.md` plus his prompt (the same text as `planning/publishing/DUET_EYE_AND_SHO_PROMPT.md`). The pasted PENDING_PASSES text matches the repo copy at the commit above.

## Dec 12 revision

Ganesh gave three notes after the first push. The eye is a partial awakening that helps Sho: when he asks, it comes, the price is stamina, the cost falls through Arc 3, it comes more often in the qualifiers, and it fully awakens under his control at nationals. He also approved Sho's player identity (the target in design.md) and the serve toolkit. design.md and SUMMARY.md were revised to match, six eye findings were withdrawn, eight were redrafted or given new reasons, and two depth findings were added.

## Second Dec 12 revision

Ganesh answered Questions 3 to 20 (17 with the substitution rules). design.md carries each answer under its question and marks the points they decide; fifteen findings were added and eleven existing ones now say they are approved. New material he approved is drafted for his review: `drafts/ch44_tsukishima.md` and `drafts/ch45_second_thread.md`, and the full text of D029-08, D042-05 and D051-03 in their findings. Every finding marked "Draft for Ganesh's review" waits for his read before it goes in. Still open: Questions 1, 2 and 21.

## What each file is

- `SUMMARY.md`: start here. The design in ten lines, the five most important changes, every question, and totals.
- `design.md`: the one plan for both passes. Every point is marked Proposed until Ganesh decides it. Part 1 is the eye (E1 to E9), Part 2 is Sho's depth (D1 to D12), Part 3 lists past plan decisions to change, Part 4 holds the 21 questions for Ganesh, with his Dec 12 answers to 3 to 20.
- `by_chapter/ch01.md` to `by_chapter/ch52.md`: the findings, one file per book chapter, in the order the lines appear. Each finding has its ID, the line, why it matters, the design point it follows, the Webnovel file that holds the same text, the exact Old text and a drafted New. A chapter with no findings still has a file that says so.
- `drafts/`: new scenes he approved on Dec 12, drafted for his review. Each says where it goes.
- `TRACKER.md`: one row per finding. Open findings say "open"; the six withdrawn on Dec 12 say so and need no change.
- `readers/`: the four blind readers' full reports (eye tracker, past-life reader, Sho depth reader, skeptical fan). They are the evidence. Their temporary IDs (like r1-029-01) were replaced by the real IDs when the findings were merged; the "Found by" note on each finding names the reader.

## IDs

E is the eye pass, D is the depth pass, then the three-digit chapter, then a running number in the order the lines appear in that chapter. E029-05 is the fifth finding in ch 29, and it belongs to the eye pass. The findings added on Dec 12 (D014-03, D044-04 and the fifteen from his answers) take the next free number, and the six withdrawn ones keep theirs, so no ID changed.

## Old and New

Old is copied from the arc file and appears exactly once in its chapter (checked against all 137 open findings). The arc files use Windows (CRLF) line endings, so compare against the text with line endings converted. Old and New that run over more than one paragraph are in text blocks. For an addition, Old is the line it goes after, and New is that line plus the addition. D044-05 and D045-03 point to a draft file instead of holding the whole scene.

The WN field names the Webnovel file on duet/webnovel that holds the same Old text (found by search, all 137 matched). Copy each applied fix into that file as CLAUDE.md's "Book and Webnovel stay in step" rule says.

## Apply order

1. Ganesh reads `SUMMARY.md` and approves, changes or rejects `design.md`, point by point, and answers the questions.
2. Findings that hang on a declined point or on a question's answer are marked in TRACKER.md first ("declined: design point E6", for example).
3. Then the fixes go in chapter by chapter, ch 1 to ch 52, one chapter at a time, under the normal repo rules (the AI-pattern scan, the Continuity blocks, the Webnovel copy). Each finding is marked in TRACKER.md as it is handled: applied, applied with a change, or declined with a reason.
4. Every finding gets handled. None is left open at the end.
5. The plan-file changes in design.md Part 3 (bible, Arc 3 outline, Arc 4 files) go in after the chapters, so they describe the book as it then stands.
