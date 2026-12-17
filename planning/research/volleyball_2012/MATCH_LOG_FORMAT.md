# Match log format for rotation.py

`rotation.py` checks one set at a time. You write the set as a plain text log, one line per rally, and it tells you the score after every rally, who served it, both teams' rotations, and every place where the log breaks the rules or contradicts itself.

Run it with:

```
python3 -I planning/research/volleyball_2012/rotation.py LOG_FILE
python3 -I planning/research/volleyball_2012/rotation.py LOG_FILE --quiet
```

`--quiet` prints only the errors and the result. Exit code 0 means no errors, 1 means errors, 2 means the log itself couldn't be read.

## When to use it

Use it whenever a chapter names scores and servers in the same set. A reader who counts can catch "Kageyama served at 10-10" when the rotation says it was Tanaka's turn. Nothing else in the repo catches that.

## The header

| Line | Meaning |
| --- | --- |
| `team A Karasuno` | Name for side A. Optional; side B the same with `team B`. |
| `A: Sugawara Tanaka Asahi Daichi Tsukishima Hinata` | Side A's starting rotation, position 1 first (position 1 is the server, 2 front right, 3 front middle, 4 front left, 5 back left, 6 back middle). Any number of players works, so a 3 on 3 is fine. Names are one word each. |
| `libero A Nishinoya` | Side A's libero (six a side only). |
| `first B` | Which side serves the first rally. Required. |
| `start 17-20` | Start mid-set at this score (A's score first). Then the lineup lines give the rotation at that moment, and `first` says who serves next. |
| `target 15` | Set length. Default 25; use 15 for a deciding fifth set. Two clear points are always needed. |

The receiving side's first server is the player at **position 2**, because a side rotates before it serves. So for a side that receives first, put its first server second in the lineup.

## Rally lines

One letter, the side that won the rally, with optional checks after semicolons:

```
A
B ; expect 10-11
B ; server Kageyama ; expect 10-11 ; note Kageyama's ace
```

- `server NAME`: the book says NAME served this rally.
- `expect 10-11`: the book gives this score after the rally (A's score first).
- `note TEXT`: a reminder printed in the timeline. Don't put `;` or `#` in a note.

## Events between rallies

| Line | Meaning |
| --- | --- |
| `sub A Yamaguchi for Tanaka` | Substitution. A starter coming back is written the same way: `sub A Tanaka for Yamaguchi`. |
| `libero A for Tsukishima` | The libero replaces a back-row player. |
| `libero A out` | The player the libero replaced comes back. |
| `check 18-20` | The book gives this score here. |
| `server A Nagi` | The book says Nagi serves the next rally. |
| `rot A Nagi Tsukishima Yamaguchi` | The book gives side A's rotation here, position 1 first. |
| `fill 9-9` | The book skips rallies up to 9-9. The tool tries every order of winners in the gap and keeps only the orders that fit every later check. |
| `end` | The set ends here. An error if nobody has won it. |

`#` starts a comment.

## What it checks

- The server of every rally comes from the rotation, so a named server in the wrong turn is an error.
- Every `expect`, `check`, `server` and `rot` line against the rallies.
- A rally after the set was already won, and an `end` at a score where nobody has won.
- The libero: no serving, no replacing a front-row player, a completed rally between two libero changes. When the libero would rotate to the front row, the player he replaced comes back automatically, as happens in a real match.
- Substitutions: six a set; a starter leaves once and comes back once, only for the player who replaced him (which puts him back in his own place); a substitute who left can't come back. An illegal substitution is reported and not carried out.

What it doesn't check: overlap at the serve (the book never gives court positions at the moment of the serve), time-outs, sanctions, and anything between sets. The rules are the 2009 to 2012 rules (see `RULES_2012.md`).

## With `fill` lines

With no `fill` line, the tool runs the log once and lists every error, carrying on after each one.

With `fill` lines, it searches. If at least one order of the skipped rallies fits every check, it says how many and prints the first. If none fits, it prints the branch that got furthest and the error that stopped it. That error is where the book's numbers first become impossible; everything before it can be made to work.

## Worked example 1: six a side, libero and a pinch server

`logs/example_six.log` (made up, not from the book):

```
team A Karasuno
team B Seijoh
A: Sugawara Tanaka Asahi Daichi Tsukishima Hinata
B: Oikawa Iwaizumi Matsukawa Hanamaki Kindaichi Kunimi
libero A Nishinoya
first B
libero A for Tsukishima
B ; server Oikawa ; expect 0-1
A ; server Oikawa ; expect 1-1 ; note Asahi off the block
sub A Yamaguchi for Tanaka                # pinch server
A ; server Yamaguchi ; expect 2-1
B ; server Yamaguchi ; expect 2-2
sub A Tanaka for Yamaguchi                # Tanaka back to his own place
A ; server Iwaizumi ; expect 3-2
check 3-2
```

Part of the output:

```
  2. B Oikawa       serves, A wins     1-1  side out  Asahi off the block
        A 1:Tanaka 2:Asahi 3:Daichi 4:Tsukishima 5:Hinata 6:Sugawara
        B 1:Oikawa 2:Iwaizumi 3:Matsukawa 4:Hanamaki 5:Kindaichi 6:Kunimi
        line 10: libero Nishinoya would rotate to the front row, so Tsukishima comes back for him
        line 11: sub Karasuno: Yamaguchi in for Tanaka (substitution 1 of 6)
  ...
  5. B Iwaizumi     serves, A wins     3-2  side out
        A 1:Asahi 2:Daichi 3:Tsukishima 4:Hinata 5:Sugawara 6:Tanaka
        B 1:Iwaizumi 2:Matsukawa 3:Hanamaki 4:Kindaichi 5:Kunimi 6:Oikawa

No errors. Final score 3-2.
```

Change the last rally to `A ; server Asahi ; expect 3-2` and the tool answers:

```
  - line 15 (at 2-2): the log says Asahi serves this rally, but the rotation gives Iwaizumi (Seijoh)
```

Seijoh won the serve back at 2-2, so the serve is Seijoh's, and Iwaizumi has rotated to position 1.

## Worked example 2: a set with gaps, from the book

`logs/ch04_05_3on3_set1.log` is the 3 on 3's first set (ch 4 and ch 5) as the chapter text tells it, with a `fill` line wherever the text skips rallies. It starts:

```
team A Nagi's side
team B Hinata's side
A: Tsukishima Yamaguchi Nagi
B: Tanaka Kageyama Hinata          # receives first, so Kageyama stands at position 2
first A
B ; server Tsukishima ; expect 0-1 ; note Tanaka down the line
B ; server Kageyama ; expect 0-2
...
fill 6-7
A ; expect 7-7 ; note second block, "again at 6-7"
fill 7-8
fill 9-9
A ; expect 10-9 ; note third block, "at 9-9"
B ; expect 10-10 ; note Tanaka ties it
B ; server Kageyama ; expect 10-11 ; note Kageyama's ace
...
end
```

The tool tries every order of the skipped rallies and answers:

```
No order of the unknown rallies fits every check in the log.
...
  - line 29 (at 10-10): the log says Kageyama serves this rally, but the rotation gives Tanaka (Hinata's side)
```

What that means and what would fix it is in `TOOL_TEST.md`.
