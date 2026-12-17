# Step 2: Arc 4 power system and brief, matched to CORE (Dec 17)

Source of truth: CORE (Ganesh, Dec 14) and the bible's "Arc 4 outline" (it wins over the Arc 4 reports). Book chapters were not changed.

## planning/arc4/05_power_system.md (rewritten)

Kept:
- Section structure (short version, record, rules, per-opponent plans, blockers, map, stamina, road to control, labels, who notices, growth markers, use log, pitfalls, bible-edit status).
- The dated banners (Dec 12, Dec 4, Nov 22 and Dec 10). A new first banner says the file follows CORE (Dec 14) as of Dec 17.
- Training measurements, reach and jump numbers (324, 326, 327, 329, 330 on the garage wall), the knee rules and the knee date (Wed Sep 26), weight-room numbers, Tanaka's pointing drill (6/10), the jump float's practice numbers.

Rewritten to CORE:
- Where the eye comes from (the ball to the face and the memories in ch 1; mystical; Satoshi never had it).
- What it costs (stamina and mental pressure; it can't be held for a full match; used on rallies that matter).
- When it comes (probability event before nationals, ch 51 Akaashi at 7-8 asked and nothing came; active control only at nationals).
- The record table renumbered to today's chapters. Ch 39 and ch 51 rows checked against arc3.md on Dec 17; the other rows were not rechecked.
- The map: no images (no board, dots or paused screen). It is knowledge, "known without looking", and he can't hold it while the eye fires (bible "Meta Vision").
- The final and the prelims follow the bible's minutes: Kakugawa has no Sho on court; the "1 more" is at Seijoh set 3; final set 3 is 21-25.
- Height *189. Oct.* on Mon Oct 1 (bible calendar), replacing *189. Nov.*

Removed:
- Status cards, stat letters (Power C to B, Serve C to B and the rest), named stages and levels, the eye's lead times in seconds, "on command".

## planning/arc4/BRIEF.md (audit-flagged lines only)

- The status card line (old line 46) is now a plain "where his body and game stand" line.
- "Full awakening" replaced with the CORE wording: sometimes it doesn't come before nationals; active control starts at nationals (Arc 5).
- Map line now uses the bible's wording for the prelims.
- Old chapter numbers updated (arc ranges 1-19, 20-36, 37-52; Oikawa ch 32; Observation Haki ch 52). The "Old chapter numbers" banner was replaced with a dated note.
- Line 65 ("Use digits for numbers") was not flagged by the audit and was left alone; it is in the Step 7 list.

## Other Arc 4 reports (live uses only)

01_canon, 02_ace_science, 03_tactics, 04_opponents, 06_soul, 07_training, 08_continuity, 09_divergence and 10_structure: every live status card, stat letter (Power, Serve, Jump, Block, Reception with a letter), "Field map" level, "awakening" and "clean reads" line was rewritten in plain words. "Field map" became "the full map" (the bible's own term). In 10_structure the "Card" column became "Growth marker (no cards)". 08_continuity's *188. Aug.* became *188. Jul.* to match the bible and arc3. 04_opponents' early-November final note is marked as superseded by the bible's Oct 27 final.

## Grep result (Dec 17)

`git grep -n -i "status card\|Lv[0-9]\|awakening\|Conditioned\|Field map\|clean reads" planning/arc4`, with "> **" banner lines left out, finds only:
- notes that say the cards are retired (05:361, 07:322, 08:175, 08:186, 08:306, 10:506, BRIEF:56);
- source lists that name the bible's old "Status card plan" section as retired (06:11, 10:15, BRIEF:36);
- BRIEF:5, the CORE banner listing what it overrides.

A second check for stat letters (`(Power|Serve|Jump|Block|Reception) [A-F]`) finds none.
