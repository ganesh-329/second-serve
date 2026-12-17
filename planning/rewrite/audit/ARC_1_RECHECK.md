# Arc 1 recheck (prompt 05, step 3), Dec 17

Arc 1 is chapters 1 to 20 in V2 numbers, all in `arc1.md` on `rewrite/v2`. Line numbers below are `arc1.md` lines at the commit that adds this file.

**Result: every Arc 1 finding is fixed. Zero open, of any severity.**

## Findings

| H-ID | Sev | V2 ch | Status | Where (ch, line) and how |
|---|---|---|---|---|
| H-001 | Cos | 1 | Fixed | ch 1, 437 and 459: the ball is in the hedge when Mio looks, so nobody sees it leave his hand. |
| H-002 | Min | 1, 2, 6 | Fixed (Arc 1 part) | ch 1, 35: club forms handed out in homeroom on Monday April 2; ch 2, 530: Nagi arrives "with his form"; ch 6, 2919: "Golden Week's in three weeks". The ch 22 part is Arc 2 work. |
| H-003 | Min | 3 | Fixed | ch 3, 1341: "I was at the door for that one toss this morning", so Nagi saw only the one toss he could have seen. |
| H-004 | Min | 5 | Fixed | ch 5: the eye fires for the first time and he freezes, gets two steps along the back line, and the ball lands beyond him. |
| H-005 | Min | 5 | Fixed | ch 5, 2333: Yamaguchi's pass goes over as an easy free ball. |
| H-006 | Min | 8 | Fixed | ch 8, 3536: "Seijoh's other middle, a broad boy with thick eyebrows" (Kindaichi is the one on Hinata). |
| H-007 | Cos | 8 | Fixed | ch 8, 3628: "A Tanaka spike off the block made it 10-24." Score path checked. |
| H-008 | Cos | 9 | Fixed | ch 9, 3848: "The boy had gone up once, late". |
| H-009 | Cos | 10 | Fixed | ch 10, 4356: Takeda-sensei opens his notebook to the words he wrote down. |
| H-010 | Min | 10 | Fixed | ch 10, 4218: number 4 hits from behind the line; 4592: notebook "Every ball at the end, from 21-18 on". |
| H-011 | Cos | 11 | Fixed | ch 11, 4675: sekihan at breakfast; the new pudding bet set in ch 10 (4572) and named in ch 11 (4695, "Two puddings. Summer."). |
| H-012 | Cos | 11 | Fixed | ch 11, 5041: Daichi waits by the door for Tanaka to bring the key back. |
| H-015 | Min | 13 | Fixed | ch 13, 5946: "Nishinoya-senpai! Kiyose wrote ACE on his form..." gives the reason on the page. |
| H-016 | Min | 16 | Fixed | ch 16, 6963: Ukai's "Ask me next month", paid off in May. |
| H-017 | Cos | 14 | Fixed | ch 14, 6232 to 6234: "NOT TWICE!" and the score 1-3 in order. |
| H-018 | Maj | 14, 15 | Fixed | ch 14 ends at 6484 ("Sugawara was about to set somebody else."); ch 15 opens in the ball's fall (6518 to 6532): Kageyama's shout, Asahi's "ONE MORE!", the set with no pause. Canon owners keep their lines. |
| H-019 | Min | 15 | Fixed | ch 15, 6662: "Not once since we started the quick." |
| H-020 | Cos | 15 | Fixed | ch 15, 6634: "In set 2, at 2-1"; the face ball makes 2-2, the decoy point 3-2. |
| H-021 | Min | 15, 16 | Fixed | ch 15, 6832: Yamaguchi folds his jacket and doesn't get up; ch 16, 6993: Shimada's "Your friend was here." |
| H-022 | Cos | 17 | Fixed | ch 17, 7392: he sleeps through homeroom, then the tracksuit walk to school (the camp's one school day). |
| H-023 | Min | 18 | Fixed | ch 18, 7702: "It was Ennoshita-san's before it was mine." |
| H-025 | Min | 19 | Fixed | ch 19, 8124: Kenma gets under the ball early and waits; 8198: notebook "He waits 1 beat to make me look." The ball is never held. |
| H-026 | Cos | 20 | Fixed | ch 20, 8398: "in Asahi's spot"; Ukai's "Azumane. Back on. Your serve's next." |
| H-103 | Min | 6 | Fixed | ch 6, 2879: the quiet search (the Kobe namesake, strangers, he stops); 2953: *Wall: 118/200*. |
| H-106 | Min | 1, 4, 6, 11 | Fixed (Arc 1 part) | ch 1, 269: the shrine with one stone fox on his hill; ch 4, 1832: the side path by the bike sheds; ch 6: the konbini by the shrine near the top of the hill; ch 11, 5131: the vending machine by the shrine on the way home; ch 16, 6917. Chapters 34, 35, 39 and 43 belong to later arcs. |

Not Arc 1 work: H-014 is a ch 54 fix (ch 12 and 13 only plant the 40 yen); H-024 was closed by Ganesh (a9e4541); H-027 is Arc 2 (ch 20's club-room line was shrunk to "I'm going to hit one of those off a captain.", which keeps it small).

## Checks run

- `chapter.py check 1 54`: round trip OK for chapters 1 to 54 (ch 38 "Light work" not written yet, skipped).
- `lint.py` on each Arc 1 chapter: only scene-break `---` hits and hits already judged fine (a doublet, a vague quantity, "softly" in dialogue tags).
- `aipatterns.py file` on every chapter rewritten in this run; real hits fixed chapter by chapter (see PROGRESS.md).
- MATCHES: every Arc 1 score path through `rotation.py`: the 3v3 (ch 4 and 5), Seijoh practice match (ch 8 and 9), Seijoh set 3 end (ch 10), the town team match (ch 14 and 15), Nekoma sets (ch 19 and 20), and the ch 6 audit logs. All fit.
- CLOCK: 2012 dates hold. Seijoh Tue April 10; ch 11 Wed April 11; ch 12 Thu and Fri April 12 and 13; ch 13 Mon April 16; ch 16 April 18 to 27; wall count Tue May 1; camp starts Wed May 2; Mio moves the magnet Thu May 3; payphone Fri May 4; Nekoma Sun May 6; prelims "less than a month" away.
- KNOWLEDGE: Nagi learns Ukai's name from Kageyama on the ch 11 walk; he works out Kenma's role in ch 18 from what he sees; nobody learns of the other life.
- PLACES: the shrine on his hill, the side path, the 7-Eleven by the station and Shimada Mart on the shopping street are used the same way each time.
- CANON: Inter-High prelims, the Nekoma sets, Asahi and Noya's return, Ennoshita's story and the town team match stay with their canon owners.
- NAGI: the eye freezes him the first time (ch 5), is a probability event after that (ch 19, 20), and keeps its stamina and eye-strain cost; he never sets; Tsukishima stays unimpressed; the eight years of tape stay separate from the eye; scene owners keep last lines.
- THREADS: the 40 yen (to ch 54), Ennoshita feeding receive balls, "Ask me next month" (May), Yamaguchi's Sundays (ch 22), Mio's bet (summer, magnet on August), Dad's door frame ("Give it till June"), Dad's song (to ch 43), Asahi's meat bun, Kenma's box. All are still live and point forward.

## Reader pass (whole arc, start to finish)

Three fixes, each small (four lines changed):

1. ch 12: Hinata said "Grand King"; ch 9 to 11 say "Great King". Now "Great King" (and the ch 12 Continuity note).
2. ch 12: "Sugawara-san said my name. And then he just said it." read as if Suga were on the stairs. Now "He already knew my name. Sugawara-san must have told him about us."
3. ch 18 and ch 19: "pleasantly" was coming back as a tic (Nagi's smile, Tsukishima's "Oi, notebook"). Now "smiled back" and "he said, smiling". Ch 3 and ch 17 keep theirs.

Read and kept on purpose: Ukai's stopped drill in ch 16 ("New page, Sensei") stays a private moment Nagi doesn't hear, owned by Ukai's later POV chapter; ch 17's "all her pudding cups" points correctly at the first bet.

Nothing else dragged, repeated or rang false on the read.

## Ganesh's notes after the recheck (Dec 17)

- **Eye cost** (his rule: eyes heavy, never sting; mental pressure is a headache; high intensity is a stamina drop). Every Arc 1 eye-cost line checked: ch 5 (on the floor after the dig: empty legs, heavy eyes, a headache like a thumb behind them; the depth coming back; "his eyes were still heavy"; the towel; the notebook's Cost line, ch 6), ch 19 (heavy eyes and a headache from two answers at once) and ch 20 (empty legs, heavy eyes, his head aching). No sting or burn is left for the eye in Arc 1; stinging hands and forearms are untouched. Upstream: CORE, CLAUDE.md and the bible's eye sections and growth table. Later chapters: KNOCK_ON #8.
- **Door frame (ch 20):** Dad looks at Nagi and says "Give it till June."
- `check 1 54` OK after both.
