# Unattended editorial run: Arc 1, Arc 2, then a light Arc 3 pass

Written Dec 4, 2026 for the `/goal` and `/loop` prompts in this folder. Ganesh's Dec 4 message extends the editorial pass from ch 1 to 13 to **ch 1 to 34**, then a **light pass on ch 35 to 50**. Where this file and an older file disagree on scope, path limits or approval mode, this file wins for the run. Everything else in `planning/editorial/` still binds.

## Read once per session (not per chapter)

`CLAUDE.md`, `planning/editorial/loop-constraints.md`, `planning/editorial/STATE.md`, `planning/editorial/EDITORIAL_REVISION_PROMPT.md` (binding, in full), `NEW_CHAT_PROMPT.md` (hard style rules), skills `editorial-loop` and `editorial-review`. Re-read the editorial prompt after any compaction.

## What changes for this run

- **Scope.** Ch 1 to 34 at the depth Phase 1 set for ch 1 to 13. Ch 14 to 34 have no Phase 1 entry: write a 5-line assessment at the top of the chapter's change log (purpose, what works, what drags, what to keep, light or moderate). Ch 35 to 50: **light** only (fix clear pattern problems A to E, dialogue polish and style breaks; no condensing; 0 to 3% change is normal).
- **Files you may edit.** Add to the loop-constraints list: `arc2.md` and `arc3.md` (only through `chapter.py replace`), `planning/automation/**`, `planning/publishing/**`, and `planning/editorial/tools/chapter.py`. Still never: `story bible.md`, chapters 51+, the reports in `planning/revision/`.
- **Approval mode.** `chapter_approval: per-chapter` (Ganesh, Dec 4 08:02 UTC): drafts and checks may run ahead, with each revised chapter copied to project files for him; `chapter.py replace`, commit and push happen only after his approval (one OK may cover several chapters).
- **Plain English (Ganesh, Dec 4).** The rule in `NEW_CHAT_PROMPT.md` ("Plain English") binds makers and checkers from ch 20 on, and a sweep of the ch 13 to 19 drafts. Dec 8 change: "short words" became "everyday words" and "cut every word that isn't needed" became "cut padding and repetition, keep the small words that make a sentence flow; never clipped or telegraphic; readability beats word count". The checker rejects any line a reader would have to stop and decode, original or new, and gives a plain replacement.
- **Recommended options (Ganesh, Dec 4 08:49).** Take the recommended option on every flag and story-fact question instead of asking; list each choice in the chapter's change log and the note to Ganesh.

- **Cultural references (Ganesh, Dec 4).** The rule in `NEW_CHAT_PROMPT.md` ("Cultural references explained") binds makers and checkers on every chapter, and a sweep of ch 1 to 21. The checker rejects any Japanese custom, holiday, food, object, phrase or volleyball term a non-Japanese reader wouldn't know, left unexplained at its first use, and gives a short in-scene clause for it.

- **The eye is grounded (Ganesh, Dec 4, hard rule).** THE EYE IS GROUNDED (Ganesh, Dec 4, hard rule for every chapter and every file). Nobody, Sho included, sees anything that isn't there: no ghost, no pale shape, no points of light, no skeleton, no glowing or burning limb, no lines, trails or trajectories. Anime and manga draw such images for the audience only; this book describes what Sho experiences instead. When the eye fires, the gym noise drops away, and for about a second he takes in everything about a player at once (shoulder, hips, the arm coming through, where they look); his gut adds it up, time seems to slow, and he knows the move a blink before the body makes it. Nobody else notices anything. Its cause: years of volleyball and film changed how his eyes and nerves work, plus something more that came with his second life, which he can't explain (ch 6 gives his guess once; never a lecture). Keep the costs physical: tired or burning eyes, lost depth, headaches, and the read arriving later and less sure when he is worn out. The word "ghost" is never used for the eye in prose or notebook entries. Older planning files that describe the old images are overridden by this rule.
- **"Around" for direction (Ganesh, Dec 7).** Write "around", never "round", for direction or position ("turned around", "looked around", "came around the corner", "a towel around his neck") (Ganesh, Dec 7). "Round" stays only for a shape or a stage of a tournament ("the round red magnet", "round two") and in "round and round".
- **Shortened paragraphs keep their intent (Ganesh, Dec 7).** A shortened paragraph must keep its intent (Ganesh, Dec 7). Cut only when the reader can still tell what the beat was for: a joke, a reaction, a reason, a payoff. If a cut hides the point, restore enough to make it land. Example: in ch 2 the ball landing on Sho's head keeps "*Bonk.*" and Tanaka falling over laughing.
- **No guessing (Ganesh, Dec 7).** Never leave the reader guessing (Ganesh, Dec 7). If a line depends on something the reader hasn't been told or can't see (who has the key, why a character reacts the way he does, what a half-finished sentence was going to say, what a callback points to), say it on the page in plain words. A reaction needs a reason the reader can see; a trailing "..." must still make its meaning clear.
- **Canon changes only slightly (Ganesh, Dec 10).** Canon changes only slightly (Ganesh, Dec 10). Sho affects the matches near him, "but not that much". Canon reads, fixes and turning points stay with their owners: in the Inter-High Seijoh match Hinata shouts the quick calls, Oikawa decodes them himself and calls the early timeout on purpose to rattle Kageyama, and Suga's hand signals are the fix. Sho never solves a canon problem for someone else. Karasuno can also grow in good ways that don't come from Sho.
- **Takeda-sensei (Ganesh, Dec 10).** Sho's narration calls the advisor "Takeda-sensei", never bare "Takeda" (Ganesh, Dec 10). Dialogue keeps "Takeda-sensei" or "Sensei".
- **Long-term plan (Ganesh, Dec 10).** Long-term results (Ganesh, Dec 10) live in `planning/future/LONG_TERM_DIRECTION.md`: in Sho's 1st year Karasuno reach the Spring High final and lose it; his 2nd and 3rd years are planned there. Nothing a chapter says may contradict it. Don't build lore or chapters from it until Ganesh starts that work.
- **The heart of the story (Ganesh, Dec 10).** The heart of the story (Ganesh, Dec 10): read the bible's first section, "The heart of the story", before planning any chapter. Haikyuu has no villains, only passionate athletes pushing each other to grow; Sho's presence should push the others to grow and burn with more passion; and the story is about youth and passion, starting again from the bottom after losing everything, and going on with no regrets, even without reaching the top.
- **No splits, merges or renumbering.** If a chapter seems to need one, write it in `STATE.md` Flags and keep going with the next chapter.
- **Length.** The 5 to 10% orientation of the editorial prompt applies to ch 14 to 34 too. It is never a quota, and never a reason to squeeze sentences (Ganesh, Dec 8: readability beats word count).
- **Ch 19 to 21.** Handoff says their dialogue was judged artificial and "stay as they are". Revise them like the others under the editorial prompt (that note predates the pass); flag in their change log anything that needs Ganesh's call.

