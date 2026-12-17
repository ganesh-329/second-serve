# Prompt 01: Research (rules, match mechanics, canon spine, Satoshi's world)

Read `planning/rewrite/prompts/00_START_HERE.md` in full first. This prompt changes no chapter. **Keep it light (Ganesh, Dec 17): this research is a reference that stops plot holes, not a study.** Write only what a chapter could get wrong, in short plain notes. Links to the rulebook PDFs are enough; don't save the files. The rotation checker (Step 3) matters most. Everything goes in `planning/research/` on main, then main is merged into duet/webnovel.

Ganesh's ask: "research the rules in 2012, 2013 and everything of volleyball: how match point is taken, how rotation happens, everything, and compile it to a folder." Also: the wiki is our source for canon. The story is set in canon's 2012 school year (April 2012 to January 2013), with 2012's real weekdays (Ganesh, Dec 14: "IT SHOULD HAVE BEEN 2012"; bible, "Calendar"). The rules changed between the 2011 to 2012 and 2013 to 2016 editions, so research both and say which applied when.

## Step 0: Set up
1. Clone or fetch the repo; check out main and duet/webnovel; `git pull` both.
2. Read `CLAUDE.md`, `NEW_CHAT_PROMPT.md`, `handofff.md` (top and "Next"), and `planning/arc4/11_training_research.md` (done Dec 17: training, nutrition, hang time, net heights, the 2012 club guideline). Don't redo what 11 already covers; link to it.
3. Create `planning/rewrite/PROGRESS.md` and `planning/rewrite/DECISIONS.md` if they don't exist (one heading each, then the log). Create `planning/research/README.md` listing the files this prompt will write. Commit and push ("Research: folder and logs").

