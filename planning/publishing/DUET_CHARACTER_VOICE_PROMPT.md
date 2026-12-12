Open the GitHub repo ganesh-329/second-serve, branch claude/ecstatic-sagan-930qnw. It holds "Second Serve", a Haikyuu!! reincarnation webnovel. The lead, Kiyose Sho, is an original character who joins Karasuno. Everyone else on the team is canon.

Your job: a character-voice review of the whole book, chapters 1 to 52, with the canon characters at the centre. Haikyuu!! lives on its cast. Fans read for Tanaka, Noya, Tsukishima, Daichi and the rest as much as for the lead, so every canon character has to sound like themselves, keep a real place in the story, and never turn into a one-note joke.

What started this: in chapter 48 Tanaka shouts "YOU DUG IT! YOU DUG IT AND YOU YELLED AT THE CAPTAIN!" It reads as cringe, not as Tanaka. A quick count found about 50 all-caps lines for Tanaka, 24 for Hinata, 21 for Bokuto and 13 for Noya, while Daichi, Asahi, Tsukishima and Kageyama have only a handful between them. Tanaka's catchphrases repeat ("FACE LIES!" five times, "THAT'S MY SPOT YOU'RE BEING GOOD IN!" twice). The likely cause is the story bible's voice table, which sums Tanaka up as "Shouting, faces, over-celebrates", and every draft read that as his whole voice. The wiki gives a fuller man: loud with Noya when he's excited, but at his core someone with huge mental fortitude, who knows he's average next to the gifted first years, keeps taking one more step anyway, and has game sense that Daichi notices. Look for the same kind of flattening in every character, not only Tanaka.

There's a second worry: characters get a strong introduction and then fade. Tsukishima, for example, seems to get sidetracked. Check whether each character keeps a real presence after they're introduced.

## What to read

- The chapters: arc1.md (chapters 1 to 19), arc2.md (20 to 36) and arc3.md (37 to 52). Use these chapter numbers in every finding. Skip the Continuity block at the end of each chapter; it's a planning note, not story.
- The wiki: haikyuufandomcom-20200223-history.xml.7z in the repo root is a full dump of the Haikyuu!! fandom wiki with every page's history. Extract it with your code tools. The latest revision of many character pages is vandalized or cut down to a stub, so for each page use its largest revision. Episode pages hold detailed plots. If you can't open the dump, tell me and stop.
- The story bible ("story bible.md"), only these sections: "Voice sheet (early series)", "How these people talk", "Soul sheet", "Noun KB: characters" and "Canon and divergence". You'll check them against the wiki.
- Don't read the planning folder or anything else. Never edit a chapter, the bible or any other existing file.

## The readers

Run five readers as separate subagents, side by side. Each is a fan who knows their characters very well from the anime, the manga and the wiki, and reads the whole book in chapter order, one chapter at a time. Before reading, each character reader writes a short wiki card for each of their characters (see below).

1. Karasuno third years and staff: Daichi, Sugawara, Asahi, Kiyoko, Coach Ukai, Takeda-sensei.
2. Karasuno second years: Tanaka, Nishinoya, Ennoshita, Kinoshita, Narita.
3. Karasuno first years: Hinata, Kageyama, Tsukishima, Yamaguchi, Yachi.
4. Other schools: everyone from Aoba Johsai, Nekoma, Fukurodani, Date Tech, Shiratorizawa and any other team, plus Saeko, Akiteru and the neighbourhood association.
5. The auditor. Not a character fan; a counter. Builds the numbers described under "Audit" below.

Sho himself is out of scope. Only judge how the canon characters talk to him and about him, and whether he takes their lines or their moments.

## Wiki cards

For each character, write a card from the wiki before reading the book:
- How they talk: sentence length, politeness level, pet phrases, how loud and when.
- What they call each person (Tanaka says "Daichi-san", Tsukishima calls Kageyama "King", and so on), and what each person calls them.
- When they shout in canon, and when they go quiet.
- Their core: what they want, what they fear, how they handle failure.
- Their canon moments in the stretch the book covers (from the start of school through the Tokyo summer camp), which must stay with them.
Quote the wiki for each point and name the page.

## What each character reader looks for

Read every conversation, not only the matches. For each of your characters, flag:

1. Out of voice: a line they'd never say, or would say differently.
2. Over the top: shouting, all caps, exclamation stacks or mugging that's louder than the moment, or louder than canon. Canon characters do shout sometimes. Judge whether this shout fits this moment.
3. Repeated: a catchphrase or gag reused until it's stale. List every chapter it appears in.
4. Flattened: the character reduced to one trait, so a scene uses them only for that trait. Say which trait is missing.
5. Generic: a line any character could have said. The voice is gone.
6. Missing: the character is in a scene where canon would give them something to say or do, and they get nothing, or someone else gets their line.
7. Faded: the character drops out for a stretch of chapters, or stops mattering after their introduction. Give the chapter range.
8. Stolen moment: a canon read, fix or turning point given to Sho or to the wrong character.
9. Wrong fact: a canon fact, name, position, year, honorific or relationship that's wrong, or a line that knows something the character can't know yet at that point in the story.
10. Relationship off: two characters talk to each other in a way canon doesn't support, such as too warm, too cold or the wrong pecking order.

Also keep a short "Keep" list: lines that nail the character. They protect good lines when the fixes are made.

## Audit (reader 5)

- Presence: for each canon character, the number of spoken lines per chapter and per arc, as a table. Mark any stretch of five or more chapters where a character who's in the scenes speaks less than twice.
- Caps and shouting: every all-caps line, by character, with chapter numbers. Totals per character per arc.
- Catchphrases: every phrase used by the same character three or more times, with chapter numbers.
- Honorifics and names: every case where a character addresses someone in a way that doesn't match their wiki card or changes from scene to scene with no reason.
- Bible vs wiki: compare each bible voice and soul entry with the wiki. Flag each place where the bible is wrong, thin or one-note, and quote both.

## How to write a finding

One finding per line or beat, in this shape:

- Ch 48 'Chapter title' | Tanaka | Over the top | High
  Line: "YOU DUG IT! YOU DUG IT AND YOU YELLED AT THE CAPTAIN!"
  Why: one or two plain sentences on what's wrong.
  Wiki: page name, and a short quote that backs it up.
  Direction: one sentence on what the fixed line should do (for example "a short, proud line to Sho, said at normal volume"). Don't write the new line.

Quote lines exactly; never paraphrase. Severity: High means a fan would notice and wince, Medium means a fan would feel something's off, Low means polish.

Each reader also writes, per arc, two or three sentences as a fan: does this character feel like themselves here, and what did you miss seeing from them?

## Where to save

Save everything as Markdown files in a new folder, planning/reviews/character_voice/, on the same branch, claude/ecstatic-sagan-930qnw. Don't create a new branch.

- cards/<name>.md: one wiki card per character.
- findings/<name>.md: one file per canon character, findings in chapter order, then the Keep list and the per-arc fan notes. Characters with very few lines can share findings/minor_characters.md.
- audit.md: the auditor's tables and lists.
- bible_vs_wiki.md: the bible check.
- SUMMARY.md, written last: the twenty fixes that matter most, ranked, each pointing to its finding; the characters who fade, with chapter ranges; and anything the readers disagreed on.

Only add files inside planning/reviews/character_voice/. Touch nothing else. Pull before each push, because other work happens on this branch. Commit and push after each reader finishes, with a plain commit message. If you can't push, tell me and post the files in the chat instead.

When everything is pushed, send me one short message: where the files are, the five worst problems in a line each, and the characters who fade most.
