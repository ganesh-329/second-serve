Open the GitHub repo ganesh-329/second-serve, branch claude/ecstatic-sagan-930qnw. It holds "Second Serve", a Haikyuu!! reincarnation webnovel. Kiyose Sho, fifteen, is a first year at Karasuno. A stray ball to the face brings back the memories of Matsumoto Satoshi, a college outside hitter whose knee ended his playing at twenty, who then spent nine years as a V.League video analyst and died at his desk at twenty-nine. Sho now carries both lives. His family (his sister Mio, his mom and dad) are original characters; the team and the rivals are canon.

Your job is two passes the author has been saving for later, done together because they touch the same lines:

- The eye pass: Sho's eye (his reads of other players) has to be grounded, clear and memorable, and it has stopped being any of those. It drifts into a shonen power-up.
- The Sho depth pass: who Sho is beyond the eye. His past life, his analyst years, his mental blocks, how much he loves volleyball, his solo training and his knowledge, shown on the page so readers feel them.

You do most of the work: you read, you design, and you draft every fix ready to apply. A Claude Code session will then check each fix and apply it, and the author approves the design first. Take your time and use subagents. Save everything as Markdown files in the repo (see "Where to save"). Don't paste reports into chat.

Before you start, note the latest commit on claude/ecstatic-sagan-930qnw and on duet/webnovel, and write both in README.md, so the editor knows which version your findings were made against.

## The author's words come first

Read planning/future/PENDING_PASSES.md in full before anything else. It holds the author's own words for both passes (verbatim), his summary of what he wants, and every reader note that was held back for these passes. Treat his verbatim words as the brief. The summaries and reader notes are evidence, not orders.

The heart of it, in his words: Sho always had the skills; his body couldn't keep up. His mind, instincts and theory are ahead. He trains alone on weekends, looks after his nutrition and knows a great deal, but readers don't see that he knows it. He isn't a one-trick pony: if the eye failed one day, he'd still have other tools. He is not a shonen hero powering up battle by battle. And the core of the book: as adults there's always something we want to redo, but life is cruel, and most people wouldn't change their ways even with a second life. Sho is actually trying.

On the eye, in his words: make it as grounded as possible, with a light supernatural edge from the rebirth, "not too much". Real anticipation is reading body cues (weight shifts, shoulder angles, footwork, rhythm), pattern recognition and game sense from studying habits (film study), scanning with your head up, and footwork and balance so you can recover when you guess wrong, all trained by drills. Future sight and reading every tiny movement like a machine are fiction. The ch 6 line "Maybe whatever had brought him back had done something to them too." stays; it is the light edge. "Surprise me."

## What the readers said

A two-reader beta read of the whole book finished today. Its final notes point straight at these passes:

- The eye drifts into a power-up: a nosebleed at Seijoh, then whole rallies with no pain, then it comes when he asks ("If you'd like to come", three times in one day), then it gets counted like a stat ("Three people. He could hold three", later "all six"), then Mio gives it a One Piece name in a box ("Observation Haki").
- Nearly every smart rival and adult stops to clock Sho (Kuroo, Kenma, Oikawa again and again, Ikkei, Ukai, Nekomata). He overhears every private talk, everyone confides in him, and Asahi or Tanaka keep coming off the floor so he can play.
- The book knows how to make him earn it: the best stretches are the ones where he's wrong, gets read, freezes, loses 15-9 and laughs about it. It just doesn't trust that, and every few chapters "it gives him the answer instead".
- The Satoshi reveal landed blurry for a reader who doesn't know canon. (Since fixed for consistency: Osaka is only Satoshi's home and university team, and every gym memory is in Sendai, at an away tournament the spring before the knee went. Check that it now holds everywhere.)

PENDING_PASSES.md section 3 lists every earlier reader note for these passes, by chapter. Use them, and check each against the current text; some have already been fixed.

## What to read

