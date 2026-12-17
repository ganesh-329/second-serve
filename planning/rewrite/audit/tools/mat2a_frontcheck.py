# Usage: frontcheck.py TOOL_OUTPUT PLAYER RALLY[,RALLY...] [PLAYER_START_POS if B sided out in rally 1]
# For each of the 6 possible starting slots of PLAYER (B side), list the rallies in the
# list where PLAYER would be in the back row (positions 1, 5, 6). The relative order of
# side-outs comes from the tool's timeline, so this tests every starting slot at once.
import re, sys
out, player, rallies = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(',')]
pos = {}
cur = None
for line in open(out):
    m = re.match(r'\s*(\d+)\. ', line)
    if m: cur = int(m.group(1)); continue
    m = re.match(r'\s+B (1:.*)', line)
    if m and cur is not None and cur not in pos:
        names = {n.split(':')[1]: int(n.split(':')[0]) for n in m.group(1).split()}
        pos[cur] = names[player]
# the tool prints each rally's rotation AFTER the rally; the rotation DURING rally r is the one printed after rally r-1
during = {r: pos[r-1] for r in pos if r-1 in pos}
during[1] = pos[1] if len(sys.argv) < 5 else int(sys.argv[4])
pos = during
ok_any = False
for k in range(6):
    back = [r for r in rallies if ((pos[r] - 1 + k) % 6) + 1 not in (2, 3, 4)]
    print(f"shift {k}: {player} back row at rallies {back if back else 'none'}")
    ok_any |= not back
print("SOME START FITS" if ok_any else "NO STARTING SLOT FITS")
