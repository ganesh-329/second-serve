# Check of REPO_CLEANUP_AUDIT.md (Dec 17)

Report only. Nothing was deleted, moved or edited in this step. Every row of the audit's three tables was opened and checked on `claude/ecstatic-sagan-930qnw` (main) at 5148906 and on `duet/webnovel` at f77aefb. Reference counts come from `git grep -n "<path>" origin/<branch>`; they include the audit itself, this run's prompt (main only) and other history files, so "live" pointers are listed separately.

Verdicts: **Correct**, **Partly correct**, **Wrong**. Recommendations: **Delete**, **Keep**, **Fix in place**, **Extract then delete**.

## Table 1: Remaining discrepancies

### planning/arc4/BRIEF.md
- **What's there.** Line 46: "**Status card:** Power C, Jump B, Speed C, Stamina B, Reception C, Serve C, Block D, Set D, Mentality A, Shamelessness S. Emperor's Eye: Conditioned (trait Elite Observational Genius). Meta Vision: Half map ...". Line 47: "Full awakening Lv1 (on command, 1 player ~0.5s) is reserved for Nationals vs Inarizaki (Arc 5)." Line 48: "Field map Lv1 is planned to form at the Spring High prelims (Ougiminami)." Line 56: "No power creep. Every rank change earned on the page ... Status cards for readers only, only when a rank changes." Line 37: "arc1.md (ch 1-15), arc2.md (ch 16-28/29), arc3.md (ch 30-45) ... Ch 45 is the end of Arc 3." Line 45 heading "State at the end of Arc 3 (ch 45)"; line 51 "Oikawa (ch 25)", "ch 50".
- **Verdict: Correct.** The status card, stage names and old chapter numbers are still operative text, only covered by override banners (lines 23 to 29).
- **Recommendation: Fix in place** (Step 2): rewrite lines 37, 45 to 48, 51 and 56 to CORE and today's numbering.

### planning/arc4/05_power_system.md
- **What's there.** Line 14: "the exact Arc 4 rules for the Conditioned eye and Meta Vision; ... Field map Lv1 at Ougiminami; ... the road to Full awakening Lv1 at Inarizaki". Line 24: "The Conditioned eye stays exactly what the ch 45 card says: about 1 blink ahead ... invitable only in dead time". Line 224: "Full awakening Lv1 = **on command, mid-rally, 1 player, about 0.5 s ahead; cost: about 3 clean reads per set before it blurs** (bible ladder)." Lines 289 to 307: a three-card plan ("Meta Vision: Half map to Field map (Lv1)", "Serve: C to B", "Power: C to B") and a full card sample with stat letters.
- **Verdict: Correct.**
- **Recommendation: Fix in place** (Step 2): full rewrite to CORE, keeping the training numbers.

