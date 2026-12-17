# NAGI: hard rules check (prompt 03, Step 2, category 6)

## Summary

Findings: 9 (NAG-01 to NAG-09), plus 7 Preference items at the end.

| Verdict | Count |
|---|---|
| Confirmed hole | 4 (NAG-01, NAG-02, NAG-03, NAG-04) |
| Unexplained | 5 (NAG-05 to NAG-09) |
| Already fixed | listed in the tables (B2, B12, B13, B14, B16, F3, F5), no new IDs |
| Not a hole | rules that hold are listed in "Rules that hold" |
| Preference | 7 (P-01 to P-07) |

| Severity | Count |
|---|---|
| Major | 1 (NAG-01) |
| Minor | 7 (NAG-02 to NAG-07, NAG-09) |
| Cosmetic | 1 (NAG-08) |

Top root causes:
1. The ch 29 overdo (he pulls the eye and it comes) was written as its own climax; the Arc 3 "ask nicely" turn (ch 44, ch 49) was written as if no ask had ever worked. (NAG-01)
2. Later chapters summarize earlier eye scenes from memory and compress them (ch 47 recap, ch 52 "one second, one person", ch 33 dinner retelling of ch 31). (NAG-02, NAG-03, NAG-04)
3. The Dec 17 Satoshi rule (nobody from his life exists here) arrived after the text; lines written before it still leave lookup hooks (Sendai, V.League, Arc 4 hook "Did he ever play in Tokyo?"). (NAG-06, NAG-07, NAG-08)
4. Camp chapters (ch 42 to 46) each carry their own "someone clever clocks him" beat, so they stack. (NAG-09)

Method: prose of every chapter read through working copies with the Continuity blocks split off; all eye, ask, praise and Satoshi lines grepped and read in context. Counts come from grep over prose only (Continuity blocks excluded). WN files from planning/publishing/tools/webnovel_map.tsv (anchor line lookup; WN 061 start is [unsure], its anchor text did not match).

## Rules that hold (Not a hole)

