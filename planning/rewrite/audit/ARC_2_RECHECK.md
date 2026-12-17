# Arc 2 recheck (prompt 05, step 3), Dec 17

Arc 2 is chapters 21 to 37 in V2 numbers, all in `arc2.md` on `rewrite/v2`. Line numbers below are `arc2.md` lines at the commit that adds this file. The audit's chapter numbers are the old ones; old ch N is V2 ch N+1 here.

**Result: every Arc 2 finding is fixed. Zero open, of any severity.**

## Findings

| H-ID | Sev | V2 ch | Status | Where (ch, line) and how |
|---|---|---|---|---|
| H-002 | Min | 22 | Fixed (Arc 2 part) | ch 22, 380: Yamaguchi's first Sunday was set "at the vending machine by the gym on a Friday in April"; the old "week before Golden Week" line is gone. Arc 1 part fixed in Arc 1. |
| H-027 | Maj | 21, 26, 35 | Fixed | ch 21, 123 and 173: Nagi only says "Your feet, senpai."; Tanaka finds the foot himself in four days and makes the "Foot lies. Hand tells the truth." rule his own. ch 26, 2227 quotes it as Tanaka's. ch 35, 5930 and 5940: Tanaka's own POV keeps it his. Ganesh's 03 call. |
| H-028 | Cos | 22 | Fixed | ch 22, 440: Shimada's line is about the lot and a wet ball, with no "last week". |
| H-029 | Min | 24, 25 | Fixed | ch 24, 1544: from the rail Nagi watches three more rallies and sees the big middle late twice; ch 25, 1875 uses what he saw. |
| H-030 | Cos | 24 | Fixed | ch 24, 1420 area: no setter "caught" the ball; every touch is a legal one. |
| H-031 | Cos | 26, Arc 4 plan | Fixed | ch 26, 2343: after the loss Date Tech's number 6 says "Nice last ball. Really annoying... Guess we're the ones who want a rematch now." `planning/arc4/08_continuity.md` row 29 now quotes this line, so the thread stays open from Date Tech's side. |
| H-032 | Min | 25 | Fixed | ch 25, 1773: Aone blocks only in his front-row turns; his three back-row turns are on the page and the 10-6 time-out sits where the rotation allows (log `ch25_26_datetech_set1`). |
| H-033 | Min | 26 | Fixed | ch 26, 2285 and 2325: the captain with the band and the big one block at the end, and Date Tech's front row matches the rotation (log `ch26_datetech_set2`). |
| H-034 | Cos | 25, 26 | Fixed | Continuity blocks (ch 25, ch 26) now say every rally was checked for both teams through `rotation.py`. |
| H-035 | Cos | 26 | Fixed | ch 26 Continuity: 25-22 listed as canon. |
| H-036 | Cos | 27, 29 | Fixed | ch 27, 2863: "Karasuno won the serve back on the next rally", with servers that fit; ch 29 the same. |
| H-037 | Min | 28 | Fixed | ch 28, 3002: "Seijoh was ahead by four", and every set 1 rally runs through `rotation.py` (log `ch28_seijoh_set1`, Seijoh 25-15). |
| H-038 | Min | 29 | Fixed | ch 29, 3508: "Oikawa walked back to serve for the first time in the set", a quiet float at Daichi, after Iwaizumi's side-out. |
| H-039 | Min | 29 | Fixed | ch 29, 3560: Kunimi tips over Tanaka's block with both in the front row. |
| H-040 | Cos | 28, 29 | Fixed | Continuity blocks agree on who served first in each set. |
| H-041 | Min | 29 | Fixed | ch 29, 3610: "I need your arm next rotation". |
| H-042 | Min | 29 | Fixed | ch 29, 3434: Suga asks Kageyama "Do you do that for anybody else?"; the set-2 change is Suga's advice, as in canon. |
| H-043 | Min | 30 | Fixed | ch 30, 3691: what Nagi knows about Oikawa's serve comes from the rail and the warm-up, "without needing the page". |
| H-044 | Cos | 30 | Fixed | ch 30: the run is counted right (three, from the right score). |
| H-045 | Cos | 30 | Fixed | ch 30, 3787: one word, "TIP!", while Kunimi is still in the air. |
| H-046 | Min | 30 | Fixed | ch 30, 3889: he sees two of Oikawa's hands, shuts his left eye at the top of the jump and they become one; he hits that one. |
| H-047 | Maj | 30 | Fixed | ch 30, 3927 on: at set point Kageyama pulls Tsukishima onto Iwaizumi and they block it; Nagi only sees it from the back row as the nosebleed starts. |
| H-049 | Min | 31, 33 | Fixed | ch 31, 4386: the nurse says "Stay sitting up. Lean forward. Keep pinching." and brings a cold pack; she phones the Sunday eye clinic (ch 33), so there is no three-hour wait. |
| H-050 | Cos | 31 | Fixed | ch 31, 4200: Mio's retelling of the bench at 18-20 matches ch 30. |
| H-051 | Min | 32 | Fixed | ch 32, 4759: Shimada's voice comes "when the screaming died". |
| H-052 | Min | 32 | Fixed | ch 32, 4697 on: Kunimi's tips fall in his front-row turns (log `ch32_seijoh_set3`, Seijoh 33-31). |
| H-053 | Min | 32 | Fixed | ch 32, 4909: the 30-30 to 31-31 rallies run through the rotation; Kindaichi is front row where the page puts him at the net. |
| H-054 | Maj | 32, 34 | Fixed | ch 32, 4935: "As the pass went up" he sees the blockers' eyes drop to Hinata's feet, so he sees it too late; ch 34, 5445: "One second before, from the bench. Too late to say." Kageyama closes it (5449): "It was the right set." |
| H-055 | Min | 34, 35 | Fixed | ch 34: at dinner Nagi says only that he saw it too late; Hinata's eyes-open ask comes from his own memory (ch 35). Ganesh's 03 call. |
| H-056 | Min | 36, 37 | Fixed | ch 36 gives the message in gist; ch 37, 6543: "Only that it's after exams." and the full message match it. |
| H-057 | Min | 37 | Fixed | ch 37, 6573: "He'd fought his way back into the math since April, one evening at a time." |
| H-058 | Min | 37 | Fixed (Arc 2 part) | Ganesh's Dec 17 call: ch 37 keeps the strict rule ("If you fail, you sit the make-up, and you don't come to Tokyo.") and Ukai's "Anybody sitting a make-up is somebody I can't use."; Takeda-sensei's second visit and the drive talk are cut. Arc 3 part (Takeda-sensei asks before the make-up; the team leaves with him and Ukai; Saeko drives the two once they pass) is KNOCK_ON #20. |
| H-059 | Maj | 37, 38 | Fixed (Arc 2 part) | ch 37, 6671: Ukai's "Light practice from Monday... until the Monday before exam week. Then we'll see." The weeks between get their own chapter, the new ch 38 "Light work" (Arc 3 run). |
| H-106 | Min | 34, 35, 37 | Fixed (Arc 2 part) | The shrine stays on his hill (ch 34, 5545, the walk home with Dad); the school path has its own landmark, the bike sheds (ch 35, 5718; ch 37, 6565). Ch 39 and 43 belong to Arc 3. |

