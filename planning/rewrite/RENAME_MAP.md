# Rename map: Kiyose Sho is now Kiyose Nagi (prompt 02, Dec 17, 2026)

Ganesh's decision (Dec 17): "Nagi it is." The family name Kiyose stays. The prose never explains what the name means.

## The rule the script applies

| Old | New | How |
|---|---|---|
| `Sho` (and so `Sho's`, `Sho-kun`, `Kiyose Sho`, `*Sho 4*`) | `Nagi` | `\bSho\b`, case-sensitive, word boundaries |
| `SHO` (Mio's shout, the notebook covers, the flyer column, the bible's heading) | `NAGI` | `\bSHO\b`, case-sensitive |

What must not change, and how it is protected:
- `Shoyo`, `Shoyo's`, `SHOYO` (Hinata) and `Shōyō` (wiki tags): a word boundary after `Sho` never matches inside them. Counted before and after.
- Every ordinary word that starts with "sho" (short, shoulder, shoes, shot, shop, should, show, shout, SHOULD, Shohei, Shonen and the rest): the same word boundary. Counted before and after (column "other sho- words" in the script output).
- File and folder names such as `CORE_SHO_AND_EYE.md` and `planning/reviews/eye_and_sho/`: an underscore is part of a word, so `\bSHO\b` never matches there. They stay as they are; renaming them would break every link to them.

## Counts before the rename (`\bSho\b` includes `Sho's`)

Book branch (in-scope files only):

| File | Sho | Sho's | SHO | Shoyo | Endings |
|---|---|---|---|---|---|
| `arc1.md` | 1059 | 159 | 0 | 2 | CRLF |
| `arc2.md` | 839 | 132 | 6 | 0 | CRLF |
| `arc3.md` | 827 | 154 | 8 | 38 | CRLF |
| `story bible.md` | 264 | 52 | 1 | 4 | CRLF |
| `CLAUDE.md` | 20 | 12 | 0 | 0 | LF |
| `NEW_CHAT_PROMPT.md` | 28 | 13 | 0 | 0 | LF |
| `handofff.md` | 163 | 43 | 4 | 0 | CRLF |
| `planning/PROJECT_INSTRUCTIONS.md` | 15 | 7 | 0 | 0 | LF |
| `planning/arc4/01_canon.md` | 22 | 8 | 0 | 0 | LF |
| `planning/arc4/02_ace_science.md` | 40 | 14 | 1 | 0 | LF |
| `planning/arc4/03_tactics.md` | 65 | 26 | 2 | 0 | LF |
| `planning/arc4/04_opponents.md` | 161 | 60 | 6 | 0 | LF |
| `planning/arc4/05_power_system.md` | 42 | 20 | 0 | 0 | LF |
| `planning/arc4/06_soul.md` | 88 | 31 | 12 | 1 | LF |
| `planning/arc4/07_training.md` | 36 | 17 | 2 | 0 | LF |
| `planning/arc4/08_continuity.md` | 84 | 18 | 15 | 1 | LF |
| `planning/arc4/09_divergence.md` | 119 | 45 | 1 | 0 | LF |
| `planning/arc4/10_structure.md` | 220 | 32 | 9 | 1 | LF |
| `planning/arc4/11_training_research.md` | 29 | 7 | 0 | 0 | LF |
| `planning/arc4/BRIEF.md` | 20 | 6 | 1 | 0 | LF |
| `planning/future/LONG_TERM_DIRECTION.md` | 20 | 9 | 0 | 0 | LF |
| `planning/future/PENDING_PASSES.md` | 37 | 8 | 1 | 0 | LF |
| `planning/editorial/AI_PATTERNS.md` | 8 | 1 | 0 | 2 | LF |
| `planning/editorial/tools/aipatterns.py` | 3 | 0 | 0 | 0 | LF |
| `planning/publishing/tools/webnovel_map.tsv` | 32 | 4 | 0 | 0 | LF |
| `planning/publishing/GLOSSARY.md` | 0 | 3 | 0 | 0 | LF |
| `planning/research/` (six files) | 24 | 16 | 0 | 0 | LF |
| `planning/rewrite/prompts/00_START_HERE.md` | 3 | 0 | 0 | 1 | LF |
| `planning/rewrite/prompts/05_REWRITE_ARC.md` | 1 | 0 | 0 | 0 | LF |
| `.claude/skills/editorial-review/SKILL.md` | 14 | 6 | 0 | 0 | LF |
| `.claude/skills/editorial-loop/SKILL.md` | 8 | 6 | 0 | 0 | LF |

The book alone: 2,725 "Sho", 445 "Sho's", 14 "SHO" and one "Sho-kun" (inside the "Sho" count), matching the prompt's Dec 17 figures.

Webnovel branch (`webnovel/`, 99 chapters and the glossary, all LF): 2,004 "Sho", 247 "Sho's", 8 "SHO", 34 "Shoyo".

## Lines where the name does more than name him

Each was read in context. None is a pun, rhyme, nickname or mishearing; the book never comments on the name's sound or length.