- Grounded: no glow, trail, ghost or overlay anywhere in an eye passage. The eye is always written as sound dropping out and "everything about X came at him at once", e.g. arc3.md:2617 "everything about #1 came at him at once".
- Freezes the first time (ch 5): arc1.md:2216 "For a long second his legs didn't move. He knew where it was going, and he stood there knowing it."
- Probability event before nationals: it fails on request in ch 6, ch 19, ch 29 and ch 51. arc1.md:7835 "So the eye didn't take requests." / arc3.md:5053 "He asked before the serve. If you'd like to come. Nothing came." The Dec 14 "known clash" (ch 29 to 52 always comes when asked) is now fixed by ch 51.
- Never bleeding except ch 29: the only blood after ch 1 is the ch 29 nosebleed and its follow-ups (ch 30, 32, 33, 34). arc2.md:3825 "Kiyose. Your nose."
- No Observation Haki before ch 52: the only uses are arc3.md:5736 "Like Observation Haki," and arc3.md:5742 (Mio's notebook).
- Never sets: no prose line has Nagi set or play second contact in a match. In ch 48 he digs "toward Kageyama" and calls for Daichi to set: arc3.md:4357 "DAICHI-SAN! HIGH! LEFT!"
- No near-truths beyond ch 2: arc1.md:596 "In a past life," is the only spoken past-life line. The ch 52 Matsumoto talk is the planned exception (see NAG-06 for its lookup risk).
- Satoshi has no family anywhere in the prose. The one memory that touches it fits the orphan rule: he eats alone, arc1.md:309 "Satoshi had eaten alone for eight years."
- Satoshi facts agree across the book: knee at twenty (arc1.md:2921, arc1.md:4987), number 5 for two years (arc1.md:7199 "Satoshi had worn 5 in college"), eight analyst years (25 uses, all "eight"), death at 29 (arc1.md:107), 198 cm through the "eleven centimeters taller" line (arc1.md:1920).
- Tsukishima stays unimpressed for the whole run: arc1.md:1452 "...Please don't." / arc1.md:2064 "Don't do that again." / arc2.md:93 "Teacher's pet," / arc3.md:702 "Should I get you his autograph?" / arc3.md:752 "You're enjoying this,"

## Table 1: every eye activation

Asked = Nagi asks for it. Cost = cost shown on the page.

| Ch (WN) | Line | Trigger | Asked? | Result | Cost shown |
|---|---|---|---|---|---|
| 5 (010) | arc1.md:2204 "The gym went quiet." | Hinata's first real quick, 20-16 | No | Freeze. arc1.md:2216 "For a long second his legs didn't move." | Watching for it after; nothing |
| 5 (011) | arc1.md:2368 "The gym went quiet, and it came again" | Hinata's cut-across | No | Dig | Burning eyes, depth gone about 3 minutes (ch 32 recap arc2.md:5098 "three minutes where the floor wouldn't stay still") |
| 6 (012) | arc1.md:2617 "and asked." | 21-24, set 2 | Yes | Nothing. arc1.md:2903 "Never fired: set 2, at all, including match point, when I asked it." | None |
| 18 (033) | arc1.md:7546 "The snapshot said dump. The eye said left." | Kenma, 14-15 | No | Freezes between scan and eye; ball goes left | Lost point |
| 19 (034) | arc1.md:7827 "He asked." | Nekoma, 19-20 | Yes | arc1.md:7833 "Nothing came." | None |
| 19 (034) | arc1.md:7837 "it fired on its own" | Yamamoto | No | Dig | [unsure] not shown in the line read |
| 24 (041) | arc2.md:1715 "The eye fired." | Date Tech quick | No | arc2.md:1717 "It came on its own." Reads Aone, no dig | Not shown |
| 29 (051) | arc2.md:3593 "his eyes were burning" | Oikawa's serve | No | arc2.md:3595 "He held on to it." | Burning, slipping |
| 29 (052) | arc2.md:3715 "The eye didn't come. He reached for it and there was nothing to reach for" | Oikawa jump serve, 22-21 | Yes | Nothing | Fist behind the eyes |
| 29 (052) | arc2.md:3759 "The eye didn't come." | Read the old way | Yes (implied) | Nothing; he reads "the film-room way" | none |
| 29 (052) | arc2.md:3795 "he reached for the eye one more time and pulled. The nail behind his eyes went in deeper. It came." | Set point | Yes, forced | Wins the ball | Nosebleed arc2.md:3825, depth, ch 32 doctor |
| 39 (071) | arc3.md:782 "It came the way it always came, without asking." | Bokuto, Tokyo | No | Touch, ball goes wild | Faint sting |
| 40 (072-074, Kenma POV) | arc3.md:1033 "Three, if you count the time he froze in the middle of" | Kenma counts the May freeze | n/a | Recap | n/a |
| 43 (081) | arc3.md:2617 "It came the way it always came, without asking." | Ubugawa #1, 19-22 | No | Dig, then holds a second rally | arc3.md:2621 sting "didn't come"; arc3.md:2631 "his thighs had gone heavy" |
| 44 (083) | arc3.md:2948 "If you'd like to come, now would be a good time." | Bokuto, third gym | Yes | Comes, dig | arc3.md:2968 "Then the tiredness came, all at once" |
| 45 (084-085, Ukai POV) | arc3.md:3289 "The kid went completely still, heels down" | Ubugawa #1 | [unsure] | Dig | Hand halfway up, arc3.md:3295 "stopped about halfway to his shoulder, and hung there." |
| 46 (087) | arc3.md:3808 "The eye came. I told you that. It didn't hurt." | Recap to Ukai | n/a | Recap | Hand went up by itself |
| 48 (091) | arc3.md:4339 "It came on its own" | Shinzen setter then ace | No | Dig; ball to Kageyama's spot, Daichi sets Tanaka | Not shown |
| 49 (093) | arc3.md:4665 "If you'd like to come," | Yamamoto, 24-25 | Yes | arc3.md:4667 "It came." Kenma dumps, point lost | Bent over breathing hard |
| 51 (096) | arc3.md:5053 "Nothing came." | Akaashi | Yes | Nothing | None |
| 51 (096) | arc3.md:5069 "slower now" | Akaashi, second ask | Yes | Comes | arc3.md:5081 "warm at the corners" |
| 51 (097) | arc3.md:5227 "He left the eye alone. The map had it." | Last ball | Chooses not to | Map only | n/a |

Count: fires about 15 times in 52 chapters; 5 match days in Arcs 1-2 (arc2.md:5098 "So the eye had come on four days." holds at ch 32), then 9 firings in Arc 3 across 2 weeks (see P-01). Eye strain (burn, depth) is shown in Arcs 1-2 (ch 5, 29, 32 doctor arc2.md:5078) and fades in Arc 3 (ch 43 no sting, ch 46 "It didn't hurt"), which matches CLAUDE.md.

## Table 2: ace being built, per chapter

Yes = a hitting, serving or ace-thread beat for Nagi in the prose; the quote is the Continuity tag where one exists. "No" chapters are quiet chapters by design (family, school, travel).

| Ch | Ace? | Evidence |
|---|---|---|
| 1 | Yes | arc1.md:525 "Ace line: Ace on the form, written after Hinata said it twice." |
| 2 | Yes | arc1.md:1026 "Ace line: the 1 heavy hit off the back wall" |
| 3 | Yes | arc1.md:1596 "Ace line: Tanaka's wrist turn, and the 6th ball landing cross." |
| 4 | Yes | arc1.md:2191 "Ace line: the tool off Tanaka's hand; Nagi's 1st serve." |
| 5 | Yes | arc1.md:2556 "Ace line: the low line through the gap under Hinata's elbow, 23-20." |
| 6 | Yes | arc1.md:2961 "Ace line: "Wing spiker. I want to be." at the shoe shop" [quote text inside contains inner quotes; checked by eye] |
| 7 | Weak | Ennoshita POV; Nagi on court, no ace tag |
| 8 | Yes | arc1.md:3678 "Ace line: watching Seijoh's number 4" |
| 9 | Yes | arc1.md:4089 "Ace line: I'm having that again." |
| 10 | Yes | arc1.md:4576 "Ace line: the 3 tools" |
| 11 | Yes | arc1.md:5080 "Ace line: his best cross dug" |
| 12 | Yes | arc1.md:5527 "Ace line: "The bad one. When everything's gone wrong."" [inner quotes; checked by eye] |
| 13 | Yes | arc1.md:5970 "Ace line: "Then we'll both have to fight him for it."" [inner quotes; checked by eye] |
| 14 | Yes | arc1.md:6349 "Ace line: the tool off Shimada; the block on the ace's full swing." |
| 15-16 | Yes, untagged | hitting beats in prose (ch 15 Shimada Mart, ch 16 match) |
| 17 | No | Nekoma arrival chapter |
| 18-19 | Yes, untagged | swings vs Nekoma; arc1.md:7809 "Nice swing. Do it again so I can steal it." |
| 20 | No | receive feeds only |
| 21 | Serve only | Yamaguchi POV float lesson |
| 22 | No | training/Ukai |
| 23-31 | Yes, untagged | Date Tech and Seijoh matches, ch 27 to 31 he hits as Asahi's sub |
| 32-34 | Weak | ch 34 Tanaka's face lesson is about hitting tells |
| 35-36 | Yes, light | ch 35 and 36 prose mentions (Tokyo invitation, Bokuto) |
| 37 | Light | arc3.md:271 area, one mention |
| 38 | No | Yachi chapter |
| 39-40 | Yes | Bokuto ("the ace" thread), Kenma POV |
| 41-42 | No | bus, tape, Ikkei |
| 43-45 | Yes | arc3.md:3449 "And an arm," (Ukai) |
| 46 | Yes | arc3.md:3906 "Ace path: Nekomata's" |
| 47 | Yes | arc3.md:4142 "Ace path: "The bad ball... Somebody has to hit it."" [inner quotes; checked by eye] |
| 48 | Yes | arc3.md:4437 "Ace path: 3rd whole set on the wing" |
| 49 | Yes | arc3.md:4753 "Ace: 4th whole set on the wing, 7 swings, 3 in" |
| 50 | Yes | arc3.md:5006 "Ace path: passed Bokuto's jump serve" |
| 51 | Yes | arc3.md:5442 "Ace path: hit at Bokuto's real block" |
| 52 | Yes | arc3.md:5590 "He was good at nineteen," and Ukai's weight room |

The thread is steady. Continuity stops tagging it from ch 15 to ch 45 (the prose still carries it). Quiet stretches: ch 17, 20, 22, 38, 41-42.

## Table 3: never sets

| Ch | Check | Result |
|---|---|---|
| all | grep for Nagi setting, tossing to a hitter, or playing second ball in a game | None found |
| 2-3 | Suga or Kageyama toss to him (he is the hitter) | Holds |
| 48 | Dig goes up "toward Kageyama", Nagi calls Daichi | arc3.md:4351 "Toward Kageyama." Holds |
| 45-46 | Continuity says the ch 45 setting beat and ch 46 setting lesson were cut | Holds in prose |

## Table 4: never overshadows Hinata

| Ch (WN) | Scene | Judgment |
|---|---|---|
| 5 (010-011) | Nagi digs Hinata's cut-across in the three on three | Fine; Hinata scores the quick that matters |
| 33 (060) | Nagi tells Kageyama and Hinata what Seijoh's blockers did; Hinata looks at his feet; next morning he asks to open his eyes | See NAG-04 (timing) and NAG-05 (spotlight) |
| 34 (062, Tanaka POV) | Hinata's eyes-open fight with Kageyama | Theirs; Nagi is not in the gym scene |
| 47 (088-089) | Third gym: Hinata's feint over Tsukishima | Theirs; Nagi on the stage, arc3.md:3939 "Nagi was on the stage." |
| 50 (094-095) | New quick lands for Hinata; then Hinata decoys and gives Nagi the bad ball | See P-05 |
| 52 (099) | Hinata gets his answer about Matsumoto | Hinata's beat; lookup risk in NAG-06 |

## Table 5: praise and noticing (who, where)

| Ch (WN) | Who | Quote |
|---|---|---|
| 9 (018) | Oikawa | arc1.md:4068 "It was a small, polite, curious look." |
| 10 (020) | Oikawa | arc1.md:4365 "I'll have forgotten that by dinner." |
| 17 (032) | Kuroo | arc1.md:7303 "Your team's got a guy taking notes." |
| 19 (034) | Kuroo | arc1.md:7809 "Nice swing. Do it again so I can steal it." |
| 19 (034) | Kenma | arc1.md:7935 "You stopped looking," |
| 20 (035) | Ukai | arc2.md:81 "Don't be good at things I didn't teach you," |
| 28 (049) | Ukai | arc2.md:3322 "...Good eye," |
| 37 (066) | Ukai to Takeda | arc3.md:151 "He's guessing from the sound, and he's right more than he's wrong." |
| 38 (068) | Ennoshita | arc3.md:407 "You go still," |
| 39 (071) | Bokuto | arc3.md:794 "You got it! You GOT it!" |
| 42 (078) | Ikkei | arc3.md:2222 "That one sees the hit before the hitter does." |
| 43 (080) | Lev | arc3.md:2513 "You play like an old man." |
| 44 (083) | Akaashi | arc3.md:3000 "Thank you for the digs, Kiyose-kun," |
| 45 (085, Ukai POV) | Ukai | arc3.md:3445 "It's IQ," and arc3.md:3449 "And an arm," |
| 45 (085) | Nekomata | arc3.md:3477 "I'd like to borrow him tomorrow" |
| 46 (086) | Nekomata | arc3.md:3574 "that boy is either stupid or an ace." and arc3.md:3616 "You'd make a fine analyst," |
| 46 (087) | Akaashi | arc3.md:3708 "You know how to hit," |
| 49 (093) | Kenma | arc3.md:4717 "You patched it," |
| 51 (097) | Akaashi | arc3.md:5291 "At 8-10," |
| 52 (098) | Kenma | arc3.md:5544 "Next time," said Kenma, "I'll watch your ears." |

Stacks: ch 42 to 46 (WN 077 to 087) has Ikkei, Lev, Ukai, Nekomata twice, Akaashi: six notices in five chapters (NAG-09). Arcs 1-2 are rationed (about one per match). Tsukishima never praises him.

## Table 6: every "teach me" ask, with the hypocrite test

Test: would a former university wing spiker with eight analyst years need this?

| Ch (WN) | Ask | Passes? | Note |
|---|---|---|---|
| 2 (005) | arc1.md:812 "Senpai," Nagi said. "Will you watch my arm?" | Yes | Already fixed B2/B12 (506ae24, 9d116f3, 3c3231f) |
| 3 (006) | arc1.md:1130 "Could you toss me one? Please." | Yes | To feel a genius setter's ball; arc1.md:1156 "I wanted to feel your toss." |
| 10 (020) | arc1.md:4353 "Please teach me your toss," | Yes | Already fixed F5 (625d28b, a763fbc): toss for the jump serve, paid |
| 11 (021) | arc1.md:4757 "Please teach me to receive." | Yes | Noya, stays (a wing spiker never received like a libero) |
| 11 (022) | arc1.md:4889 "Serve at me," | Yes | Reps, no teaching |
| 13 (026) | arc1.md:5764 "What do I do?" said Nagi. "Starting today." | Yes | Asks the coach's plan for this body |
| 15 (029-030) | Shimada pitch | Yes | Already fixed F5 (6ab0046), no "teach me" |
| 17 (032) | arc1.md:7155 "Will you feed me receive balls?" | Yes | Reps |
| 20 (035) | arc2.md:83 "Then teach me faster, Coach." | Yes | Banter |
| 21 (036) | arc2.md:457 "Can you show me your toss? Just the toss. Ten times." | Borderline | P-04 |
| 43 (080) | arc3.md:2485 "Please bully me too. The same as Lev." | Yes | Libero, like Noya |
| 46 (087) | arc3.md:3668 "Could you set for me?" | Yes | Reason on page: Akaashi read his hips (arc3.md:3658), he pays with Bokuto's tells |

No ask fails the test outright.

## Table 7: "eight years" and big numbers (prose only)

"eight years": 25 uses in 18 chapters. Per chapter: 1:3, 2:1, 3:1, 5:2, 6:1, 12:1, 14:1, 18:1, 20:1, 28:2, 29:1, 31:1, 36:1, 38:1, 39:2, 41:2, 42:2, 46:1. Ch 41 is the F3 fix (38cd577).

Big round numbers tied to Satoshi's experience (others are scene description):

| Ch (WN) | Quote |
|---|---|
| 2 (004) | arc1.md:742 "Satoshi had done this drill maybe 50,000 times." (kept by B13) |
| 5 (011) | arc1.md:2416 "the kind Satoshi had watched thousands of on tape." |
| 11 (022) | arc1.md:4987 "a hundred times that season" |
| 18 (033) | arc1.md:7664 "He'd done it himself, a hundred times, in a dark room." |
| 37 (067) | arc3.md:213 "the kind he'd read a thousand of in the other life" |
| 41 (075) | arc3.md:1596 "fifty setters like Kenma" |
| 42 (077) | arc3.md:2048 "He'd watched a hundred coaches" |
| 43 (080) | arc3.md:2555 "About a hundred receivers." |
| 51 (097) | arc3.md:5261 "He'd written that line about other people a thousand times." |

9 Satoshi-scale counts after B13 (5 of them in Arc 3). See P-02 and P-03.

## Table 8: Satoshi lines that could clash with the Dec 17 rule

| Ch (WN) | Line | Risk |
|---|---|---|
| 1 (001) | arc1.md:87 "A V.League club that had watched him at university asked him to come and watch tape for them instead" | Names the league; club unnamed (NAG-07) |
| 1 (002) | arc1.md:213 "A university team in Osaka, a knee that gave, and eight years of tape." | Thought only, no name; fine |
| 6 (013) | arc1.md:2915 "Old V.League pro matches on the family PC." | Nagi watches the shared league (NAG-07) |
| 10 (019) | arc1.md:4209 "Satoshi had seen that serve from the best servers in the V.League." | Same |
| 39 (070) | arc3.md:652 "Satoshi had done it at twenty, on a university team bus going the other way, north, to a tournament in Sendai" | Shared geography; thought only |
| 52 (099) | arc3.md:5580 "Matsumoto," / arc3.md:5608 "In a gym in Sendai," | Lookup hook (NAG-06) |
| Arc 4 plan | planning/arc4/06_soul.md line 308: Hinata "asking if Matsumoto ever played in Tokyo" | Invites a lookup (NAG-06) |
| Arc 4 plan | planning/arc4/06_soul.md line 427: "The Osaka image flickers" vs line 7 "every gym memory ... is in Sendai" | Plan contradiction (NAG-08) |

## Findings

| ID | Ch (WN) | Evidence | What breaks | Verdict | Root cause | Severity | Fix idea (touches) |
|---|---|---|---|---|---|---|---|
| NAG-01 | 29, 44, 49 (052, 083, 093) | arc2.md:3795 "he reached for the eye one more time and pulled... It came." vs arc3.md:3062 "I can't make it. I've tried." and arc3.md:4661 "He'd never asked for it with this much riding on it." | Arc 3 says no request ever worked; ch 29 shows one that worked at set point of an elimination match | Confirmed hole (overlaps SS-047) | ch 29 overdo written apart from the Arc 3 "ask nicely" design | Major | Ch 44: one line that the Seijoh pull worked once and cost the nosebleed, and tonight he asks without pulling; ch 49: "with this much riding" becomes "since Seijoh". Touch ch 44, 49 (WN 083, 093), CORE file note |
| NAG-02 | 47 (088) | arc3.md:3937 "a blink early on Hinata's first real quick, and he'd dug a ball nobody should have dug" vs arc1.md:2216 "For a long second his legs didn't move." | Recap merges the ch 5 freeze and the later dig | Confirmed hole (overlaps SS-061) | Recap written from memory | Minor | Split into two beats: froze on the first quick, dug the cut-across. Touch ch 47 (WN 088) |
| NAG-03 | 52 (099) | arc3.md:5738 "It only lasts a second, and only on one person." vs arc3.md:2631 "it had held for two whole rallies" and arc3.md:4345 "Then the eye moved to the ace" | Nagi states a rule his own camp days broke | Confirmed hole (overlaps SS-046) | Line written for Mio's Haki joke | Minor | "Usually only a second. Usually one person." or Mio reminds him of the Ubugawa rallies. Touch ch 52 (WN 099), CORE file |
| NAG-04 | 31, 33 (057, 060) | arc2.md:4806 "Now all three pairs were on Hinata's feet." (before the serve) vs arc2.md:5324 "Then when the pass went up, they stopped watching your hands." | Dinner retelling moves the switch from before the serve to the pass | Confirmed hole (overlaps SS-029) | Retelling not checked against ch 31 | Minor | Change ch 33 to "Before the serve... they stopped watching your hands." Touch ch 33 (WN 060) |
| NAG-05 | 33, 34 (060, 062) | arc2.md:5324 "They watched Hinata's feet. Only his feet." then arc2.md:5328 "Hinata was looking down, under the table, at his own feet" then arc2.md:5676 "I want to keep my eyes open." | Nagi's read is the visible trigger for Hinata's canon eyes-open decision, the morning after | Unexplained | Habit 1 (clever person explains) applied to Hinata's canon turn | Minor | Let Kageyama ask and Nagi answer only "Oikawa-san talked to each of them", and let Hinata reach the feet himself, or move Hinata's realization to Ukai Ikkei per canon [memory]. Touch ch 33 (WN 060) |
| NAG-06 | 52 (099) + Arc 4 plan | arc3.md:5590 "He was good at nineteen," / arc3.md:5602 "His knee." / arc3.md:5608 "In a gym in Sendai," / "A long time ago." | Hinata, a Miyagi kid, now has name, number, position, injury and city; Ikkei (ch 42) knows old Sendai volleyball; Arc 4 plan line 308 has Hinata ask "if Matsumoto ever played in Tokyo" | Unexplained | Ch 52 written before the Dec 17 "nobody from his life exists" rule | Minor | Drop "Sendai" (keep "A long time ago."), and cut the Tokyo hook from planning/arc4/06_soul.md; add to 08_continuity.md "nobody looks him up". Touch ch 52 (WN 099), arc4 plans |
| NAG-07 | 1, 6, 10 (001, 013, 019) | arc1.md:87 "A V.League club that had watched him at university" / arc1.md:2915 "Old V.League pro matches on the family PC." | Satoshi worked eight years inside the V.League; Nagi now watches V.League tape in a world where none of those clubs, coaches or players exist, and never notices | Unexplained | Same-name league is fine in canon [memory: Haikyuu has a V.League]; the Dec 17 rule makes the gap visible | Minor | One line in ch 6 or ch 14: the tape is full of strangers, no club he knew, and he stops looking for them. Touch ch 6 (WN 013), bible Satoshi section |
| NAG-08 | Arc 4 plan | planning/arc4/06_soul.md line 427 "The Osaka image flickers" vs line 7 "every gym memory ... is in Sendai" | Plan breaks its own rule | Unexplained | Plan drafted before the Sendai rule | Cosmetic | Change "Osaka image" to "Sendai image". Touch planning/arc4/06_soul.md |
| NAG-09 | 42-46 (077-087) | arc3.md:2222 "That one sees the hit before the hitter does." / arc3.md:2513 "You play like an old man." / arc3.md:3445 "It's IQ," / arc3.md:3574 "either stupid or an ace." / arc3.md:3616 "You'd make a fine analyst," / arc3.md:3708 "You know how to hit," | Six clever people clock him in five chapters; CORE habit 1 says ration | Unexplained (overlaps SS-049) | Each camp chapter has its own notice beat | Minor | Cut Lev's line or Nekomata's "fine analyst", and give one of the slots to Tsukishima's dryness or to nobody. Touch ch 43, 46 (WN 080, 086) |

## Details

**NAG-01.** Reproduce: read arc2.md:3715 to arc2.md:3795 (ch 29: he asks at 22-21, nothing; at set point he pulls and it comes, then the nosebleed). Then arc3.md:2946 "He'd asked before. In April, in May, on courts in Miyagi, he'd stood with his jaw clenched and begged it to come, and it never had." The narration limits itself to April and May, so it can stand. The dialogue to Mio does not: arc3.md:3062 "It always just comes when it wants," ... "I can't make it. I've tried." And ch 49 arc3.md:4661 says he never asked with this much riding, though ch 29 was an elimination match. A reader who remembers the ch 29 climax will stop here. Fix in one beat: ask (an invitation) versus pull (force), and Nagi names the difference once.

**NAG-02.** arc3.md:3937 compresses ch 5. In ch 5 the first firing is a freeze (arc1.md:2216), and the dig comes on the second firing (arc1.md:2368). The freeze is the CORE "first use he freezes" rule, so the recap erases the rule's one proof.

**NAG-03.** Mio is ten and the line is said to a joke, so some readers will take it as Nagi simplifying. As written it is a flat claim. Ch 43 has the eye hold two rallies on its own (arc3.md:2631) and ch 48 has it move from setter to ace in one firing (arc3.md:4345).

**NAG-04.** Pure continuity. Ch 31 is the scene; ch 33 retells it wrong by one step.

**NAG-05.** The Continuity note for ch 33 says "What they do with it is theirs", and the prose keeps Nagi quiet after the read. Still, the order on the page is: Nagi says "feet", Hinata stares at his feet, next morning Hinata asks to open his eyes. That reads as cause and effect. The CORE test ("who walks out of the scene bigger") gives this one to Nagi.

**NAG-06.** The brief says the ch 52 name fits, and "Nobody's heard of him." helps. The risk is the rest of the clue set. Nothing in Arc 3 makes Hinata look, and Hinata "I'll remember him." (arc3.md:5614) reads as closure. The Arc 4 hook candidate is the live danger.

**NAG-07.** [memory] Haikyuu canon has a V.League (Bokuto and Hinata play in it after the timeskip), so the league name is safe. The hole is Nagi's silence: an analyst who knew every coach and player in his league would notice they are all gone.

**NAG-08.** Plan file only; the book uses Sendai throughout (arc1.md:81, arc3.md:5413).

**NAG-09.** Arcs 1-2 are well rationed. Arc 3 is where the habit stacks, mostly because the camp brings many experts. Kenma's lines (ch 49, 52) are reactions to plays, not praise, and can stay.

## Preference list

- P-01: Eye frequency climbs in Arc 3: 9 firings in ch 39 to 51 (two weeks) against 5 match days in Arcs 1-2. "Used occasionally" is still true per match, but the camp feels eye-heavy. Ganesh's call.
- P-02: "eight years" appears 25 times in 18 chapters; ch 39, 41, 42 use it twice each. Could thin to about 12.
- P-03: Satoshi-scale counts (a hundred, a thousand, fifty) return in Arc 3: arc3.md:213, arc3.md:1596, arc3.md:2048, arc3.md:2555, arc3.md:5261. B13 thinned Arc 1; Arc 3 refills it.
- P-04: Yamaguchi toss ask, arc2.md:457 "Can you show me your toss? Just the toss. Ten times." A university wing spiker served for 12 years; the scene works because it is about counting wall rows and it is Yamaguchi's POV. Could add one line that the float is new to this arm.
- P-05: Ch 50 bad ball. Hinata runs for it, then decoys and gives it: arc3.md:4919 "MINE!" said Nagi. / arc3.md:4951 "I GAVE IT TO YOU! I GAVE IT TO YOU!" Hinata keeps his new-quick moment (arc3.md:4837) and his choice, and it reads as rivalry. A reader who loves Hinata may still feel the ace's ball moved to Nagi (overlaps SS-057).
- P-06: The eye-dig scenes share wording: "the way you feel somebody sit down next to you on a bench" (arc3.md:2956, arc3.md:4339, arc3.md:4669, arc3.md:5069). Repeated proof of talent in the same shape.
- P-07: Ch 46, Nagi pays Akaashi with Bokuto's tells (arc3.md:3684 "And he stops saying your name,"). Akaashi already knew two of three, which protects him, but the scene still has Nagi out-reading Akaashi on his own hitter.
