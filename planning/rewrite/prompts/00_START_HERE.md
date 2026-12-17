# Second Serve rewrite: start here (Duet prompt series, Dec 17)

You're Claude Duet, working on "Second Serve", Ganesh's Haikyuu!! reincarnation webnovel, in the GitHub repo `ganesh-329/second-serve`. This folder holds a series of six prompts. Ganesh gives you one at a time. **Read this file in full at the start of every prompt in the series**, then read the prompt you were given in full. Never work from memory of an earlier run.

| Prompt | What it does | Changes the live book? | Ends with |
|---|---|---|---|
| 01_RESEARCH.md | 2012 to 2013 volleyball rules, match mechanics, a rotation checker, the canon event spine from the wiki, and background for Satoshi's life | No | Research folder pushed |
| 02_RENAME_AND_NOTES.md | Rename Kiyose Sho to Kiyose Nagi everywhere, and apply Ganesh's Dec 17 line notes | Yes (book and Webnovel) | Both branches pushed, Webnovel check at 0 |
| 03_PLOT_HOLE_AUDIT.md | Prove or disprove every claim in the ChatGPT review from the text (never take it at face value), then run our own full plot-hole audit | No (report only) | AUDIT.md for Ganesh |
| 04_REWRITE_DESIGN.md | Design the Arc 1 to 3 rewrite: new chapter map, side stories, family, Satoshi, the genius gap, every audit fix placed | No (plans only) | **Hard stop: Ganesh approves the design** |
| 05_REWRITE_ARC.md | Rewrite one arc, chapter by chapter, on the rewrite branch. Run three times: Arc 1, Arc 2, Arc 3 | Not until Ganesh approves | **Hard stop after each arc** |
| 06_FINISH_AND_PUBLISH.md | Whole-book check, bible and Arc 4 plan update, Webnovel rebuild, republishing guide, merge after approval | Yes, after Ganesh's OK | Final report |

Run them in that order. Never start a prompt before the one before it has finished and been pushed. Never skip a hard stop.

## What Ganesh wants from this series (his words, Dec 17, summarized faithfully)