Not Arc 2 work: H-048 (the ch 29 "it comes when he asks" against Arc 3) is fixed on the Arc 2 side, since ch 30 now has the eye arrive on its own ("every time on its own"; the one time he asked, in Golden Week, it didn't come). The Arc 3 side belongs to the Arc 3 run.

## Checks run

- `chapter.py check 1 37`: round trip OK for chapters 1 to 37 (ch 38 not written yet, skipped).
- `lint.py` on each Arc 2 chapter: only scene-break `---` hits and hits already judged fine (two doublets, Ukai's orchestra list in ch 27, "didn't look at" in ch 28, negatives inside dialogue, one "gently").
- `aipatterns.py file` on every chapter, before and after the reader-pass fixes: no new real hits.
- MATCHES: every Arc 2 score path through `rotation.py`: Tokonami sets 1 and 2 (ch 24), Date Tech set 1 (25-19) and set 2 (25-22), Seijoh set 1 (15-25), set 2 (25-23), set 3 (31-33). Zero errors.
- CLOCK: early May after Golden Week (ch 21); Sunday May 13 on Shimada's lot (ch 22; the Friday in April before it); prelims day 1 Saturday June 2 (Tokonami, Date Tech), day 2 Sunday June 3 (Seijoh); three days off; the clinic Wednesday June 6 (ch 36); the message Thursday June 7 at 11 p.m., the form Saturday June 9 (ch 37).
- KNOWLEDGE: nobody but Nagi knows Oikawa's look at the gap until he tells Ukai (ch 34); Oikawa never learns it; Mio sees the eye-rubbing nobody else sees; nobody suspects the other life.
- PLACES: the shrine on his hill, the bike sheds by the gym, Shimada's lot by the dock, the Sendai gym's sink by the vending machines, the eye clinic.
- CANON: the read-the-calls problem, Oikawa's early time-out, Suga's finger, Kageyama's block on Iwaizumi, Asahi breaking the wall, Tanaka's line shot, Hinata's eyes-open ask and the Tokyo invitation stay with their owners. Results unchanged (beat Tokonami and Date Tech, lose to Seijoh 33-31 in set 3).
- NAGI: the eye comes on its own, never on request; its cost is heavy eyes, a headache, lost depth and empty legs, never a sting or burn; the nosebleed is a separate dry-air bleed, the one overdo; Ukai's hand-up rule; he never sets; Tsukishima stays unimpressed; scene owners keep last lines.
- THREADS: Date Tech's rematch (Arc 4), Oikawa's gap tell (Spring High), Yamaguchi's toss and Sundays, Mio's tell-all bet and the magnet on August, Mom's July exam, the hand-up rule, Tanaka's left arm by ear, "Listen", Kenma's box (*Find out. Before he does.*), exams and the make-up rule, the light-work weeks (ch 38). All still live and pointing forward.

## Reader pass (whole arc, start to finish)

A separate first reader went through ch 21 to 37 in order; I checked every finding against the page. Fixed (small, each in place):

1. ch 36: the doctor said "That's why he didn't see double", but ch 30 and 33 show double vision. Now she explains both: the eyes drift apart and he sees two of everything, then the brain drops one picture and loses depth.
2. ch 37: Nagi recalled Oikawa saying "You only move your eyes. It's hard to see.", which Oikawa never said. Now it recalls his real line, "Your eyes stopped. Your chin didn't."
3. The serve toss: ch 24's second serve now floats long because he arches back for the toss, which is what Shimada names in ch 26; ch 30 says he learned it on Shimada's lot, not at Tokonami; Shimada's ch 37 line is now "Your toss drifts behind you when you get tired."
4. The hand-and-chin trick was retold too often: two recaps cut (ch 29, ch 30). The sink, the line shot, the Seijoh girls, Iwaizumi and Tanaka's lesson stay.
5. Ukai's baseball comparison in ch 29 trimmed by two sentences; the joke and "He's guessing now" stay.
6. Nagi sitting on Oikawa's gap tell had no reason. Now: he wanted to see it once more to be sure (ch 33), and he says so to Ukai (ch 34). This is the analyst's old habit, and Ukai's rule is the cure.
7. Karasuno had no drums; two lines now say the people on Nagi's side were yelling, and the shouting stopped.
8. "I'll put my hand up" came three times in ch 36; Nagi's answer to Mom is now "Then I stop. Coach already has a rule for it."
9. "Breathed out through his nose" for Ukai cut from five to three.
10. Small slips: Yamaguchi's "Next Sunday" (ch 26); Mio knows win-by-two from Dad's April reading (ch 32); Hanamaki named as "their number 3" (ch 30); Ennoshita's line quoted right (ch 32); Tanaka's "Foot lies" line given a clear speaker (ch 21) and its blocker callback made plain (ch 26).

Read and kept on purpose: Mio's set-2 retelling (ch 31) is her chapter, and she sees what nobody else does; the ch 36 clinic keeps its tests, because Ganesh asked for real medical reasoning and Mom wasn't at the Sunday clinic; Tanaka's left arm heard by ear grows across ch 35 to 37 and ends with Mio hearing it too; the "eleven rallies" count stays as Nagi's own measure; ch 25's read-blocking lesson keeps its reason (he knows it from tape, and seeing it live from the rail is different).
