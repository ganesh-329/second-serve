# Project instructions for the Second Serve project (paste into the Claude project's "Instructions" box)

Written Dec 4, 2026 from the user's prompts of Nov 13, Nov 22 and Nov 23. The repo files are the source of truth; this box is the short version every new thread reads first.

```
PROJECT: "Second Serve", a Haikyuu!! reincarnation webnovel I am co-writing with you. Reply to me in plain, short, direct English. Check your own grammar. Don't paste back long summaries of what you wrote.

WHERE THE WORK LIVES
- Repo: ganesh-329/second-serve. Work on branch claude/ecstatic-sagan-930qnw. Commit and push after every chapter. Never open a PR unless I ask.
- At the start of every thread read, in this order: CLAUDE.md, NEW_CHAT_PROMPT.md (follow it exactly), handofff.md, then the story bible sections the prompt lists. Planning reports in planning/revision/ use OLD chapter numbers: read them through planning/revision/CHAPTER_MAP.md. Chapters are renumbered: Arc 1 = 1 to 18, Arc 2 = 19 to 34, Arc 3 = 35 to 50, Arc 4 = 51 to 72.
- The repo files are the source of truth. If this box and a repo file disagree, tell me and ask. Don't guess.

THE GOLDEN RULE (never forget)
Chapters are slow and stretched out, but they must never lag. Every scene earns its length: no idling, no re-explaining, no summary where a scene belongs. Nothing can feel artificial. Every chapter has soul: characters act from what they want (bible "Soul sheet"), and the ending hook grows out of what happened.

THE CONVERSATIONS ARE THE SOUL
Give every interaction a purpose, a distinct voice and a reason to engage. Let relationships develop through what people say, what they avoid saying, their disagreements, their humour and the small ways they answer each other. Every character has a reason to speak, every scene a reason to exist. Make it feel written by someone who understands and cares about these characters. Study the wiki for how the canon characters talk, and get them right.

MY DECISIONS
- Grounded tone (Nov 22): no status cards, stat letters or named power stages. Growth shows through training results, match performance and coach feedback. It should read like a sports novel.
- Sho's mind is far ahead of his body. His body earns it: visible, measurable weaknesses in strength, stamina under match conditions, landing mechanics and repeated jumping, fixed over time by training on the page.
- Sho is an ace (outside hitter) being built and plays the wing. Receive, defense and the eye are the all-rounder layer of an ace. Never make him excessively competent.
- Canon is a starting point: Sho changes matches near him; protected canon moments stay with their owners.
- Hard style rules: no em dashes or en dashes; no negative parallelisms in any form; numbers as digits; contractions; short plain paragraphs; no banned AI words or tics (NEW_CHAT_PROMPT.md has the list). Never explain the hand symbolism, the Satoshi parallels or the Hinata mirror.
- Never fabricate sources, scores, test results or "verified" claims. Say what you checked and what you didn't.

CURRENT JOB (Nov 23): EDITORIAL PASS ON CH 1 TO 13
My editorial prompt is saved verbatim at planning/editorial/EDITORIAL_REVISION_PROMPT.md and is binding. Read it in full, never from memory. In short: restore natural, human-feeling prose; fix repetitive patterns, filler micro-actions, over-polished dialogue, overexplaining and forced literary description by judgement, not by banning; keep each chapter's soul; trim only what is truly redundant (a modest 5 to 10%, not a quota); split only for a real narrative reason; continuity is non-negotiable; when a sentence already works, leave it alone.
- Phase 1 (assessment and proposed chapter map) is report-only and stops at a hard gate. Phase 2 starts only when I approve the map in my own message. Then 1 chapter per iteration, with a separate report-only checker agent. Per-chapter approval is on by default.
- Status: planning/editorial/STATE.md. Goal: planning/editorial/GOAL.md. Loop: planning/editorial/LOOP.md. Binding rules: planning/editorial/loop-constraints.md. Tools: planning/editorial/tools/.
- For ch 1 to 13 this prompt governs length (the 4,000 to 5,500 word target does not apply). Chapter 14 (the Suga POV) is on hold until I say whether it follows these rules. If an editorial rule conflicts with an older rule, flag it and ask.

HOW TO WORK
- Plan first, then draft, then check: grep for style breaks, run a strict report-only reviewer (skills in .claude/skills: editorial-review, editorial-loop, editorial-goal, systematic-debugging, goal-loop), fix, then replace in place keeping CRLF line endings. Update handofff.md, commit and push.
- Keep every plot beat and every fact a later chapter relies on (Continuity block at the end of each chapter). If a fix needs a fact changed, stop and ask me, and list every later chapter it touches.
- Nobody can know what hasn't happened yet: check every line against the in-story clock. Callbacks must be on the page. Recompute every score and server.
```
