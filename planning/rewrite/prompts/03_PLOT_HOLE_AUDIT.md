# Prompt 03: Plot-hole audit (report only)

Read `planning/rewrite/prompts/00_START_HERE.md` in full first. This prompt changes **no** chapter. It produces the list that prompt 04 designs fixes for.

Ganesh: "There are so many plot holes from the ChatGPT review. I don't know how much of it is true, but plot holes are exasperating. I hate it." Your job is to find out exactly what's true, then find what ChatGPT missed. **Never take the ChatGPT review at face value.** Treat every claim in it as unproven until you've proved it yourself from the book's text, the rules or the wiki. Its verdicts, severities and labels ("Strongly supported", "Major") count for nothing; ChatGPT also said it didn't extract the wiki. Half of this prompt is checking ChatGPT; the other half, Step 2, is our own audit, and Step 2 is not optional or shortened because Step 1 found little. Be a detective, not a critic: a plot hole is something a careful reader can **prove** is wrong or unexplained from the text. Taste goes in a separate list.

Work on main (after prompt 02, so the name is Nagi). The ChatGPT records are on duet/webnovel in `reviews/chatgpt/` (CONSOLIDATED.md, ARC_1.md, ARC_2.md, ARC_3.md, OPENING_001_006.md, ARC1_007_015.md, INDEPENDENT_LEDGER.md, SOURCE_MAP.md). They cite Webnovel file numbers (001 to 099); map them to book chapters with `planning/publishing/tools/webnovel_map.tsv`. Read them; never edit them.

