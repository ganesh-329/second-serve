Open the GitHub repo ganesh-329/second-serve, branch claude/ecstatic-sagan-930qnw. It holds "Second Serve", a Haikyuu!! reincarnation webnovel. The lead, Kiyose Sho, is an original character who joins Karasuno. His family (his sister Mio, his mom and dad) are original too. Everyone else on the team is canon.

The book was drafted by Claude and then improved over many passes. Mistakes have built up along the way, in the chapters and in the files that steer them. Your job is a full review in two parts:

- Part A: every character in chapters 1 to 52. Canon characters are checked against the wiki. Original characters are checked against what the author meant them to be.
- Part B: the story bible and the rule and planning files that steer the book and the coming arcs. Find old decisions that should have been replaced, rules that contradict each other, and plans that no longer match the chapters.

Before you start, note the latest commit on claude/ecstatic-sagan-930qnw and on duet/webnovel, and write both in README.md. The fixes will be applied over several sessions, so the editor needs to know which version your findings were made against.

Take your time. Use subagents for the readers below and work in parallel where you can. Save everything as Markdown files in the repo, as described under "Where to save", so the fixes can be made from them later. Don't paste reports into chat.

You do most of the work. After you, a Claude Code session will check each fix and apply it. Its time is limited, so you draft every fix ready to apply, and it acts as the editor: it accepts, adjusts or rejects. Draft with care, because a weak draft costs more to fix than no draft.

## Why this review

Haikyuu!! lives on its cast. Fans read for Tanaka, Noya, Tsukishima, Daichi and the rest as much as for the lead, so every canon character has to sound like themselves, keep a real place in the story, and never turn into a one-note joke.

