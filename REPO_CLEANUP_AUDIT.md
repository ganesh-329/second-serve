# Repository cleanup audit

Date: 2026-12-16. Scope: claude/ecstatic-sagan-930qnw and duet/webnovel only. December 14 CORE is authoritative. Completed editorial batches are historical; do not repeat their reviews.

## Resolved in both branches

- planning/PROJECT_INSTRUCTIONS.md: corrected eye origin, activation, stamina cost and startup reading.
- NEW_CHAT_PROMPT.md: removed obsolete eye adjustment wording and mandatory historical audit reads; corrected arc manuscript workflow.
- Corresponding updated files have matching blob SHAs across branches.

## Remaining discrepancies — proposed changes only

| File | Finding / proposed action |
|---|---|
| planning/arc4/BRIEF.md | Older status cards, named awakening stages and chapter references coexist with CORE. Replace operative wording with current rules. |
| planning/arc4/05_power_system.md | Lines 14, 24, 224, 289–307 retain retired labels, numerical read budgets and status grades. Distinguish planning shorthand from actual mechanics; retain useful training measurements. |
| planning/arc3/05_power_system.md | Superseded power progression; extract unique continuity facts before archival. |
| handofff.md | Line 71 retains older clinic/adaptation description alongside Dec 14 fix summary. Verify against manuscript before updating. |
| story bible.md | Older outline wording and historical cards coexist with current rules. Distinguish historical records from operative rules. Check height 187 April, 188 summer, 190 nationals and Satoshi reach 345 versus older 330. |
| planning/future/PENDING_PASSES.md | Named passes already completed Dec 12; extract genuinely outstanding tasks. |
| planning/automation/RUN.md | Completed workflow and conflicting approval language; mark inactive or separate reusable procedure. |
| planning/editorial/STATE.md | Previous editorial phase appears operational; preserve unresolved flags and mark completed work closed. |
| CLAUDE.md, editorial skills and loop rules | Check duplicated CORE wording, stale startup instructions and approval boundaries. Do not execute old commit/push instructions without applicable approval. |

Additional checks for a later approved pass: chapter numbering (arcs 1–19, 20–36, 37–52, 53–74), external project-file references, no-setting/no-near-truth/substitution rules. These are audit targets, not established manuscript errors.

## Historical clutter candidates

| Path | Proposed treatment |
|---|---|
| planning/reviews/full_review/ | Archive completed batch; preserve unique decisions |
| planning/reviews/eye_and_sho/ | Extract active decisions; archive completed batch |
| planning/editorial/changelog/ | Archive completed logs |
| planning/editorial/revised/ | Verify against canonical arcs; archive intermediate drafts |
| planning/editorial/PHASE1_ASSESSMENT.md | Archive completed assessment |
| planning/editorial/STATE.md | Close or archive after checking unresolved flags |
| planning/revision/ | Archive superseded reports; retain CHAPTER_MAP.md and unique continuity facts |
| planning/future/PENDING_PASSES.md | Separate genuinely pending tasks from completed work |
| planning/publishing/DUET_*_PROMPT.md | Archive completed review prompts if unused; verify exact paths |
| planning/editorial/tools/__pycache__/ | Generated cache removal candidate; verify existence |
| planning/arc3/ | Preserve reusable research and continuity; archive obsolete plans |
| .claude/skills/ | Check overlapping or unused skills before consolidation |
| planning/automation/ | Preserve active publishing tools; separate historical workflows |
| handofff.md | Keep concise current handoff; archive historical detail |

## Preserve and verify

Preserve canonical manuscripts, reader-facing chapters, glossary, publishing scripts and mappings, current story bible, active arc planning, long-term direction and canon references. Check references and dependencies before any archival. Do not merge branches merely to synchronise documentation. (Dec 17: the Dec 12 book and Webnovel rule in CLAUDE.md is newer and wins: after every push that changes chapter text, merge `claude/ecstatic-sagan-930qnw` into `duet/webnovel` and run `webnovel.py check` until it reports 0.)

Before instruction edits, branch comparison returned 145 commits ahead on duet/webnovel, zero behind, 100 changed paths all under webnovel/. Ten shared documents matched by blob SHA. This is a targeted inventory, not an exhaustive file-by-file audit. Historical review findings were not re-reviewed. No deletion, archival, merge, manuscript edit or additional rule edit is authorised by this report.
