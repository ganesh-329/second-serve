# PLACES audit (prompt 03, category 3)

Prefix PLC. Scope: every chapter 1 to 52 of arc1.md, arc2.md, arc3.md and their Continuity blocks, read in order, for where people and places are, who is present, and what can be seen or heard from where. For overheard private talks this file judges only the physics (distance, noise, walls); who-may-know belongs to the KNOWLEDGE file.

## Summary

| Verdict | Count |
|---|---|
| Confirmed hole | 0 |
| Unexplained | 3 (PLC-01, PLC-02, PLC-03) |
| Already fixed | 2 (PLC-04, PLC-05) |
| Not a hole | 5 (PLC-06 to PLC-10) |
| Preference | 1 (end of file) |

| Severity (open items only) | Count |
|---|---|
| Major | 0 |
| Minor | 2 (PLC-01, PLC-03) |
| Cosmetic | 1 (PLC-02) |

Top root causes:

1. The shrine is used as a handy landmark in two different spots: on the climb to Nagi's house near the top of his hill, and one block from the school's back gate, in sight of the gym step (PLC-01).
2. The gym key is one key on a red string, given to Tanaka in ch 2, but in ch 11 Daichi waits to lock up (PLC-02).
3. One sound line puts "the quiet" in the same beat as the Seijoh girls screaming (PLC-03).

The book is careful with sight and sound in most places: Mio's rail move in ch 29 to ch 31 is walked step by step, Nagi "couldn't hear him over the drum" in ch 24, Mio can't hear Nagi shout in ch 30 (fixed by c409a44), and Ukai's lines in ch 37 are said "not quietly".

## Maps (from book quotes only)

### Nagi's walk between home and school

Facts on the page:

- Distance: arc1.md:105 "a two-story house twenty minutes' walk from the school gate"; arc1.md:267 "Home was a twenty-minute walk. He ran it in twelve."; arc1.md:4475 "It was a twenty-minute walk home from school"; arc2.md:5418 "because the house was twenty minutes away". Consistent everywhere.
- Home is at the top of a hill: arc1.md:269 "He ran up the hill past the dry cleaner's, the shrine with the one stone fox and the house with the dog that barked at everybody"; arc1.md:2833 "At the top of the hill, outside the house with the dog".
- The school is on a hill too: arc1.md:3000 "Sakanoshita was the little shop at the bottom of the hill"; arc1.md:3225 "The shop sat at the bottom of the hill below the school"; arc2.md:5888 "Tanaka stood on the step and watched him come all the way up the hill." So the walk goes down the school hill, across low ground, and up Nagi's hill.
- The station is near home: arc1.md:1680 "The bakery by the station near home"; arc1.md:5290 "the 7-Eleven by the station on his way to school". The sports shop is near the station: arc1.md:1820 "The shop by the station shuts at seven."; arc1.md:2805 "The sports shop was on the second floor over a pharmacy".
- On the walk: arc2.md:5422 "The konbini by the shrine had its lights on." and "At the crossing by the post office Dad stopped". Ch 3 dawn run: arc1.md:1061 "The konbini by the shrine had two nikuman left" and arc1.md:1063 "The cherry trees by the shrine were still in bud".
- From the bus: arc1.md:4445 "The river went past under the bridge" (bus route back from Seijoh); on foot the club walks "down the road" to a bridge, arc1.md:3279 "Sugawara dropped back beside Nagi for a few steps at the bridge".
- Other directions: arc1.md:5196 "They walked down toward the main road in a row ... the last of the light going purple over the rice fields."
- Eye clinic (not on the walk): arc2.md:5032 "The clinic was on the third floor of a building beside Sendai Station, above a pharmacy"; arc3.md:2327 "The clinic was the same one as in June, up the stairs above the pharmacy"; arc2.md:5128 "They took the train back, twenty-five minutes". So "the station near home" is a local station, 25 minutes by train from Sendai Station. Fine.
- Restaurant after Seijoh: arc2.md:5168 "The restaurant was on the corner across from Karasuno's back gate".
- Yamaguchi's Sundays: arc2.md:345 "the bus stop on the main road"; arc2.md:395 "Shimada Mart was a small supermarket in the middle of the street, between a dry cleaner and a shop that sold tea"; arc2.md:515 "He ran the electronics shop at the end of the street." This street is in Yamaguchi's part of town; the book never says how far it is from Nagi's house.

Simple map (north not given in the book; left to right is the order of the walk):

```
 SCHOOL HILL                         LOW GROUND                         NAGI'S HILL
 Second Gym (step) ... path down     main road, rice fields,            dry cleaner's
 back gate, restaurant on corner     bridge over the river (bus)        shrine with one stone fox  <-- ch 1, ch 6
 Sakanoshita at the bottom           local station: bakery, 7-Eleven,   house with the dog
 shrine at the foot of the path <--  sports shop over a pharmacy        top of the hill: HOME
   (ch 34, ch 37, ch 33)             konbini by the shrine (?)
                                     crossing by the post office
                                     20 minutes on foot end to end; train 25 min to Sendai Station (clinic)
```