## First iteration only: tooling

`chapter.py` reads only `arc1.md`. Make it pick the arc file by chapter number (1 to 18 `arc1.md`, 19 to 34 `arc2.md`, 35 to 50 `arc3.md`), make `stats` and `check` accept a range, then run `chapter.py check 1 50` and confirm "round trip OK" before touching any chapter. Commit that alone.

## One chapter per iteration (orchestrated to keep the main context small)

The main session only orchestrates. Chapter text never enters the main context; agents read files and return short reports.

1. **Pick.** `git pull`. Read only the `STATE.md` table. If `paused: yes`, stop. Take the lowest chapter whose status isn't `done` (add rows for 14 to 50 when first needed). A chapter left in `drafting` or `checking` restarts from its arc file. Set it to `drafting`.
2. **Maker agent** (fresh context, model opus). Prompt: "You are the maker for chapter N of Second Serve. Follow `planning/automation/RUN.md` step 2 and the `editorial-loop` skill's Plan and Build steps." The maker: extracts the chapter, writes the must-survive list to `planning/editorial/changelog/chNN.md`, edits, runs `lint.py`, `chapter.py stats`, `chapter.py facts`, saves `planning/editorial/revised/chNN.md` and the change log, and returns at most 10 lines: word delta, lint result, facts misses explained yes/no, flags.
3. **Checker agent** (fresh context, model opus, report-only, never the maker). Prompt: "Review chapter N with the `editorial-review` skill. Inputs: original via `chapter.py extract`, `revised/chNN.md`, `changelog/chNN.md`." Writes its full report to `planning/editorial/changelog/chNN_review.md` and returns the verdict plus the numbered findings in at most 15 lines.
4. **Reflect.** REJECT: send the findings to a new maker agent (same step 2 prompt plus "fix these findings, change nothing else"), then re-check. 3 attempts maximum, then mark `escalated`, flag it, and move to the next chapter. ESCALATE_HUMAN: mark `escalated`, flag it, move on.
5. **Deliver.** On APPROVE: `chapter.py replace N ...`, `chapter.py check`, update the `STATE.md` row (`done`, words, attempts) and one line in `handofff.md`.
6. **Publishing split.** Add a row to `planning/publishing/SPLITS.md` (see `planning/automation/PUBLISHING.md`). Never change prose for a split.
7. **Commit and push.** `git pull --no-rebase`, then one commit whose subject starts exactly `Ch N done:` (the notification hook keys on it), e.g. `Ch 14 done: arc1.md updated, checker APPROVE (attempt 1), -4.2%`. No AI co-author lines. Never open a PR. Then send a push notification if the tool exists: `Ch N fully revised. <delta>. <flags or "no flags">`.
8. **Report** one line: `Ch N done · <delta> · attempts n/3 · next: ch M · on track: yes/no`.

## Stop the whole run when

- Every chapter 1 to 50 is `done` or `escalated`; or
- `paused: yes`; or
- a fix would change a story fact (continuity, score, timeline, who knows what) and it blocks every remaining chapter; or
- git push fails 4 times.

Never mark the run achieved by weakening a check, a Continuity bullet or the checker rubric. On stopping, list escalated chapters and open flags in one short message.