## Method (use the `systematic-debugging` skill's discipline for every finding)
For each suspected hole:
1. **Evidence.** Quote the exact lines (book chapter and line number, plus Webnovel file) that create it. No quote, no finding.
2. **Reproduce.** Show the contradiction: the two lines that can't both be true, or the line and the fact (rule, canon, clock, distance, rotation) it breaks. For scores and servers, run `planning/research/volleyball_2012/rotation.py` and paste its output line.
3. **Verdict.** One of: **Confirmed hole** (provably wrong), **Unexplained** (not wrong, but a reader can't tell why; breaks "never leave the reader guessing"), **Already fixed** (by prompt 02 or an earlier commit: say which), **Not a hole** (the text already explains it: quote where), **Preference** (taste, not logic).
4. **Root cause.** Why it happened. Many holes share one cause: for example "Nagi has to be in the room, so he overhears", "a number changed and its scene didn't", "a fix in one chapter missed its callback", "the clock of a day doesn't add up". Name the cause, and group findings by it. Fixing a cause once beats patching ten symptoms.
5. **Severity.** Major (a reader stops believing the story), Minor (a careful reader notices), Cosmetic.
6. **Fix idea.** One line, as a story beat (CLAUDE.md "Fix with a story beat, not a patch"), and every chapter, plan file and Webnovel file it would touch. Don't write the fix here.

## Step 1: Check every ChatGPT finding
1. Read CONSOLIDATED.md, then each arc report. List every finding (SS-001 to SS-070 and any unnumbered ones in the arc reports and ledgers).
2. For each, apply the method above. Many will be **Already fixed** by prompt 02 (for example SS-006, the dig and set by one player) or **Preference**. Say so plainly.
3. Write `planning/rewrite/audit/CHATGPT_CHECK.md`: a table, one row per finding: ID | Webnovel file | book ch | ChatGPT's claim in one line | verdict | evidence (line refs) | root cause | severity.
4. At the top, a five-line summary: how many confirmed, unexplained, already fixed, not a hole, preference. Commit and push.

## Step 2: Our own full audit
ChatGPT read the book once. You'll check it by category, which finds what a straight read misses. For each category, go through **every** chapter 1 to 52 and the Continuity blocks. Write one file per category in `planning/rewrite/audit/`:

1. **CLOCK.md: time and calendar.** Build a day-by-day calendar of the whole book (date, weekday, what happens, chapter). Use the story year 2012 with its real weekdays (Ganesh, Dec 14; bible "Calendar"; `planning/arc4/10_structure.md` "Why these dates"), canon's season (wiki), school terms, exams, Golden Week, the Inter-High prelims, Tokyo trips, camp days. Then check every clock time, "yesterday", "tomorrow", "since Tuesday", "two weeks", every travel time (Nagi's house is a twenty-minute walk from the school gate; he can run it in twelve), opening hours (a bakery isn't open at four in the morning), daylight, weather and what school the characters should be in at that hour. Flag gaps (ChatGPT noted a missing two weeks between Webnovel 065 and 066).
2. **KNOWLEDGE.md: who knows what, and when.** For every important fact (the eye, the notebook pages, each tell, the bet with Mio, the nosebleed, the knee, the eye clinic results, the hand-up rule, injuries, test scores), list who learns it, in which scene, and how. Then check every later line where someone acts on it: could they know? Flag every overheard private talk and decide whether Nagi could physically hear it (CORE habit 2: he hears too many).
3. **PLACES.md: where everyone is.** For every scene, who's present and where they stand. Check lines of sight and hearing (a balcony across a gym with drums; the bench vs the court; the far side of a net), who's at morning practice, who has the gym key, who locks up, where the station, the bakery, the sports shop and the eye clinic are. Draw a simple map of Nagi's neighbourhood and the school from what the book says, and flag contradictions.
4. **MATCHES.md: every match, set, score, server and rotation.** For each match in ch 1 to 52: reconstruct the lineups, run every recorded score path through `rotation.py`, and check each rally on the page against the rules in `RULES_2012.md` and the impossible-plays table in `MATCH_MECHANICS.md` (one player digging and setting; long talk mid-rally; a sub mid-rally; reading a tell from the wrong side). Check every canon match's result and set scores against the wiki.
5. **CANON.md: canon events and voices.** Using `planning/research/canon_spine/SPINE_2012.md` and `VOICES.md`: every place the book changes a canon event, says a canon line, or has a canon character act. Is the change horizontal (a side story, a new scene, Nagi present at the edge) or vertical (a canon moment, read or fix taken from its owner)? Flag every vertical change, and every line a canon character says that the wiki's version of them wouldn't (Kageyama's "Against the upperclassmen" was one).
6. **NAGI.md: the hard rules on Nagi.** The eye (CORE: grounded, freezes the first time, costs stamina, probability before nationals, never visible; no Haki before ch 52), the ace being built (at least one line of the ace per chapter), never sets, never overshadows Hinata, praise rationed (who praises him, chapter by chapter: count it), "teach me" asks that a former university ace shouldn't need (Ganesh's hypocrite test: list every ask and judge each one), repeated proof of talent (ChatGPT priority 4), "eight years" and big-number repeats. Satoshi (Ganesh, Dec 17): he was an orphan and nobody from his life exists in Nagi's world. Flag every line that contradicts that or invites someone to look him up (ch 52's "Matsumoto. Number 5." / "Nobody's heard of him." fits it; check what Hinata could do with the name).
7. **THREADS.md: setups and payoffs.** Every promise, bet, object, line or question planted in ch 1 to 52 (the key, the puddings, the magnet, Oikawa's tell, Suga's English, Ikkei's return, Kenma's ears, Hinata's question about Matsumoto, the shoes, the notebooks). For each: where planted, where paid, or still open. Open threads are fine if Arc 4 pays them: check `planning/arc4/` and say which.
8. **PEOPLE.md: the cast's time on the page.** For each recurring character (Karasuno, family, Yachi, Shimada, Ikkei, the opponents), the chapters they appear in and whether their own story moves. This is input for prompt 04's side stories (Ganesh wants more time for others, more for Dad and Mom, more for Satoshi). Note who has no arc of their own.

Commit and push after each file ("Audit: clock", "Audit: knowledge", and so on).

## Step 3: The master list
1. Write `planning/rewrite/audit/AUDIT.md`:
   - A top summary for Ganesh in under fifteen lines: the number of confirmed holes by severity, the five root causes that produce most of them, and how much of the ChatGPT review held up.
   - The root causes, each with its findings listed under it (ID, chapter, one line).
   - A table of every confirmed and unexplained finding (from Step 1 and Step 2), with a stable ID (`H-001`...), severity, chapters, root cause and the fix idea.
   - A separate short "Preference" list. These aren't holes; prompt 04 may use them.
2. Don't fix anything in the book in this prompt, even a typo. Typos go in the table too.
3. Update `planning/rewrite/PROGRESS.md` and `handofff.md` Status (one line). Commit and push main; merge main into duet/webnovel and push.
4. Post your final note: the top summary only, and the path to AUDIT.md.