The shrine appears twice on this map. That is PLC-01.

### School

- Second Gymnasium: big door with a concrete step facing down the hill (arc2.md:5608 "He stood on the step with the key on his finger and watched the bottom of the hill"), a side door with a light "broken since June" (arc3.md:1776 "The light over the side door had been broken since June."), a stage, the storage room for the net.
- Behind the gym: arc1.md:928 "Behind the gym, under the one light that worked".
- Club room: arc1.md:3158 "the little changing room up the outside stairs".
- Vending machines: arc1.md:1270 "the vending machines by the bike sheds".
- Class 1-5: arc1.md:620 "the same third-floor classroom, 1-5, the window row, at the back ... and a view of the hill behind the gyms".
- Morning practice: 7 to 8 for the club; dawn sessions are Nagi, Tanaka and whoever joins. arc1.md:1652 "Tsukishima came to morning practice at seven like everybody else, and to the dawn one never."; arc1.md:2978 "The second years who lived far out only came to afternoon practice".
- Key: arc1.md:886 "a single brass key on a red string with a plastic tag that said Gym 2"; arc2.md:5592 "The key to the Second Gymnasium lived on a red string". Coach has his own set in Arc 3: arc3.md:1856 "Ukai came out of the club room at 8:10 with the keys". See PLC-02.

## Findings table

| ID | Ch (WN) | Evidence | What breaks | Verdict | Root cause | Severity | Fix idea (touches) |
|---|---|---|---|---|---|---|---|
| PLC-01 | 1, 4, 6, 33, 34, 37, 41 (002, 008, 013, 061, 062, 066, 076) | See Details 1 | The shrine sits on the climb to Nagi's house near the top of his hill (ch 1, ch 6), but also one block from the school's back gate and in sight of the gym step at the foot of the school path (ch 33, ch 34, ch 37) | Unexplained | Landmark reused without a fixed spot | Minor | Keep the shrine near home (ch 1, ch 6, ch 11, ch 33, ch 41) and give the school path its own landmark: ch 34 "where the path came around by the bike sheds" / ch 37 "When Nagi came past the gate" / ch 4 "from the side path"; ch 33 move "by the corner by the shrine" to "by the post office". Touches arc1.md ch 4; arc2.md ch 33, ch 34; arc3.md ch 37; WN 008, 061, 062, 066 |
| PLC-02 | 2, 11 (005, 022) | arc1.md:886 "a single brass key on a red string" given to Tanaka; arc1.md:924 "Tanaka locked the big door behind the three of them"; then arc1.md:4965 "Nagi and Daichi, who was waiting by the door to lock up" | One key, held by Tanaka since Apr 3, but Daichi locks up on Apr 11 with Tanaka gone | Unexplained | Ch 11 written before the key thread became a running beat | Cosmetic | "Daichi, who was waiting by the door for Tanaka to bring back the key" or "who had the captain's spare". Touches arc1.md ch 11, WN 022 |
| PLC-03 | 31 (056) | arc2.md:4632 "The Seijoh girls screamed. On Karasuno's side the drums stopped in the middle of a beat, and in the quiet Nagi heard, above and behind him, Shimada's voice, low" | A low voice from the second-floor rail is heard on court "in the quiet" in the same moment the girls scream across the gym | Unexplained | Sound beat wanted both the scream and the hush | Minor | Put Shimada's line a beat later: "When the screaming died, Nagi heard ...", or make it not low: "Shimada's voice, loud in the gap". Touches arc2.md ch 31, WN 056 |
| PLC-04 | 4 (008, 009) | DEC17_NOTES_DONE.md B6: "no caretaker; Tanaka stays with the key" | Who locks the gym after the evening practice | Already fixed (3c3231f) | Old caretaker line | Cosmetic | None |
| PLC-05 | 30 (053) | arc2.md:4033 "Mio couldn't hear a word of it over the drums and the girls." | Mio on the far balcony could not hear Nagi shouting | Already fixed (c409a44, B15) | Old line had her hear it | Cosmetic | None |
| PLC-06 | 29 (051) | arc2.md:3693 "Nagi was at the left end of the net, close enough to the bench to hear it." | Nagi hears Ukai talk to Takeda at the bench during a loud match | Not a hole | The text places him near the bench and says so | None | None |
| PLC-07 | 24 (042) | arc2.md:1833 "Nagi couldn't hear him over the drum, which had started again on the far balcony." | Kageyama's words to Asahi are kept from Nagi by noise | Not a hole | Correct physics | None | None |
| PLC-08 | 41 (076) | arc3.md:1856 "Ukai came out of the club room at 8:10 with the keys"; arc3.md:1878 "and went to lock the gym" | Ukai locks up, Tanaka holds the key | Not a hole | A coach's own keys are normal; evening, not dawn | None | None |
| PLC-09 | 44 (083) | arc3.md:2926 "Around the corner, out of the light from the windows, Yamaguchi's voice came out of the dark, louder than Nagi had ever heard it." | Nagi overhears Yamaguchi and Tsukishima | Not a hole (physics) | Close range, a raised voice, quiet night; Nagi walks on past | None | Knowledge side is for the KNOWLEDGE file |
| PLC-10 | 29 to 31 (051 to 057) | See Details 2 | Mio's seat and Dad's seat: across the court behind the Seijoh girls, then Mio alone at the rail over Karasuno's bench | Not a hole | The walk around is on the page in ch 30 | None | None |