### planning/arc3/05_power_system.md
- **What's there.** The Arc 3 power design (Emperor's Eye rules, Meta Vision substages, stat progression), with override banners for old numbers, the grounded eye (Dec 4) and retired stages (Nov 22, Dec 10). It has no CORE (Dec 14) banner.
- **References:** main 3 (REPO_CLEANUP_AUDIT.md, `planning/arc4/05_power_system.md` line 16 lists it as a source, this run's prompt); duet/webnovel 2.
- **Unique facts.** Arc 3 is written; every fact the chapters rely on is in their Continuity blocks. The file is planning history, one of ten Arc 3 reports that stand together.
- **Verdict: Partly correct.** It is superseded, but nothing is gained by archiving one of the ten reports alone, and `arc4/05` cites it.
- **Recommendation: Keep** as history. (Its banners already say the bible and NEW_CHAT_PROMPT.md win.)

### handofff.md line 71 (and line 70)
- **What's there.** Line 71: "Ch 43 "Saitama" (Sho) is written ...: 16 days of ruling out ...; clinic: "adapted. Like any muscle you train", 2 hours of screens, "if June was 100, today's about 120" (Mio's sticky note)". Line 70 (ch 42): "*Saitama: 16 days.*"
- **Against ch 43 as it stands:** arc3.md 2311 "For nine days Sho crossed things out."; 2343 "They've adapted. Like any muscle y[ou train]"; 2355 "if June was 100, today's about 120"; ch 42's notebook (2284) "*Saitama: 9 days.*" (the Dec 14 2012 calendar change).
- **Verdict: Partly correct.** The clinic wording is still in the book, so that part of the line is accurate. The stale part is "16 days" on lines 70 and 71, which the audit didn't name.
- **Recommendation: Fix in place:** "16 days" becomes "9 days" on both lines (matches the book; no story fact changes).

### story bible.md: heights and Satoshi's reach
- **What's there.** Height table (lines 589 to 615): 187 April, 188 end of July, 190 nationals; line 582 "187cm, still growing"; line 1053 "187 cm in April, 188 at the end of July, 190 by nationals". Reach (line 1049): "about 324 cm now, 330 by the Spring High prelims, 331 to 332 at first-year nationals ..., about 345 in his 3rd (Satoshi, 198 cm, peaked at about 345 in college; was 330)".
- **The other 330s:** line 1149 "**Wed: porch light 330**" and line 1190 (ch 64 "Porch light" ... "330"). These are Sho's own reach mark on the eve of the prelims, which matches "330 by the Spring High prelims". No 330 reach for Satoshi is left in the bible.
- **Verdict: Partly correct.** Heights and reach are consistent. The "historical cards" sit in sections already titled RETIRED (684, 1108, 1210).
- **Recommendation: Keep.** One related item goes to Step 7: the Arc 4 chapter spine still uses retired stage names ("Field map snapshot", line 1189) and the "Power rules for Arc 4 (from 05)" section should match the rewritten 05.

### planning/future/PENDING_PASSES.md
- **What's there.** Line 5: "Status: **both passes run, Dec 12.** ... the fixes are applied to ch 1 to 52." Line 118: "Reader notes from the Duet beta read that are bigger than a line fix. Nothing here is applied yet." Section "Threads readers are waiting on (check they pay off)" (lines 187 to 219).
- **References:** main 28, duet/webnovel 21. Live: `handofff.md` Next line ("the reader threads still waiting in `planning/future/PENDING_PASSES.md`"); `planning/reviews/eye_and_sho/design.md`.
- **Verdict: Partly correct.** The status line already says both passes ran; line 118 contradicts it. The one genuinely open part is the "Threads readers are waiting on" list (Arc 4 payoffs), and this file holds the only copy of Ganesh's verbatim Dec 11 eye and depth messages.
- **Recommendation: Fix in place:** mark sections 1 to 3 as history (done Dec 12), correct line 118, and label the threads list as the open part.

### planning/automation/RUN.md
- **What's there.** Line 3: "FINISHED (Dec 10): this run is over and no longer overrides any file. Kept for reference". Line 13 approval mode and line 46 commit-and-push are inside the finished run.
- **References:** main 12, duet/webnovel 11 (CLAUDE.md, NEW_CHAT_PROMPT.md "Rule changes" list, `.claude/loop.md`, STATE.md, history files).
- **Verdict: Wrong.** It is already marked inactive at the top; its approval words can't be mistaken for live rules.
- **Recommendation: Keep.** (NEW_CHAT_PROMPT.md's "Rule changes" list still names it as a file to update with every rule change; Step 7 looks at that.)

### planning/editorial/STATE.md
- **What's there.** Line 3: "Last updated: Dec 4, 2026. This file is the loop's ledger." The YAML block says `phase: 2`, `paused: no`. Flags 1 to 7 (lines 77 to 85) are written as open.
- **References:** main 60, duet/webnovel 59 (CLAUDE.md, handofff.md, editorial skills, `.claude/loop.md`, GOAL/LOOP, changelogs).
- **Verdict: Correct.** It reads as live. The pass finished Dec 10 (NEW_CHAT_PROMPT.md "Editorial pass ... finished").
- **Recommendation: Fix in place:** a dated banner at the top saying the pass finished Dec 10, the ledger is history, `.claude/loop.md` must not be restarted from it, and its flags were settled by later rules (Flag 3 settled Dec 4; Flags 1 and 2 by the golden rule and AI_PATTERNS.md). Too many live pointers to delete.

### CLAUDE.md, editorial skills and loop rules
- **What's there.** CLAUDE.md "The eye is grounded" still says "In Arcs 1 and 2 his eyes also burn and lose depth while his body adjusts", which Ganesh removed from NEW_CHAT_PROMPT.md on Dec 16. `.claude/skills/editorial-loop/SKILL.md`, `editorial-review/SKILL.md` and `planning/editorial/loop-constraints.md` still give the old cause of the eye: "Its cause: years of volleyball and film changed how his eyes and nerves work, plus something more that came with his second life". The CORE block is copied on purpose into CLAUDE.md, NEW_CHAT_PROMPT.md, handofff.md, the bible and BRIEF.md (Ganesh's Dec 14 decision).
- **Verdict: Partly correct.** The duplication is deliberate; the stale cause and the burning line are real.
- **Recommendation: Fix in place** in Step 7 (upstream contradictions).

## Table 2: Historical clutter candidates

| Path | Live pointers (outside history files) | Verdict | Recommendation |
| --- | --- | --- | --- |
| `planning/reviews/full_review/` | 20 refs main, 19 duet/webnovel. Live: bible (cites `full_review/DECISIONS.md`), NEW_CHAT_PROMPT.md, handofff.md, every `planning/arc4/` file's banner, BRIEF.md line 23, eye_and_sho/design.md | Wrong (as a removal) | **Keep.** DECISIONS.md is the only copy of the Dec 12 full-review decisions. |
| `planning/reviews/eye_and_sho/` | 55 refs main, 53 duet/webnovel. Live: NEW_CHAT_PROMPT.md, handofff.md, bible, all of `planning/arc4/`, LONG_TERM_DIRECTION.md, PENDING_PASSES.md | Wrong (as a removal) | **Keep.** design.md holds the only copy of the FUTURE decisions, the Washijo beats and the training to-do (Step 3). |
| `planning/editorial/changelog/` | 28 refs main, 27 duet/webnovel. Live: Continuity blocks in `arc1.md` and `arc2.md` (cite `changelog/plain_english_13-19.md` and others), handofff.md, GOAL.md | Wrong (as a removal) | **Keep.** Removing it breaks pointers inside the book's Continuity blocks. |
| `planning/editorial/revised/` (22 files, Dec 4 drafts of ch 1 to 14) | 14 refs main, 13 duet/webnovel, none live: arc2.md 3894 only says a file there "does not exist"; RUN.md (finished), `changelog/ch06_review.md`, `DUET_FULL_REVIEW_PROMPT.md` (an exclusion line), full_review records, this audit and prompt. The book's ch 1 to 14 were revised again after Dec 4, so these drafts are out of date (8 of 8 `_cont` files differ from today's Continuity blocks) | Correct | **Delete** (Step 8). No pointer needs a replacement; the remaining mentions are history. Removes the risk of an edit landing in a stale draft. |
| `planning/editorial/PHASE1_ASSESSMENT.md` | 6 refs: GOAL.md, LOOP.md, STATE.md, the audit | Partly correct | **Keep.** It belongs to the finished editorial machinery, which stays together for a possible later pass (CLAUDE.md "kept for reference"). |
| `planning/editorial/STATE.md` | see Table 1 | Correct | **Fix in place** (see Table 1). |
| `planning/revision/` | 95 refs main, 94 duet/webnovel; arc1.md and arc3.md Continuity blocks, PROJECT_INSTRUCTIONS.md, NEW_CHAT_PROMPT.md, handofff.md, all of `planning/arc3/` and `planning/arc4/` | Partly correct | **Keep.** CHAPTER_MAP.md must stay, and the reports are cited throughout. NEW_CHAT_PROMPT.md and PROJECT_INSTRUCTIONS.md already call them history (Dec 16). |
| `planning/future/PENDING_PASSES.md` | see Table 1 | Partly correct | **Fix in place** (see Table 1). |
| `planning/publishing/DUET_*_PROMPT.md` (DUET_EYE_AND_SHO_PROMPT, DUET_FULL_REVIEW_PROMPT, DUET_DEC17_TASKS_PROMPT) | `planning/reviews/eye_and_sho/README.md` | Partly correct | **Keep.** Small, completed, and the eye_and_sho README links to them. |
| `planning/editorial/tools/__pycache__/` | Two tracked files: `aipatterns.cpython-313.pyc`, `chapter.cpython-313.pyc`. Mentions of "__pycache__" elsewhere (`planning/reviews/eye_and_sho/.gitignore`, `apply/DANGERS.md`, `apply/PROMPT.md`) are generic, not pointers to this folder | Correct | **Delete** (Step 8): `git rm -r --cached`, and add a root `.gitignore` with `__pycache__/` and `*.pyc`. |
| `planning/arc3/` | Many refs; Arc 3 is written | Partly correct | **Keep.** Research and planning history; arc4 cites it. |
| `.claude/skills/` | 12 skills: budget-negotiator, editorial-goal, editorial-loop, editorial-review, goal-loop, install-loop, loop-budget, loop-constraints, loop-triage, loop-verifier, minimal-fix, systematic-debugging. CLAUDE.md "Skills in this repo" names them | Partly correct | **Keep.** The generic loop skills (budget-negotiator, install-loop, loop-budget, loop-triage) aren't used by any rule file, but removing skills is a tooling choice for Ganesh, not cleanup. Stale eye wording in the editorial skills is fixed in Step 7. |
| `planning/automation/` | GOAL_PROMPT.md, HOOKS.md, PUBLISHING.md, RUN.md | Partly correct | **Keep.** RUN.md is already marked finished; PUBLISHING.md is publishing notes. |
| `handofff.md` | The main handoff | Partly correct | **Keep.** It is long, but shrinking it means moving most of its history, which is a bigger job than this run asks for. Stale lines are fixed in place (Table 1, Step 7). |

