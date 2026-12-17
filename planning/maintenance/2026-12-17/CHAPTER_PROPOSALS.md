# Chapter proposals, Dec 17 (Step 4)

Three changes, chosen without waiting, as the Dec 17 task list asks. Step 5 applies them to the book (arc1.md, arc3.md) and Step 6 copies them to the Webnovel files. Word counts use `len(text.split())` on the Webnovel file, heading included.

| Change | Book | Webnovel | Words before | Words after | Touches a cut |
|---|---|---|---|---|---|
| 4a trim | arc1.md, ch 4 "Three on three" | 009 | 2,574 | 2,358 | No (first and last paragraphs untouched) |
| 4b new cut | arc3.md, end of ch 47 and start of ch 48 | 089 and 090 | 1,375 and 1,522 | 1,240 and 1,657 | Yes (map row for 090 changes; 089's ending changes) |
| 4c Ushijima beat | arc3.md, ch 52 "Barbecue" | 099 | 2,491 | 2,503 | No (the magnet stays the last line) |

---

## 4a. WN 009 (book ch 4): trim to about 2,340 words

**Result:** 2,574 to 2,358 words (minus 216). That is 18 words over the target. Every further cut I tried took a line of dialogue, a score or a joke, so I stopped here.

**What stays:** every beat, every line of dialogue, the scores the reader follows (1-5, 10-11, 13-12, 14-14, 17-16, 20-16 and the end), every joke (Kageyama red to the ears, Tanaka grinning, Tsukishima bored), and every line a later chapter relies on (grepped: Sho early on the set, counting one before he hits, the serve that "had to go in", Tsukishima going up last on purpose).

**What goes:** narration only. Long "and... and... and" rally chains are split into short sentences (plain English rule 8), the step-by-step pass lists inside rallies are folded, two repeated "went back to his spot" beats are rewritten, and one line where Sho sees Kageyama's face is dropped so that moment stays Kageyama's (CORE: let some private moments happen without him).

**Not reused:** the Dec 15 held trim in /mnt/project-files/endings_balcony/. It cut a "Sorry, Tsukki" line, and dialogue is never cut.

**Not cut:** Tanaka's line that explains the quick. The glossary may not have that entry yet, and the line is his voice.

**AI pattern scan** (`aipatterns.py file` on the trimmed draft): the only non-repeat hits are original lines I didn't touch ("more or less", two adjective pairs, "his whole body wanted"). None of the new sentences adds a hit.

Each Old below appears exactly once in WN 009 and once in arc1.md (checked after CRLF to LF). Step 5 checks again before writing.

### 4a.1

**Old:**

> He came down. The ball came down after him and landed on his forearm on the way, and dribbled over the net, and Hinata dove and dug it, and Kageyama set Tanaka, and Tanaka hit it into the floor between Sho and Yamaguchi before either of them had turned around.

**New:**

> He came down. The ball came down after him, bounced off his forearm and dribbled over the net. Hinata dove and dug it, Kageyama set Tanaka, and Tanaka hit it into the floor between Sho and Yamaguchi before either of them had turned around.

### 4a.2

**Old:**

> Kageyama served again, at the corner. Tsukishima took it. Yamaguchi's set drifted tight and nearly over, and Tanaka slammed it, and Tsukishima got a hand on it and sent it back up, and Hinata, going for it, ran into Tanaka, and the ball fell between them.

**New:**

> Kageyama served again, at the corner. Yamaguchi's set drifted tight, and Tanaka's spike came back up off Tsukishima's hand. Hinata ran into Tanaka going for it, and the ball fell between them.

### 4a.3

**Old:**

> Hinata served from the end line, a plain overhand that came in high and slow, and Tsukishima passed it to Yamaguchi, and Yamaguchi set Sho, and Sho was early again and hit it off his own fingertips into Hinata's side, where Kageyama dug it to the net. Kageyama set Hinata. Fast, flat, out toward the left.

**New:**

> Hinata served, a plain overhand that came in high and slow. Yamaguchi set Sho, and Sho was early again and hit it off his own fingertips into Hinata's side, where Kageyama dug it to the net. Kageyama set Hinata. Fast, flat, out toward the left.

### 4a.4

**Old:**

> He waited, tall and still, with his hands at his chest, and watched Hinata go up, and went up himself when Hinata was nearly at the top, late, unhurried, and put his hands out over the net.

**New:**

> He waited with his hands at his chest and watched Hinata go up. He went up himself when Hinata was nearly at the top, late and unhurried, and put his hands out over the net.

### 4a.5

**Old:**

> Tsukishima blocked Hinata a third time at 9-9, and Hinata clenched his fists. Tanaka hit one off Yamaguchi's arms to tie it. At 10-10, Kageyama served an ace into the corner, and Sho, on the next one, got his feet there first and his arms flat and passed it, high, nearly to Yamaguchi. Yamaguchi set Tsukishima, and Tsukishima tipped it over Hinata's head into the empty middle. 11-11.

**New:**

> Tsukishima blocked Hinata a third time at 9-9, and Hinata clenched his fists. At 10-11, Sho got his feet to Kageyama's serve first and his arms flat, and passed it high, nearly to Yamaguchi. Yamaguchi set Tsukishima, who tipped it over Hinata's head into the empty middle. 11-11.

### 4a.6

**Old:**

> Yamaguchi served. Tanaka passed it, and Kageyama set Tanaka, and Tsukishima got a touch on it, and it came up off his fingers soft and high on Sho's side.

**New:**

> Yamaguchi served. Tsukishima got a touch on Tanaka's attack, and it came up off his fingers soft and high on Sho's side.

### 4a.7

**Old:**

> Yamaguchi served again and lost the rally to a Tanaka spike off his forearm. 12-12. Hinata served into the net. 13-12.
>
> That made it Sho's serve.

**New:**

> Two rallies later, at 13-12, it was Sho's serve.

### 4a.8

**Old:**

> Satoshi's serve had been a jump topspin, hard, the kind that came off a long toss and a full approach, and Sho's arms had no idea how to do it.

**New:**

> Satoshi's serve had been a hard jump topspin, and Sho's arms had no idea how to do it.

### 4a.9

**Old:**

> Tanaka served. Tsukishima passed, Yamaguchi set Tsukishima, and Hinata got a hand on the attack and kept it alive for Kageyama, who set Tanaka on the left.

**New:**

> Tanaka served. Hinata kept the rally alive with a hand on Tsukishima's attack, and Kageyama set Tanaka on the left.

### 4a.10

**Old:**

> Kageyama served. Tsukishima passed, and Yamaguchi set Sho, and Sho hit it straight into Hinata's raised hands, and it dropped on his own side. 17-16.
>
> Kageyama served again. Tsukishima passed it, Yamaguchi set him, and Tsukishima's attack came off Tanaka's block high into Hinata's side, where Tanaka dug it up to the net.

**New:**

> Kageyama served. Sho hit Yamaguchi's set straight into Hinata's raised hands. 17-16.
>
> Kageyama served again, and Tanaka dug Tsukishima's attack up to the net.

### 4a.11

**Old:**

> 19-16. Yamaguchi served again. Tanaka passed it. Kageyama, still red to the ears, set him high and safe, and Tanaka hit it into Tsukishima's hands, both of them, and it went down on Tanaka's side.
>
> 20-16.

**New:**

> Yamaguchi served again. Kageyama, still red to the ears, set Tanaka high and safe, and Tanaka hit it into both of Tsukishima's hands.
>
> 20-16.

### 4a.12

**Old:**

> He came to the sideline beside Daichi and said Kageyama's name, quietly, and the shouting stopped.

**New:**

> He came to the sideline beside Daichi, and the shouting stopped.

### 4a.13

**Old:**

> Yamaguchi's careful underhand serve floated over the tape, Hinata passed it badly, and Tanaka hit Kageyama's tight set into Tsukishima's hands. Yamaguchi's next serve went into the net.

**New:**

> Yamaguchi's careful underhand serve won a point when Tanaka hit into Tsukishima's hands. His next serve went into the net.

### 4a.14

**Old:**

> Sho watched it from the corner and saw what Tsukishima was doing. He was going up last on purpose.

**New:**

> Tsukishima was going up last on purpose.

### 4a.15

**Old:**

> So he stood still at the line and tossed it low and hit a plain float, flat-handed, the serve a junior high kid hits, and it went over the tape by a hand's width and dropped in front of Hinata,

**New:**

> So he stood still at the line, tossed it low and hit a plain float, flat-handed, the serve a junior high kid hits. It cleared the tape by a hand's width and dropped in front of Hinata,

### 4a.16

**Old:**

> Tanaka went back to his spot grinning at the floor.

**New:**

> Tanaka walked back to his place grinning at the floor.

### 4a.17

**Old:**

> Tsukishima landed. Sho went back to his. Neither of them looked at the other.

**New:**

> Tsukishima landed, and neither of them looked at the other.

### 4a.18

**Old:**

> Tanaka served again, at the corner, where Tsukishima was already standing. Tsukishima passed. Yamaguchi set Sho, and Sho watched the ball stop and counted one and hit it past Hinata's hands into the floor. 14-14.

**New:**

> Tanaka served again, at the corner, where Tsukishima was already standing. Yamaguchi set Sho off Tsukishima's pass, and Sho watched the ball stop, counted one and hit it past Hinata's hands. 14-14.

### 4a.19

**Old:**

> Tsukishima landed, already looking bored. On the way past Sho he said, with his eyes on the floor, too low for anybody else:

**New:**

> Tsukishima landed, already looking bored, and said on the way past Sho, too low for anybody else:

### 4a.20

**Old:**

> Tsukishima kept serving. Hinata hit Kageyama's set into the net, and on the next rally Kageyama set Tanaka so fast

**New:**

> Tsukishima kept serving. Hinata hit a set into the net, and then Kageyama set Tanaka so fast

### 4a.21

**Old:**

> Tsukishima's serve was long and safe. Tanaka passed it. Kageyama had the ball,

**New:**

> Tanaka passed Tsukishima's long, safe serve. Kageyama had the ball,

### 4a.22

**Old:**

> On Sho's side of the net, Tsukishima rolled his eyes. Yamaguchi bounced on his heels at the end line with the ball, his serve again. Sho bent his knees and sank into his ready position in the corner and watched.

**New:**

> Tsukishima rolled his eyes. Yamaguchi bounced on his heels at the end line, his serve again. Sho sank into his ready position in the corner and watched.

### 4a.23

**Old:**

> Sho landed and stood with his arms at his sides while Hinata's side cheered, and the analyst in him did the sum he hadn't been able to do on Friday night.

**New:**

> Sho stood with his arms at his sides while Hinata's side cheered, and the analyst in him did the sum he couldn't do on Friday night.

### 4a.24

**Old:**

> He went to the end line with the ball. His second serve in a game, and this one had to go in.

**New:**

> It was his second serve in a game, and this one had to go in.

### 4a.25

**Old:**

> and Kageyama had just heard himself start shouting them again. Sho saw it land on his face.

**New:**

> and Kageyama had just heard himself start shouting them again.

---

## 4b. WN 089 (book ch 47): a stronger ending

WN 089 now ends: "Sho lay with his aching fingers folded on his chest and listened to the cicadas start up again outside, and didn't count anything at all." It's a quiet close, and the reader has no reason to turn the page.

**Options:**

1. **Move the cut back one scene (chosen).** WN 089 ends on "Tomorrow was the last day. Four games: Shinzen, then Nekoma, then Ubugawa, and Fukurodani last. Karasuno hadn't won a game all week." The futon scene (Hinata's "Tomorrow. We're going to win one." / "We've never beaten Shinzen.") moves, word for word, to open WN 090. *For:* a hard hook with a fact the reader feels; no new prose; WN 090 then opens on Hinata's promise and goes straight into "Shinzen" between every bowl and the Shinzen match, so the promise pays off in the same chapter. *Against:* the Webnovel tool keeps each Webnovel file inside one book chapter, so the book has to move too: the futon scene leaves the end of book ch 47 and opens book ch 48. Ch 48 then starts on the night before the last day.
2. **End WN 089 inside the futon scene, on Hinata deciding something** ("...the way he did when he'd decided something."). *Against:* it needs Tanaka's sleep-talk line moved or cut, and dialogue is never cut; it also drops Sho's "didn't count anything" close, which loses its point.
3. **Write a new last line.** *Against:* new prose where moving the cut does the job; the task prefers moving or trimming.

**Why 1:** it keeps every word, gives WN 089 the strongest ending already on the page, and puts Hinata's promise in the chapter where he keeps it.

**The change (book, Step 5):**

- **arc3.md ch 47:** remove the last scene, from the `---` before "In the classroom, on the futons, in the dark, Hinata whispered across the gap." through "...and didn't count anything at all." Ch 47 then ends on "Karasuno hadn't won a game all week."
- **arc3.md ch 48:** the same paragraphs, unchanged, go right after the heading "## Chapter 48: 4 into 1", then a `---`, then "On the last morning Yaku served ten at him at 6:05...".
- **Continuity:** the "**Futons:**" line moves from the ch 47 block to the ch 48 block, and ch 48's first line notes that the chapter opens on night 7. Nothing else in either block changes. Grepped: no later chapter, the bible, handofff, design.md or the Arc 4 plan says where the futon scene sits.

**Webnovel (Step 6):** `check` should report the moved paragraphs and a CUT for 089; then `map` changes only the 090 row (anchor "In the classroom, on the futons...") and the 089 ending column.

**Word counts:** WN 089 1,375 to 1,240 (above the 1,200 floor); WN 090 1,522 to 1,657.

---

## 4c. WN 099 (book ch 52): a short Ushijima beat

WN 098 sets Ushijima up (Kuroo's top three, Hinata's "He's who we have to beat to get to Tokyo.", and the June newspaper photo Dad left beside Sho's bowl). WN 099 ends on the first page of *SHO 2* and the fridge magnet, and the name isn't used again.

**Options:**

1. **One line on the first page of *SHO 2* (chosen).** After "*1 more.*" and before the bottom line, Sho writes the name from the newspaper: *Ushijima.* *For:* no new scene; it uses things already on the page (the newspaper square, the notebook he is writing in); the bottom line and the magnet stay the last beats, so Mio's thread still closes the arc; the Arc 4 plan's REACH page (*USHIJIMA?* at the arrow, ch 70) becomes a callback to it. *Against:* the name sits inside the list, so it pulls a little less than a last line would.
2. **Add the name after the magnet line.** *Against:* two endings compete, and the magnet loses its place as the arc's last image.
3. **Sho tucks Dad's newspaper square into the back of *SHO 2*.** *Against:* it adds a fact (that he kept the clipping) that no chapter set up and the Arc 4 plan doesn't use.

I left out "Left-handed" after the name. The photo shows his left arm, but the Arc 4 plan has Sho meet the left-handed spin on court (04_opponents, "The eye vs Ushijima"), and a note now would take some of that away.

**Old (once in WN 099, once in arc3.md):**

> \*1 more.\*
>
> And then, at the bottom,

**New:**

> \*1 more.\*
>
> Under that he wrote the name from Dad's square of newspaper.
>
> \*Ushijima.\*
>
> And then, at the bottom,

(The backslashes only show the asterisks in this file; the chapter text has plain `*1 more.*` and `*Ushijima.*`.)

**Clock:** the same night as the rest of the chapter, the day after the camp (late July 2012). Nothing about the prelims calendar changes.

**Knock-on lines (Step 5, same commit):**

- arc3.md ch 52 Continuity, "Page 1 of SHO 2": add *Ushijima.* after *1 more.*
- planning/arc4/06_soul.md line 23 (SHO 2, page 1): add *Ushijima.* after *1 more.*, so the plan matches the book. Line 36 ("written at the bottom of SHO 2") stays true.

**Word count:** 2,491 to 2,503.