## Details

1. PLC-01, the shrine.
   - Near home, on the uphill: arc1.md:269 "He ran up the hill past the dry cleaner's, the shrine with the one stone fox and the house with the dog that barked at everybody" and he "wasn't out of breath at the top". Ch 6, walking home from the sports shop by the station: arc1.md:2803 "they walked to the station", then arc1.md:2831 "On the way home, at the konbini by the shrine, Nagi stopped." and arc1.md:2833 "At the top of the hill, outside the house with the dog". Order: school, station, shrine, top of hill, home. Ch 11 on the walk home: arc1.md:5051 "Under the light of the vending machine by the shrine" and arc1.md:5057 "Somewhere behind the shrine a dog barked twice and stopped." (the dog again). Ch 41 coming home from the bus at midnight: arc3.md:1678 "At the corner by the shrine Dad said".
   - Near school: ch 33, leaving the restaurant across from the back gate: arc2.md:5420 "By the end of the first block Nagi could hear the rain drumming on Dad's left shoulder, and by the corner by the shrine Dad's whole left sleeve was dark." That puts it about two blocks into a twenty-minute walk. Ch 34, Tanaka on the gym step: arc2.md:5608 "watched the bottom of the hill where the path came around by the shrine". Ch 37: arc3.md:9 "When Nagi came past the shrine, Tanaka stood up and put the key in the lock". Ch 4: arc1.md:1830 "Nagi, coming in the other way from the shrine" (other way from the school gate).
   - Reproduce: draw the walk from ch 6 (station, then shrine, then top of hill) and from ch 33 (one block, then shrine, then post office). The shrine moves from the last few minutes of the walk to the first few. Two shrines are possible in Japan, but the book always says "the shrine" and ties both to one konbini ("The konbini by the shrine" in ch 3, ch 6 and ch 33), so a reader takes it as one place.

2. PLC-10, Mio and Dad at Seijoh. Ch 26: arc2.md:2715 "Across the court, behind the Seijoh girls, a man in a gray jacket was reading a newspaper folded small". Ch 27: arc2.md:2918 "Across the court, behind the Seijoh girls, Mio was standing on her seat with both hands on the rail." Ch 29: arc2.md:3881 "at the second-floor rail right over Karasuno's bench, a long way around from where she'd stood all morning". Ch 30 walks it: arc2.md:4127 "The second floor went all the way around." Ch 31: arc2.md:4862 "And Mio, standing on her seat, with both hands on the rail." Everyone is where the last scene left them.

## Checked and fine (no ID)

- Ch 3, Wed Apr 4 dawn run from the konbini by the shrine to the gym by 4:58 (arc1.md:1063 "he reached the second gym"): fits either shrine spot.
- Ch 12 landing: Nagi hears Hinata on the stairs from the landing; short range, stairwell.
- Ch 15: arc1.md:6689 "Ukai, grumbling, had gone across the road to the shop", so Sakanoshita is across the road from where they were. Fits "at the bottom of the hill below the school" [unsure: I did not re-check which gym ch 15 is in].
- Ch 23 to 26 rails: Karasuno watches Date Tech and Seijoh from the second-floor rail; Oikawa at the rail above Karasuno's court; positions stay put.
- Ch 34: Nagi on the step at 4:53 hears the gym through the door Tanaka propped open "so the sound would carry". Physics stated.
- Ch 37: Ukai to Takeda "not quietly": the team hearing it is intended.
- Ch 45: arc3.md:3361 "Ukai heard Kageyama's answer from the bench." Short range, gym.
- Ch 47: arc3.md:3957 "Nagi was too far away to hear most of it. He heard the end, because Bokuto's voice never stayed lo[w]": fits.
- Gym key: Tanaka holds it from ch 2 to Arc 3 (arc2.md:5592, arc3.md:9); only ch 11 breaks the chain (PLC-02).
- Twenty-minute walk: same in every chapter that names it.
- Clinic location: same building in ch 32 and ch 43.

## Preference

- The dry cleaner's appears both on Nagi's hill (arc1.md:269) and next to Shimada Mart (arc2.md:395). Two dry cleaners in two streets is normal; only worth changing if the author wants every landmark to be one of a kind.