| File | Line (Dec 17) | Old | New | Note |
|---|---|---|---|---|
| arc1.md, ch 1 | 13, 105 | Kiyose Sho | Kiyose Nagi | Narration of his full name. Reads fine. |
| arc1.md, ch 1 | 453 | "Kiyose Sho," said his mother, "it is a SCHOOL NIGHT." | "Kiyose Nagi," ... | Full-name scolding. Works with any name. |
| arc1.md, ch 1 | 491 | *Name:* Kiyose Sho. | *Name:* Kiyose Nagi. | The club form. |
| arc1.md, ch 2 | 544 | "Kiyose Sho. 1-5. Thank you for yesterday, Sugawara-san." | "Kiyose Nagi. 1-5. ..." | Self-introduction with a bow. |
| arc1.md, ch 2 | 1004 | *Sho 4.* (door-frame mark) | *Nagi 4.* | Parents' pencil label. |
| arc3.md, ch 52 | 5778 | *Sho 4* beside it in faded pencil | *Nagi 4* | Same mark, paid off. |
| arc2.md, ch 29 | 3881 | "SHO!" (Mio at the rail, "It cracked in the middle.") | "NAGI!" | A one-syllable shout becomes two. "Cracked in the middle" now falls between the syllables, which reads more naturally. Kept. |
| arc2.md, ch 30 (Mio POV) | 4139 | "SHO!" ("It cracked in the middle, like when she had a cold.") | "NAGI!" | Same shout from Mio's side. Kept. |
| arc2.md, ch 36 | 6586 | flyer columns *SHO* and *REAL* | *NAGI* and *REAL* | Mio's sound game score sheet. |
| arc3.md, ch 41 | 1692, 1726 | *SHO* (Mio's notebook cover, "in big careful letters") | *NAGI* | Capitals by a ten-year-old; still fits. |
| arc3.md, ch 44 | 3060 | a notebook with *SHO* on the cover | *NAGI* | Callback to the same notebook. |
| arc3.md, ch 52 | 5802, 5818 | *SHO 2* | *NAGI 2* | Mio's gift notebook. |
| arc3.md, ch 43 | 2333 | "Kiyose Sho-kun." | "Kiyose Nagi-kun." | Called in at the eye clinic. The only honorific form. |
| arc3.md, ch 44 | 2768 | "Kiyose. Kiyose Sho." | "Kiyose. Kiyose Nagi." | His answer to Bokuto. Reads fine. |
| arc2.md, ch 23, 30, 35, 36 | 887, 3979, 6045, 6724 | "Sho." / "Eat your rice, Sho." / Mio's lines | "Nagi." ... | Family call him by his given name. Two syllables fit every line. |
| story bible.md | 72 | heading `SHO` | `NAGI` | The character section heading. |
| story bible.md | 1 to 30 | rule names "CORE: Sho and the eye", "Sho as the centre", "Sho's place on the team" | "Nagi ..." | No file in scope links to these headings with a `#` anchor (searched); text references are renamed with them. |
| `planning/arc4/*`, handofff.md | many | *SHO 2*, "SHO!" | *NAGI 2*, "NAGI!" | Plans follow the book. 08_continuity item 14 ("Two notebooks named SHO") becomes "named NAGI". |
| `planning/editorial/tools/aipatterns.py` | 27, 28, 55 | `Sho` inside three patterns | `Nagi` | The scanner keeps working on the new name. |
| `planning/publishing/tools/webnovel_map.tsv` | many | anchors and endings quoting the book | same text with Nagi | `webnovel.py` matches them with `startswith`, so they must follow the book. |
| `.claude/skills/editorial-review/SKILL.md` | 75 | tag `[sho]` | `[nagi]` | The checker's tag for MC notes. Changed by hand. |

## Left exactly as they are (exceptions to the zero count)

- `planning/future/PENDING_PASSES.md` lines 102 and 112: inside "Ganesh's words (verbatim)" ("BUT SHO IS TRYING.", and the quoted reply with "the Sho depth pass"). His verbatim words stay verbatim. The lowercase "sho" in the same section and in the bible's "The heart of the story" quote (line 30) and LONG_TERM_DIRECTION.md section A is untouched by the case-sensitive search anyway.
- `planning/rewrite/prompts/02_RENAME_AND_NOTES.md`: the rename instruction itself. It has to name the old name.
- `planning/rewrite/prompts/00_START_HERE.md` lines 8 and 33 (the table row "Rename Kiyose Sho to Kiyose Nagi", and the example "renaming 'Sho' inside the word 'Shoyo'"); line 39's "Sho as the centre" is renamed.
- `planning/rewrite/prompts/05_REWRITE_ARC.md` line 34: the grep check for a stray "Sho". It is there to catch the old name, so it keeps it.

- Two notes added on purpose that name the old name once: the bible's name row ("renamed from Kiyose Sho, Ganesh, Dec 17", with the meaning of Nagi for writers only) and the new top line of `handofff.md` ("Dec 17: Kiyose Sho is now Kiyose Nagi (Ganesh). Older records say Sho.").

## Out of scope (history; unchanged)

`planning/reviews/`, `planning/maintenance/`, `planning/revision/`, `reviews/chatgpt/`, git history, and these records the prompt calls historical or that belong to finished passes: `planning/arc3/*` (the Arc 3 plan, written in old chapter numbers before the arc was written), `planning/editorial/` logs (`STATE.md`, `GOAL.md`, `LOOP.md`, `loop-constraints.md`, `PHASE1_ASSESSMENT.md`, `HANDOFF_NOTES_THREAD.md`, `changelog/`), `planning/editorial/EDITORIAL_REVISION_PROMPT.md` (Ganesh's prompt, saved verbatim), `planning/automation/*`, the old Duet prompts in `planning/publishing/DUET_*.md`, `planning/publishing/SPLITS.md`, and `planning/rewrite/PROGRESS.md` and `DECISIONS.md` (logs). The line at the top of `handofff.md` ("Dec 17: Kiyose Sho is now Kiyose Nagi (Ganesh). Older records say Sho.") covers all of them.

The project file `CORE_SHO_AND_EYE.md` (outside the repo) keeps its name and text; the bible's CORE section is the live copy.