- The chapters: arc1.md (chapters 1 to 19), arc2.md (20 to 36), arc3.md (37 to 52). Use these chapter numbers. Each chapter ends with a Continuity block: a planning note listing facts later chapters rely on. Read it, but don't review it as story.
- "story bible.md": all of "The heart of the story", "Sho's place on the team", "Original nouns: Sho and his eyes" (including "The eye: how it grows" and "Meta Vision: how the map grows"), "Soul sheet", "Canon and divergence", and the Arc 3 and Arc 4 sections on the eye.
- planning/future/LONG_TERM_DIRECTION.md: where the story goes. Nothing you design may contradict it.
- planning/arc4/: the plan for the next arc, so your design sets up what it needs.
- CLAUDE.md and NEW_CHAT_PROMPT.md: the hard rules and the style rules. Before drafting any line, read "Plain English", "Japanese words", "Style rules", "Lessons from my corrections" and "Working with Ganesh" in NEW_CHAT_PROMPT.md, CLAUDE.md's "Fix with a story beat, not a patch", and all of planning/editorial/AI_PATTERNS.md.
- The wiki dump haikyuufandomcom-20200223-history.xml.7z in the repo root, when you need canon (use each page's largest revision; the latest is often vandalized).
- The Webnovel split: branch duet/webnovel, folder webnovel/. Use it only to name the Webnovel file each finding sits in.
- Never edit a chapter, the bible or any existing file. Only add new files in the review folder.

## Rules the design must keep

- The eye is grounded (hard rule): Sho never sees anything that isn't there. No ghosts, lights, gridlines, glowing limbs or silhouettes. Only what he notices and what he knows, in plain words; for a moment it can feel like time slows.
- Sho never sets, in any game.
- There was no ban on the new quick at the camp; Karasuno kept trying it in games.
- Canon changes only slightly. Canon reads, fixes and turning points stay with their owners.
- No villains. Every rival has their own stakes.
- Never explain the hand symbolism, the Satoshi parallels or the Hinata mirror. Show them; let the reader connect them.
- Fix with a story beat, not a patch: when something is missing, the fix is a moment that happens, never a line that explains.
- Kids talk like kids: no analyst vocabulary in a teenager's mouth. Sho's analyst knowledge shows in what he notices, does and writes, and in his thoughts.
- Never make Sho excessively competent. His body has to earn what his mind already knows.
- Past decisions aren't automatically right. Some wrong ones have built up and done damage (the bible's Tanaka note made a tough, wholesome character into a shouting one). If a decision in the bible or the plans is what pushes the eye toward a power-up or bends the book toward Sho, say so, and recommend keeping, changing or dropping it. The author decides.

## The readers

Run these as separate subagents. Each reads the whole book in chapter order, one chapter at a time, and writes only its own file.