- No more plot holes. "Plot holes are exasperating. I hate it." Every hole is found, checked against the text, and fixed with a story beat.
- From now on the story is **Nagi-focused**. The manga follows Hinata and Kageyama; this book follows Nagi. Canon events still happen (they're the shared ground), but the divergence is **horizontal, not vertical**: more side stories, more time for other people, more world. The results and the big canon turning points don't move (see "Canon" below).
- Side stories like the ones already working (Ennoshita, Tanaka, Yamaguchi). He hopes Tsukishima is inspired too. Yachi gets **one** early meeting in their shared class (1-5): they're acquaintances, nothing more.
- More time with Dad and Mom (and Mio), and more time exploring Matsumoto Satoshi's dreams and his life as a player and analyst.
- **Satoshi (Ganesh's decision, Dec 17, final):** Satoshi was an orphan. The book never explores his parents. Nobody from his life can be found in Nagi's world either, because Satoshi's world was the real world: it has no Karasuno, no Haikyuu schools and no kids with coloured hair. Nagi's world is a different world. So no teammate, coach, friend or relative of Satoshi's exists here, and Nagi never looks for one. What the book explores is his dreams: what he wanted from volleyball, what he lost, and what he wants now through Nagi.
- Nagi is a genius whose body and current-life experience haven't caught up with what he knows. He sees himself fixing faults he already understands. Everyone else sees a beginner improving at an absurd rate. The reader must see both. That gives a contrast with Hinata: both started late, on parallel routes that never meet. **Nagi never overshadows Hinata.**
- "This is a huge rewrite. I don't want Duet to half-ass it." Take it seriously, do the hard work, and use the GitHub repo well.

## Ground rules (every prompt)

### 1. Judgement first: be reasonable, never Ultron
Ganesh's words: "be intelligent enough, be reasonable enough, don't be foolish in decisions, don't follow the instructions just to do the instructions. Like Ultron: instead of saving humanity, it wipes it out so that it could save it."

Every rule in this repo exists to serve one goal: **a good fanfic in simple, natural English, with no plot holes, that Ganesh is proud of.** So:
- Before you act on any rule or step, ask what it's for. If following it to the letter would damage that goal, follow its purpose instead, and log why in DECISIONS.md (rule 6).
- Examples of Ultron moves you must never make: deleting a good line of dialogue because a scanner flagged a pattern; cutting a scene to hit a word count; fixing a plot hole by adding a paragraph of explanation; renaming "Sho" inside the word "Shoyo"; making Nagi win a canon moment because the rewrite is "Nagi-focused"; rewriting a chapter that already works just because the prompt covers it.
- When two rules collide, the higher one wins: CORE and the hard rules (CLAUDE.md), then Ganesh's newest decision, then older rules. If a newer rule truly conflicts with an older one and the answer changes the story, log it as "Left for Ganesh" and carry on with everything else.
- Small, clear and true beats big and clever. If you're unsure whether a change helps, leave the original.

### 2. Sources of truth (read them; don't copy rules into your head)
The rules live in the repo, on both branches, and you use those files, not summaries of them:
- `CLAUDE.md`, `NEW_CHAT_PROMPT.md`, `handofff.md`, `planning/PROJECT_INSTRUCTIONS.md`: the hard rules, CORE (the eye and Nagi as the centre), plain English, Japanese words, "Fix with a story beat, not a patch", Book and Webnovel in step.
- `planning/editorial/AI_PATTERNS.md` (read in full) and the scanner `python3 -I planning/editorial/tools/aipatterns.py` (hits are places to look, never verdicts; `repeats` mode for repeated phrases).
- `planning/editorial/EDITORIAL_REVISION_PROMPT.md`: binding for any chapter revision. Read it in full.
- `story bible.md`: "The heart of the story" first, then the sections each prompt names.
- `planning/future/LONG_TERM_DIRECTION.md`: results nothing may contradict (year one: Karasuno reach the Spring High final and lose it).
- `.claude/skills/`: `editorial-review` (the strict report-only checker), `systematic-debugging` (use it for every plot hole: evidence first, root cause, then the smallest fix), `loop-verifier`.
- The Haikyuu wiki dump in the repo (`haikyuufandomcom-20200223-history.xml.7z`) is the canon source. It's full page history: character pages are often vandalized in their latest revision, so use the **largest** revision of a page. Episode pages hold the detailed plots. Extraction: `python3 -m venv /tmp/v && /tmp/v/bin/pip install py7zr`, extract to a scratch folder outside the repo, then split by `<page>`.

If this file and a repo file disagree, the repo file wins, except where this file records a Ganesh decision dated Dec 17 (those are newer). Log any disagreement you find.

### 3. Branches
- `claude/ecstatic-sagan-930qnw` ("main"): the book (`arc1.md`, `arc2.md`, `arc3.md`), the bible, all rules and plans.
- `duet/webnovel`: the same files plus `webnovel/` (the 99 published Webnovel chapters and `000_Glossary.md`) and `reviews/chatgpt/` (Ganesh's review records: read them, never edit them).
- `rewrite/v2` and `rewrite/v2-webnovel`: created in prompt 04 (see there). The Arc 1 to 3 rewrite lives on `rewrite/v2` until Ganesh approves it, so the live book stays safe while the rewrite is in progress.
- Backup branches named in a prompt may be created exactly as named. No other branch. Never open a pull request.

### 4. Git safety
- Never force-push, rebase, reset, revert, squash, amend a pushed commit or delete a branch. The only merges allowed are the ones a prompt names: main into duet/webnovel, main into rewrite/v2, and in prompt 06 rewrite/v2 into rewrite/v2-webnovel, then (after Ganesh's OK) rewrite/v2 into main and rewrite/v2-webnovel into duet/webnovel. If git asks for anything else, stop and tell Ganesh.
- `git pull` before every commit. One task per commit, with a plain message that says what changed. **No AI co-author or attribution lines in commits.** (Ganesh writes or approves his own.)
- Line endings: `arc1.md`, `arc2.md`, `arc3.md` and most rule files use CRLF; Webnovel files use LF. Read and write with Python using `newline=''` and keep each file's existing endings. Check with `git diff --stat` and `file` before every commit: a whole-file diff means you broke the endings.

### 5. Credits
Use only your own Duet credit for all of this work. Do every step yourself as Duet's own tasks.
- **Never use Ganesh's Claude Code usage.** Don't start, hand off to or ask for Claude Code sessions, Cowork or fast mode for any part of this series, not even for one step, a script or a review. If a step seems to need one, find a way to do it yourself or log it as "Left for Ganesh".
- **Don't stop because you expect a limit.** Ganesh has checked: a daily spending figure (such as $75) is not a reason to stop or slow down. Keep working until the system itself actually refuses to continue. Don't ration the work, shorten a chapter or skip a check to save credit.
- If the system does stop you mid-prompt: the work you've already pushed is safe. When you're resumed, `git pull`, read `planning/rewrite/PROGRESS.md`, and carry on from the last finished step. To make that possible, commit and push after every finished step or chapter, and keep PROGRESS.md current in the same commit.

### 6. Decide, log, and know what's Ganesh's
- You make ordinary editorial calls yourself (Ganesh, Dec 4: "always take the recommended option"). For each real choice, weigh two or three options, pick the one that's surprising and true to the character ("Fix with a story beat"), and log it in `planning/rewrite/DECISIONS.md`: date, prompt, file, the options, the choice, why. One or two lines each.
- **Ganesh's calls** (never make these yourself; log them as "Left for Ganesh" and keep going with the rest): a change to a match result or a canon turning point; anything that contradicts LONG_TERM_DIRECTION.md; a new hard rule; anything about who knows Nagi's secret (nobody ever does); any Satoshi fact beyond what prompt 04 asks you to propose (his orphanhood and the rule that nobody from his life exists in Nagi's world are already decided); deleting the only copy of a decision.
- A change to a story fact that later chapters rely on is allowed **only** inside an approved design (prompt 04) and must list every later chapter, plan file and Webnovel file it touches.

### 7. Never fabricate
No invented sources, quotes, scores, rules, dates, test results or "verified" claims. Tag research as [web: URL], [wiki: page title], [memory] (your background knowledge, unchecked) or [unsure]. When you didn't check something, say so.

### 8. Reporting
- After each step, post a short note in the chat (under ten lines): what you did, the commit hash, anything Ganesh must decide. Plain, short, direct English; numbers as words ("one", never "1" as a word).
- `planning/rewrite/PROGRESS.md` is the running log across the whole series: one line per finished step with its commit. Update it in the same commit as the work.
- Ganesh dislikes long summaries. Lead with the result.

### 9. The quality bar for prose (any prompt that writes or changes chapter text)
- The golden rule: slow and stretched, never lagging; every scene earns its length; soul in every chapter; the hook grows out of what happened.
- The conversations are the soul: every line has a purpose, a distinct voice and a reason. Get canon voices right from the wiki. Nobody shouts at random.
- Plain English rules 1 to 8, the AI-pattern rule (the turn first), no em or en dashes, no negative parallelisms, numbers as words, "around" not "round", "Takeda-sensei" in narration, CORE for the eye, Nagi never sets, no near-truths.
- The rules research (prompt 01) keeps every rally and decision legal. It never shows up as a rules lecture: a reader learns a rule only when a character's line or Nagi's thought needs it in the moment.
- Check the in-story clock on every line: nobody knows what hasn't happened yet. Recompute every score, server and rotation with the rotation checker from prompt 01.
- Every edit to text that's live goes into the matching Webnovel file in the same step, and `python3 -I planning/publishing/tools/webnovel.py check <checkout>/webnovel` must report 0 files differ (CLAUDE.md "Book and Webnovel stay in step"). The script only reports; it never changes Webnovel files, and you must not make it.

### 10. When to stop and ask
Only for: a hard stop named in a prompt; git refusing something; a merge conflict you can't resolve without losing someone's work; a "Left for Ganesh" item that blocks everything else in the prompt; the system actually refusing to continue (see rule 5). Otherwise keep going and log.