## Table 3: "Preserve and verify"

- "Preserve canonical manuscripts, ... glossary, publishing scripts and mappings, ..." **Correct.** Nothing in this run deletes them.
- "**Do not merge branches merely to synchronise documentation.**" **Wrong for this repo.** It clashes with Ganesh's own workflow: NEW_CHAT_PROMPT.md "Workflow for every chapter" step 10 ("merge this branch into duet/webnovel, run ... webnovel.py check ...") and CLAUDE.md "Book and Webnovel stay in step" ("After every push that changes chapter text, merge this branch into duet/webnovel"). Both are Ganesh's Dec 12 rule and predate the audit; the Dec 17 prompt also orders the merges. **Recommendation: Fix in place** (Step 7): reword the audit line so it agrees with the Dec 12 workflow.
- "Before instruction edits, branch comparison returned 145 commits ahead on duet/webnovel ..." Not checked against Dec 16's state (it describes a moment that has passed). Keep as written.

## Also found (not in the audit)

1. `handofff.md` line 70: "*Saitama: 16 days.*" (book now says 9). Fixed with the line 71 fix.
2. `planning/future/LONG_TERM_DIRECTION.md` line 7: "the eye fully awakens at Inarizaki, and stamina is its only cost" (Dec 12) against CORE (Dec 14: stamina and mental pressure; active control at nationals). Step 7.
3. `planning/arc4/BRIEF.md` line 65: "Use digits for numbers" in the agents' output format. The Dec 4 rule retired digits for prose; this line is about agent reports, so it is harmless, but it reads like the old rule. Step 2 touches it only if it is a flagged line; otherwise left.
4. `story bible.md` Arc 4 chapter spine (around line 1175 to 1200) still uses retired labels ("Field map snapshot", weapon names such as "Mirage Tempo", "Getsuga"). Weapon names are allowed as planning labels (BRIEF line 23); "Field map" is a retired stage name. Step 7.
5. No root `.gitignore`, so new `__pycache__` folders get tracked. Step 8 adds one.
6. `.claude/loop.md` still describes running the editorial loop from STATE.md ("Run steps 1 to 8 ... for the next chapter in planning/editorial/STATE.md"). It only runs if someone starts it; the STATE.md banner (Table 1) covers it.
7. The editorial skills and `loop-constraints.md` copy the old eye cause (see Table 1). Step 7.