1. The eye tracker. Every moment the eye works, fails or is mentioned, as a table: chapter, the exact line, what triggered it, what he actually noticed (is it a real body cue?), what it cost, what it gave him, and whether it broke a rule. Then the eye's real arc across the book as it stands: where it grows, where it vanishes for long stretches (both readers missed it in ch 11 to 15), where its costs change without reason (burning eyes, lost depth, headaches, nosebleed, the "stinging isn't burning" rule).
2. The past-life reader. Every mention of Satoshi: his knee, his clubs, his number, Osaka and Sendai, his analyst years, the commentator memory, his death. Check that they agree with each other and with the bible, and that nobody knows what they can't know yet. List the threads readers are waiting on (the knee, the MRI, telling anyone the truth) and where each stands.
3. The Sho depth reader. Where the book shows, or fails to show: his love of volleyball, his mental blocks, his solo training and nutrition, his knowledge (what he notices that a fifteen-year-old wouldn't), his other tools beyond the eye (reading film, positioning, receive technique, patience), and his weaknesses (strength, stamina, landing, repeated jumping). Flag every place the page "gives him the answer instead" of letting him earn it.
4. The skeptical fan. Reads as Reader B did: counts every time an adult or rival clocks Sho, every private talk he overhears, every confession made to him, every time a canon player comes off so he can play, and every quip he has ready for an adult. Says which ones earn their place and which are one too many.

## The design (after the readers, run alone)

Write design.md: one consistent plan for both passes, built from the readers' files. Mark every point "Proposed"; the author approves it before any fix lands.

For the eye:
- What it is, in plain words: the real skills underneath it, and the light rebirth edge on top. How Sho himself understands it (he doesn't know any anime names for it).
- What it costs, as one rule that holds across the book. Choose from the costs already on the page, and say which ones to keep, which to drop, and why. Weigh the nosebleed here.
- When it fails, and what Sho does then. It must fail on the page, at moments that matter.
- How it grows: through drills, film study and losses the reader sees, never through counts, levels or names. Say what replaces "three people", "all six" and "Observation Haki".
- Where it appears across chapters 1 to 52: a chapter-by-chapter line, including where it should be quiet, so readers remember it without it taking over.

For Sho's depth:
- Which of the author's points (love of volleyball, mental blocks, analyst years, solo training, nutrition, knowledge, other tools) each arc should show, and through which small moments, sprinkled across the arcs.
- How the spotlight comes back to the cast: which "clocking", overheard talks, confessions and benchings to keep (the ones that earn it), and which to give back to their owners or cut.
- What the Arc 4 plan needs from chapters 1 to 52 for both passes.

Also list in design.md any past decision you recommend changing, with the quote, the damage on the page and your recommendation, and the "Questions for Ganesh" that only he can answer.

## Findings and drafted fixes

Then turn the design into findings, chapter by chapter. One finding per line or beat:

- E029-02 | Ch 29 'Chapter title' | Eye | Power-up | High
  Line: "the exact line"
  Why: one or two plain sentences.
  Design: the design.md point this follows.
  WN: 058_Some_title.md
  Old: the exact text to replace, copied from the arc file, long enough to be unique.
  New: your drafted replacement.
  Note: anything the editor should know (optional).

Use E for eye findings and D for Sho depth findings, then the three-digit chapter number and a running number. Readers use temporary IDs (r1-029-04); the merge step assigns the real ones. For a moment that needs adding, "Old" is the line it goes after and "New" is that line plus the addition. "Old" must match the file character for character (copy it, don't retype it).

Severity: High means a reader would feel the book cheating or would lose track; Medium means something feels off; Low means polish. Flag what a reader would notice. Don't pad the list.

Drafting rules:
- A fix only counts if the line reads better aloud and keeps its meaning, its joke or its character's voice. If you can't make it better, leave the line and say so.
- Make the smallest natural fix. Keep the plot beat, the score and every fact a later chapter relies on (the Continuity block lists them).
- Never cut dialogue to fix it; rewrite it fuller in the character's voice.
- Additions stay short: a line or a small beat. If something needs a new scene, describe it in two sentences as a "Question for Ganesh".
- Plain, everyday English that reads well aloud. No em dashes or en dashes, no "not X but Y" shapes, numbers as words except scores, times, money and jersey numbers. A long sentence is fine if a reader follows it easily on the first read; split only the ones that tangle, and never chop prose into choppy bits.
- Never change a plot fact, a score or a canon outcome on your own. Those go in design.md as questions.
- When you take a moment away from Sho (an overheard talk, a confession, a benching), give it back to its owner on the page; never just delete it and leave a hole.

## Where to save

Save everything in a new folder, planning/reviews/eye_and_sho/, on the same branch, claude/ecstatic-sagan-930qnw. Don't create a new branch.

- readers/eye_tracker.md, readers/past_life.md, readers/sho_depth.md, readers/skeptical_fan.md: each reader's own file.
- design.md: the proposed design, the decisions to review and the questions.
- by_chapter/chNN.md (ch01.md to ch52.md): every finding for that chapter, in the order the lines appear, with the full text. A chapter with no findings still gets a file that says so.
- TRACKER.md: one row per finding, with columns ID | Chapter | WN file | Pass (eye or depth) | Category | Severity | Design point | Status. Every Status starts as "open".
- SUMMARY.md, written last: the design in ten lines, the five changes that matter most, every "Question for Ganesh", and totals by severity.
- README.md: the two commit hashes, what each file is, and the order for applying: the author approves design.md first, then the fixes go in chapter by chapter from 1 to 52, each marked in TRACKER.md. Every finding gets handled.

Each reader subagent writes only its own file, so parallel readers never overwrite each other. The design, by_chapter files, TRACKER, SUMMARY and README are written by one final step, run alone. If two readers flag the same line, merge them into one finding with one fix.

Only add files inside planning/reviews/eye_and_sho/. Touch nothing else. Never force-push, rebase, reset, revert, merge or delete anything, and never push to any other branch, including duet/webnovel. If git asks you to do any of those to get a push through, stop and tell me. Pull before each push. Commit and push after each reader finishes and after the final step, with plain commit messages. If you can't push, tell me right away, before doing more work, and ask how I want the files.

When everything is pushed, send me one short message: where the files are, the design in five lines, and how many questions are waiting for me.