## Step 1: The rules in force, April 2012 to January 2013
Write `planning/research/volleyball_2012/RULES_2012.md`.
1. Find the official FIVB "Official Volleyball Rules" editions that cover this period (the 2011 to 2012 edition, and the 2013 to 2016 edition that came next). Prefer fivb.com or the JVA (jva.or.jp) PDFs. If a PDF is reachable, save a copy in `planning/research/volleyball_2012/sources/` with its URL and the date you fetched it in `sources/README.md`. If you can't download it, record the URL and what you read.
2. Find the Japan Volleyball Association rulebook (6人制, 規則) for the 2012 season if it exists online, and the national high school rules (the Inter-High, run by 全国高体連, and the Spring High, 春高バレー / 全日本バレーボール高等学校選手権大会). Record what you could and couldn't find.
3. In plain English, one short section each, with the rule number and the source tag:
   - Court, net heights (high school boys 2.40 m at prefectural qualifiers, 2.43 m at nationals: confirm for 2012 or mark [unsure]), antennae, the ball used in Japanese high school play in 2012.
   - Team: players on court, the libero (how many, where they may play, replacements vs substitutions, the libero's overhand set in front of the attack line), captain, uniforms and numbers.
   - Scoring: rally point, sets to 25 with a two-point lead and no cap, the deciding set to 15, best of three vs best of five (which rounds at the Inter-High prelims, Spring High prelims and Spring High nationals used which in 2012 to 2013; mark what you can't confirm).
   - **Match point and set point**: what they are, how they're won, deuce, who serves after each point.
   - **Rotation**: the six positions, rotating clockwise when the receiving team wins the serve, the overlap rule at the moment of the serve (front/back and left/right pairs), positional faults, what happens after a fault, who serves first in each set and how the deciding set's toss works.
   - Service: the eight-second rule, toss, foot faults, the net-touching serve (legal since 2009: confirm), screening.
   - Playing the ball: three hits, the block touch not counting, double contact and catch (and how strictly referees called them), back-row attack, the attack line, attacking a serve.
   - Net and centre line: the 2012 rule on touching the net (this changed in the 2013 to 2016 edition: state exactly what changed and when), crossing the centre line, reaching over.
   - Interruptions: timeouts per set, technical timeouts (FIVB events had them at 8 and 16; say whether Japanese high school play used them in 2012 or mark [unsure]), substitutions per set and the rules on returning to the same position, injury, the coach's role, cards and sanctions, delays.
   - Officials and signals: first and second referee, line judges, scorer; the hand signals a reader would see.
   - Anything that changed between 2012 and today that a modern reader or writer might get wrong. Make this a separate table: "Rule today | Rule in 2012 | Source".
4. Commit and push ("Research: 2012 to 2013 rules").

## Step 2: How a match actually runs (for writing scenes)
Write `planning/research/volleyball_2012/MATCH_MECHANICS.md`, plain English, written for a novelist:
1. A whole point from serve to ball down: where each of the six players stands in serve receive (common 2012 high school systems: 5-1 with a libero, three or four passers), who passes, the setter's run from the back row, the attackers' approaches, the block, the cover.
2. Timing a writer needs: how long a rally takes, how long a set takes, a timeout (30 seconds), the gap between sets, how much a player can think or say during a point (almost nothing: say what's realistic), how far a voice carries in a gym full of cheering.
3. Positions and what each does: setter, outside hitter (wing spiker), opposite, middle blocker, libero; a pinch server; a back-row defensive sub. How a coach uses a sub, and the rule on going back in.
4. Common plays in 2012 Japanese high school: the quick (A, B, C), the back set, the broad, the pipe; read blocking vs commit blocking; a tool off the block; line vs cross; float serve vs jump serve vs jump float.
5. A table of things that are physically impossible or illegal that fiction often gets wrong (one player digging and then setting the same ball; talking at length during a rally; seeing a far detail from the wrong side of the court; a sub going in mid-rally; a libero attacking above the net). Use this table in prompt 03.

## Step 3: A rotation and score checker
Ganesh hates score and server mistakes. Build a small tool so nobody has to do it by hand again.
1. Write `planning/research/volleyball_2012/rotation.py` (standard library only, Python 3). Input: a plain text match log, one line per rally: the starting lineups of both teams (positions 1 to 6), who serves first, then each rally's winner (and optionally substitutions and libero swaps). Output: the score after every rally, who served it, both teams' rotations, and any error (a server out of order, a libero serving where the rules don't allow it, a sub returning to the wrong position, a set ending wrongly).
2. Write `planning/research/volleyball_2012/MATCH_LOG_FORMAT.md` with the format and two worked examples.
3. Test it: reconstruct one real set from the book whose Continuity block records rotations (for example ch 4's 3v3 set 1, or ch 29 set 2 from 17-20). Run the tool. Record the output and every mismatch you find between the tool and the book's text in `planning/research/volleyball_2012/TOOL_TEST.md`. Don't fix the book here: mismatches go to prompt 03.
4. Run it with `python3 -I`. Commit and push ("Research: rotation checker").

## Step 4: The canon event spine (the shared ground)
Ganesh: "wiki is our source of basis... some events are common after all." Prompt 04 needs a clean list of what canon does, so the rewrite can diverge sideways without breaking the spine.
1. Extract the wiki dump (see 00, rule 2). Use the largest revision of each page.
2. Write `planning/research/canon_spine/SPINE_2012.md`: every canon event from Karasuno's first club day (April) to the Spring High (January), in order, one row each: date or season, episode/chapter if known, the event, who owns it (whose moment it is), and the wiki page it came from. Include the matches with set scores, the training camps, the exams, Ukai's arrival, Asahi's and Noya's return, the quick's breakdown and the new quick, Yachi joining, Tsukishima's "it's just a club" and the moonrise, Yamaguchi's serve, the Spring High prelims bracket, the Shiratorizawa final, and the Tokyo matches up to Kamomedai. Mark the moments the bible calls protected (they stay with their owners).
3. Write `planning/research/canon_spine/VOICES.md`: for each main canon character (Karasuno, Seijoh's main four, Nekoma's main five, Fukurodani's Bokuto and Akaashi, Date Tech's Aone and Futakuchi, Shiratorizawa's Ushijima and Tendo, Kamomedai's Hoshiumi), five lines: how they talk, what they want, what they never do, two short sample lines from the wiki's quotes (tag [wiki: page]), and the core the wiki gives them (example: Tanaka's core is fortitude, not noise). The bible's "How these people talk" may already cover some: point to it and add only what's missing.
4. Commit and push ("Research: canon spine and voices").

## Step 5: Satoshi's world (background for prompt 04)
Ganesh wants more of Matsumoto Satoshi's dreams and life. Decided (Dec 17): Satoshi was an orphan; the book never explores his parents; nobody from his life exists in Nagi's world. Prompt 04 proposes the rest (Ganesh approves it). This step gathers the real-world ground so it's true to life. Write `planning/research/satoshi_world/BACKGROUND.md`:
1. University volleyball in the Kansai region (Satoshi's university team was in Osaka): the league structure (Kansai University Volleyball League), the season, the Japan Intercollegiate (全日本インカレ, held in Tokyo in December), what a university ace's year looks like, how V.League clubs scout university players.
2. The ACL tear at about 20: what the surgery and the year of rehab were like in that era, and why a comeback to elite level often fails.
3. What a V.League video analyst does: software in use in the 2010s and 2020s (Data Volley and its successors; check), the working hours, scouting trips, the relationship with coaches. The bible says Satoshi did this for eight years and died at his desk at 3:14 a.m.
4. Growing up as an orphan in Osaka: children's homes (児童養護施設) and foster care in Japan, school life and club sport for a child in care, how such a child reaches a university team (sports recommendation, scholarships), and what happens when he leaves care at eighteen. Keep it factual and respectful; it's background for his dream, not a misery story. Work out the years his life ran from the bible's facts if you can, and say how; if the bible doesn't fix them, say so.
5. Everything tagged with sources. No invented facts about Satoshi himself in this file.
6. Commit and push ("Research: Satoshi's world").

## Step 6: Finish
1. Update `planning/research/README.md` with every file and a one-line description.
2. Add one line to `handofff.md` under Status pointing to `planning/research/`.
3. Merge main into duet/webnovel (`git checkout duet/webnovel && git pull && git merge --no-edit origin/claude/ecstatic-sagan-930qnw`), push.
4. Post your final note: what's in the folder, what you couldn't confirm (the [unsure] list), and any book errors the tool test found (count only; details go to prompt 03).