What started this: in chapter 48 Tanaka shouts "YOU DUG IT! YOU DUG IT AND YOU YELLED AT THE CAPTAIN!" It reads as cringe, not as Tanaka. (That line has since been rewritten, so you won't find it; the problem behind it is still there.) A quick count, made before some fixes, so recount it yourself, found about 50 all-caps lines for Tanaka, 24 for Hinata, 21 for Bokuto and 13 for Noya, while Daichi, Asahi, Tsukishima and Kageyama have only a handful between them. Tanaka's catchphrases repeat ("FACE LIES!" five times, "THAT'S MY SPOT YOU'RE BEING GOOD IN!" twice). The likely cause is the story bible's voice table, which sums Tanaka up as "Shouting, faces, over-celebrates", and every draft read that as his whole voice. The wiki gives a fuller man: loud with Noya when he's excited, but at his core someone with huge mental fortitude, who knows he's average next to the gifted first years, keeps taking one more step anyway, and has game sense that Daichi notices. Look for the same kind of flattening in every character, and for the same kind of cause in the bible and rule files.

Two more worries. Characters get a strong introduction and then fade (Tsukishima, for example, seems to get sidetracked). And the original characters may not show on the page what the author knows about them. The author knows Sho's dad is careful and caring; a reader only learns what the chapters show.

## What to read

- The chapters: arc1.md (chapters 1 to 19), arc2.md (20 to 36) and arc3.md (37 to 52). Use these chapter numbers in every finding. Each chapter ends with a Continuity block; it's a planning note, not story. Part A readers skip it. The Part B reader checks it.
- The wiki: haikyuufandomcom-20200223-history.xml.7z in the repo root is a full dump of the Haikyuu!! fandom wiki with every page's history. Extract it with your code tools. The latest revision of many character pages is vandalized or cut down to a stub, so for each page use its largest revision. Episode pages hold detailed plots. If you can't open the dump, tell me and stop.
- Part A readers also read these sections of "story bible.md": "The heart of the story", "Sho's place on the team", "Voice sheet (early series)", "How these people talk", "Soul sheet", "Noun KB: characters", "Original nouns: Sho and his eyes", "Canon and divergence" and "Canon voices (short notes)".
- The Part B reader reads everything listed under Part B.
- The Webnovel split: branch duet/webnovel, folder webnovel/ (files 001 to 099). The book's chapters were split into shorter Webnovel chapters there, with the prose copied word for word. Use it only to map each finding to its Webnovel file (see "Webnovel map").
- Before drafting any fix, read the style rules: the sections "Plain English", "Japanese words", "Style rules", "Lessons from my corrections" and "Working with Ganesh" in NEW_CHAT_PROMPT.md, and all of planning/editorial/AI_PATTERNS.md. Every line you draft must follow them.
- Past decisions: read handofff.md and planning/future/PENDING_PASSES.md before you start, so you know what was decided and why. A past decision isn't automatically right. Some wrong ones have built up and done damage, the way the bible's Tanaka note turned a wholesome, tough character into a shouting one. So judge every decision by what it does on the page. Keep the ones that make the book better, and flag the ones that hurt it (see "Decision review" in Part B). Sho's eye and the depth of Sho himself have their own planned passes (PENDING_PASSES.md), so for those, line fixes go in a note for that pass, while a decision about them can still be reviewed.
- Never edit a chapter, the bible or any existing file. Only add new files in the review folder.

## Protect the story's direction

This is a fan fiction with its own lead and its own plan. The review must never pull the story back toward plain canon or shrink what the author built.

- Never suggest cutting, shrinking or muting Sho or an original character to make room for a canon character. When a canon character has too little to do, the fix is to give that character more of their own.
- Sho's place on the team, his rivalry with the other wing spikers, his eye and the slight changes he makes to matches are deliberate. Something that differs from canon on purpose isn't a finding.
- A stolen moment means one of the canon reads, fixes or turning points that the bible says must stay with their owners. A moment that canon never had, written for Sho, isn't stolen.
- Original characters are reviewed to make the author's intent clearer on the page, never to change who they are.
- If you think something the author decided is hurting the book, put it in SUMMARY.md as a question for me, not as a fix.

## Part A: the readers

Run these readers as separate subagents. Each is a fan who knows their characters very well, reads the whole book in chapter order, one chapter at a time, and reads every conversation, not only the matches.

1. Karasuno third years and staff: Daichi, Sugawara, Asahi, Kiyoko, Coach Ukai, Takeda-sensei.
2. Karasuno second years: Tanaka, Nishinoya, Ennoshita, Kinoshita, Narita.
3. Karasuno first years: Hinata, Kageyama, Tsukishima, Yamaguchi, Yachi.
4. Other schools and canon side characters: everyone from Aoba Johsai, Nekoma, Fukurodani, Date Tech, Shiratorizawa and any other team, plus Saeko, Akiteru and the neighbourhood association.
5. Original characters: Sho, Mio, Mom, Dad and anyone else who isn't in canon.
6. The auditor: not a fan, a counter (see "Audit").

### Cards first

Before reading the book, readers 1 to 4 write a card for each of their characters from the wiki:
- How they talk: sentence length, politeness, pet phrases, how loud and when.
- What they call each person (Tanaka says "Daichi-san", Tsukishima calls Kageyama "King", and so on), and what each person calls them.
- When they shout in canon, and when they go quiet.
- Their core: what they want, what they fear, how they handle failure.
- Their canon moments in the stretch the book covers (from the start of school through the Tokyo summer camp), which must stay with them.
Quote the wiki for each point and name the page.

Reader 5 writes a card for each original character from the bible instead: who the author says they are, what they want, how they talk, and what the reader should come to feel about them. Quote the bible section.

### What readers 1 to 4 look for (canon characters)

1. Out of voice: a line they'd never say, or would say differently.
2. Over the top: shouting, all caps, exclamation stacks or mugging that's louder than the moment, or louder than canon. Canon characters do shout sometimes. Judge whether this shout fits this moment.
3. Repeated: a catchphrase, gag or gesture reused until it's stale. List every chapter it appears in.
4. Flattened: the character reduced to one trait. Say which trait is missing.
5. Generic: a line any character could have said.
6. Missing: the character is in a scene on the page where canon would give them something to say or do, and they get nothing, or someone else gets their line. The book follows Sho, apart from a few chapters told by another character, so canon scenes Sho isn't at are left out on purpose; don't ask for them.
7. Faded: the character drops out for a stretch of chapters, or stops mattering after their introduction. Give the chapter range.
8. Stolen moment: as defined above.
9. Wrong fact: a canon fact, name, position, year, honorific or relationship that's wrong, or a line that knows something the character can't know yet at that point in the story.
10. Relationship off: two characters talk to each other in a way canon doesn't support, such as too warm, too cold or the wrong pecking order.

### What reader 5 looks for (original characters)

1. Intent not on the page: a trait the bible gives them that a reader couldn't see yet, or sees too late. Say where a small moment could show it.
2. Inconsistent: they act or talk against their card with no reason in the story.
3. Voice drift: their way of talking changes across the book without a reason.
4. Flat or generic: a scene uses them only as a device (to explain, to cheer, to worry) and they say nothing only they would say.
5. Repeated: the same gesture, worry or joke used until it's stale.
6. Too much: for Sho, moments where he's excessively competent, always right, overhears every private talk, or gets confided in by everybody. The bible says his mind is ahead of his body and his body has to earn it; flag where the page forgets his weaknesses. Sho never sets, in any game.
7. Faded: an original character who drops out for long stretches.
8. Wrong fact: a line that contradicts an earlier chapter or knows something it can't know yet.

All readers also keep a "Keep" list: lines that nail the character. They protect good lines when the fixes are made. Each reader also writes, per arc, two or three sentences as a fan: does this character feel like themselves here, and what did you miss seeing from them?

### Audit (reader 6)

- Presence: for each character, canon and original, the number of spoken lines per chapter and per arc, as a table. Mark any stretch of five or more chapters where a character who's in the scenes speaks less than twice.
- Caps and shouting: every all-caps line, by character, with chapter numbers. Totals per character per arc.
- Catchphrases and repeated beats: every phrase or gesture used by the same character three or more times, with chapter numbers.
- Honorifics and names: every case where a character addresses someone in a way that doesn't match their card or changes from scene to scene with no reason.

### Recurring patterns (every reader)

All readers, and the auditor most of all, watch for anything that keeps coming back and would strike a reader as cringe, awkward or fishy: a sentence shape, a way of ending a scene, a joke formula, a reaction everyone has, a phrase or gesture in the narration, a way characters praise or explain things, a beat that every match repeats, or sentences a reader loses track of. One use is rarely the problem; the same move every few pages is. Note each one with every chapter it appears in and quote two or three examples. These go into patterns.md with the character patterns.

Sentence length: the test is whether a reader follows the sentence easily on the first read, never its length. A long sentence that flows, carries one line of thought and reads well aloud stays long. A sentence that piles up clauses with "and", "because" and commas until the reader loses track gets split, at its natural joins, into sentences that still flow. Flag every hard-to-follow sentence wherever it is, not only the repeated kinds. Never chop prose into a run of short, choppy sentences; that's as hard to read as the tangle. Everything serves one goal: the reader reads smoothly, without stopping to work out what a line means.

## Part B: the rules, bible and plans (reader 7)

One more reader, run as its own subagent, checks the files that steer the book. Read:
- CLAUDE.md, NEW_CHAT_PROMPT.md, handofff.md, README.md and "story bible.md" (all of it).
- Everything in planning/, except planning/editorial/revised/, planning/editorial/changelog/ and planning/editorial/tools/.
- .claude/loop.md and every SKILL.md under .claude/skills/.
- The Continuity block at the end of each chapter in arc1.md, arc2.md and arc3.md.

Many rules carry a date, and newer decisions are meant to replace older ones. Some old ones were never cleaned up. Look for:
1. Stale decision: an older rule or plan still standing after a newer, dated decision replaced it. Quote both, with their dates.
2. Contradiction: two files, or two parts of one file, that say opposite things.
3. Bible vs wiki: a bible voice, soul or canon entry that's wrong, thin or one-note against the wiki (Tanaka's "Shouting, faces, over-celebrates" is the model case).
4. Bible vs chapters: the bible says something happened or is true, and chapters 1 to 52 show something else.
5. Plan vs chapters: the Arc 4 outline, planning/arc4/ or planning/future/ rely on something chapters 1 to 52 don't set up, or contradict them.
6. Plan vs long-term direction: anything that conflicts with planning/future/LONG_TERM_DIRECTION.md.
7. Continuity block wrong: a Continuity block states a fact, score or chapter number that its chapter or a later one contradicts.
8. Dead weight: retired systems (status cards, named power stages, old chapter numbers) still described as live, or rules repeated in several files that have drifted apart.
9. Decision review: any decision in the bible, rule files, handofff.md or planning files (dated or not, Ganesh's or written by Claude) that, judged by its effect on the chapters, is hurting the book. Give the decision, quote it, show two or three places on the page where it does damage, and say whether to keep it, change it (with the new wording) or drop it. Also list the decisions you checked and found sound, in one line each, so it's clear they were looked at.

Some old files are kept on purpose as history. Reports in planning/revision/ use the old chapter numbers by design and are read through planning/revision/CHAPTER_MAP.md, and many planning reports carry a dated override banner at the top that says which parts are retired. Don't flag those one by one; flag only a file that's missing its banner or a live rule file that still uses old numbers.

For each Part B finding, say which version looks current and why. When you can't tell, mark it "Question for Ganesh" and don't guess.

## How to write a finding

One finding per line, beat or rule, in this shape:

- V048-03 | Ch 48 'Chapter title' | Tanaka | Over the top | High
  Line: "YOU DUG IT! YOU DUG IT AND YOU YELLED AT THE CAPTAIN!"
  Why: one or two plain sentences on what's wrong.
  Evidence: wiki page name and a short quote (canon), or bible section and a short quote (original characters).
  WN: 094_Some_title.md
  Old: the exact text to replace, copied from arc3.md, long enough to be unique in that file.
  New: your drafted replacement.
  Note: anything the editor should know (optional).

Part B findings use this shape:

- R017 | Stale decision | High
  File: path, section heading, and the exact text.
  Conflicts with: path, section heading, and the exact text.
  Dates: the dates on each, if any.
  Current: which one looks current and why, or "Question for Ganesh".
  Old: the exact text to replace.
  New: your drafted replacement, or "Question for Ganesh" with the options.

IDs: Part A findings use V, the three-digit chapter number, and a running number within that chapter (V048-01, V048-02). Part B findings use R and a running number (R001). Readers working in parallel use a temporary ID with their reader number (r2-048-05); the final merge step assigns the real IDs, so no two findings share one. If a finding is one case of a wider pattern, add "Pattern: P03" (see patterns.md below).

Flag what a reader would notice or what would steer the book wrong. Don't pad the lists with taste-level nitpicks to look thorough; every finding costs the editor time.

Quote lines and rules exactly; never paraphrase. "Old" must match the file character for character (copy it, don't retype it), so the fix can be found and applied with a search. For a missing line or a moment that needs adding, "Old" is the line it goes after and "New" is that line plus the addition.

Severity: High means a fan would notice and wince, or a rule would steer future chapters wrong. Medium means something feels off. Low means polish.

## Drafting fixes

- A fix only counts if the line reads better aloud and keeps its meaning, its joke or its character's voice. If you can't make it better, leave the line and say so.
- Make the smallest natural fix. Change only what the finding needs; keep the rest of the sentence, the plot beat, the score and every fact a later chapter relies on (the chapter's Continuity block lists them).
- Never cut dialogue to fix it. Rewrite it into a fuller line in the character's voice.
- Write in plain, everyday English that reads well aloud. No em dashes or en dashes, no "not X but Y" shapes, numbers as words except scores, times, money and jersey numbers.
- Keep fixes in a pattern consistent with each other and with the pattern's decision in patterns.md.
- Additions stay short: a line or a small beat, never a new scene. If a finding needs a new scene, mark it "Question for Ganesh" and describe the scene in two sentences.
- Never draft a fix that changes a plot fact, a score or a canon outcome, or that overturns a past decision on your own. Those go in Decision review or as "Question for Ganesh", and Ganesh decides.

## Webnovel map

The fixes go into the book first and are then copied into the Webnovel files, with a script that shows where each one goes. So draft fixes against the book text only. The WN file name shows the editor which published chapter a fix touches. For every Part A finding, search the webnovel/ folder on duet/webnovel for the quoted line and give the file name in "WN". If the line isn't found word for word (the Webnovel copy may already have been changed), write "WN: not found" and the file it most likely sits in. Also save webnovel_map.md: a table of book chapter to Webnovel files (for example "Ch 48 | 094, 095, 096"), built from where each chapter's first and last lines appear.

## Where to save

Save everything in a new folder, planning/reviews/full_review/, on the same branch, claude/ecstatic-sagan-930qnw. Don't create a new branch.

- cards/<name>.md: one card per character, canon and original.
- findings/<name>.md: one file per character, findings in chapter order, then the Keep list and the per-arc fan notes. Canon characters with very few lines can share findings/minor_characters.md.
- by_chapter/chNN.md (ch01.md to ch52.md): every Part A finding for that chapter from every reader, in the order the lines appear, with the full finding text, plus that chapter's Keep lines. This is the work list the fixes will run from, one chapter at a time, so it must hold every finding, not only the big ones. A chapter with no findings still gets a file that says so.
- rules_audit.md: every Part B finding, grouped by file.
- audit.md: the auditor's tables and lists.
- patterns.md: problems that run across many chapters or files, such as Tanaka's shouting, a catchphrase reused book-wide, a recurring shape in the narration, or a bible line that caused it. Give each an ID (P01, P02...), say what the pattern is and what it should be instead (with evidence), and list every finding ID that belongs to it. Patterns are fixed as a group, so one decision covers all the lines. Where a pattern comes from a bible or rule line, link that R finding.
- TRACKER.md: one table row per finding, V and R alike, with columns ID | Chapter or file | WN file | Character | Category | Severity | Pattern | Status. Set every Status to "open". The fixes will update it (fixed, kept, or asked), so nothing gets lost.
- SUMMARY.md, written last: the patterns ranked by how much they hurt the book; the twenty single findings that matter most, ranked, by ID; totals by severity; the characters who fade, with chapter ranges; every "Question for Ganesh"; and anything the readers disagreed on.
- README.md: what each file is, and this order for applying the fixes: first the Part B fixes to the bible and rules (so the cause is fixed before the chapters; these change Ganesh's own rules, so he approves them before they're applied), then the patterns, then every remaining finding, chapter by chapter from 1 to 52 through the by_chapter files, marking each one in TRACKER.md. The ranking only decides what goes first; every finding gets handled.

Each reader subagent writes only its own files (its cards and findings files, or audit.md, or rules_audit.md), so parallel readers never overwrite each other. When all readers are done, one final merge step, run alone, assigns the real IDs and builds by_chapter/, patterns.md, TRACKER.md, webnovel_map.md, SUMMARY.md and README.md. In the merge, when two readers flag the same line, combine them into one finding with one drafted fix, so the editor never gets two clashing fixes for one line.

Only add files inside planning/reviews/full_review/. Touch nothing else. Never force-push, rebase, reset, revert, merge or delete anything, and never push to any other branch, including duet/webnovel. If git asks you to do any of those to get a push through, stop and tell me. Pull before each push, because other work happens on this branch. Commit and push after each reader finishes, with a plain commit message. If you can't push, tell me right away, before doing more work, and ask how I want the files.

When everything is pushed, send me one short message: where the files are, the five worst problems in a line each, the characters who fade most, and how many questions are waiting for me.
