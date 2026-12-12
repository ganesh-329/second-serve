# Full review: characters and rules

Findings in this folder were made against these commits:

- claude/ecstatic-sagan-930qnw: b28d5c6e8e077d35d0c6039ec6b3fd18d21c2118 ("Apply eye and Sho review to chapters 1-52", 2026-12-12)
- duet/webnovel: d79734a9a53c61ad509341e47990ec738bef5f7e ("Apply eye and Sho review to the webnovel chapters", 2026-12-12)

If either branch has moved since, check each "Old" line still matches before applying a fix.

This is a report only. Nothing in the chapters, the bible, the plans or the webnovel was changed. Every finding has an exact Old (checked to appear once in the file it names) and a drafted New.

## What each file is

- **SUMMARY.md:** start here. Totals, patterns ranked by harm, the top 20 findings, the characters who fade, every question for Ganesh and where readers disagreed.
- **rules_audit.md:** Part B, 165 findings on the bible, rule files, plans and Continuity blocks, grouped by file. Ends with the decisions checked and found sound, and the rules readers' questions.
- **patterns.md:** P01 to P22. Each says what the problem is, what it should be instead with evidence, every finding it covers and the linked rules findings.
- **by_chapter/ch01.md to ch52.md:** every chapter finding for that chapter in line order, in full, then any Continuity block findings for it, then the Keep lines (what was checked and judged right). A chapter with no findings says so.
- **TRACKER.md:** one row per finding (ID, chapter or file, webnovel file, character, category, severity, pattern, status). Every status starts "open".
- **webnovel_map.md:** which duet/webnovel files hold each book chapter. Each finding's WN field names the exact file its line is in.
- **cards/<name>.md:** one card per character: who they are in canon and in the book, how they talk, what they want.
- **findings/<name>.md:** the same chapter findings, grouped by character, with the reader's Keep list and fan notes by arc. findings/narration.md holds lines that belong to no one character. Tanaka, Nishinoya, Hinata and the minor characters also list the capital lines that were checked and kept.
- **audit.md:** the counts: spoken lines and all-caps lines per character per arc, the faded stretches, repeats, honorifics, and per-chapter presence.
- **LOOP_STATE.md:** the review's own progress record.

IDs: V{chapter}-{nn} for chapter findings (V023-07 is the 7th in ch 23, in line order), R{nnn} for rules findings, P{nn} for patterns. Where two readers found the same line, the merge combined them into one fix and a "Note (merge)" line says so.

## Apply order

1. **Part B first, rules_audit.md, with Ganesh's approval.** These change his rules, so he decides each one (the questions at the end of rules_audit.md and in SUMMARY.md come with them). Mark each in TRACKER.md.
2. **Then the patterns, patterns.md.** Agree the decision for each pattern (for example the caps rule in P01 and P02) so every finding under it is applied the same way.
3. **Then every chapter finding, chapter by chapter, through by_chapter/ch01.md to ch52.md.** Apply each Old to New in arcN.md, then the same change in the webnovel file named in its WN field, and mark the row in TRACKER.md ("applied", "skipped" or "changed"). A by_chapter file also lists that chapter's Continuity block findings; apply them with the chapter if Ganesh approved them in step 1.

Findings that carry a Question for Ganesh in their Note wait for his answer.
