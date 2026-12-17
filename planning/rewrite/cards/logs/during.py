# Usage: python3 -I during.py LOG
# Runs rotation.py on LOG and prints, for every rally, both teams' rotation DURING the rally
# (rotation.py prints each rotation after the rally) with the front row (positions 2, 3, 4)
# marked, so a rally note that names a front-row or back-row player can be checked by eye.
import re, subprocess, sys
log = sys.argv[1]
tool = 'planning/research/volleyball_2012/rotation.py'
out = subprocess.run([sys.executable, '-I', tool, log], capture_output=True, text=True).stdout
start = {}
for line in open(log, encoding='utf-8'):
    m = re.match(r'\s*([AB]):\s+(.*?)\s*(#.*)?$', line)
    if m and not start.get(m.group(1)):
        start[m.group(1)] = m.group(2).split()
cur = {'A': start.get('A'), 'B': start.get('B')}
rally = None
for line in out.splitlines():
    m = re.match(r'\s*(\d+)\. ([AB]) (\S+)\s+serves, ([AB]) wins\s+(\d+-\d+)(.*)', line)
    if m:
        rally = m.groups()
        fa = ' '.join(cur['A'][1:4]) if cur['A'] else '?'
        fb = ' '.join(cur['B'][1:4]) if cur['B'] else '?'
        print(f"{rally[0]:>3}. {rally[2]:<11} serves, {rally[3]} wins {rally[4]:>6} | A front: {fa:<32} | B front: {fb:<32} |{rally[5]}")
        continue
    m = re.match(r'\s+([AB]) 1:(.*)', line)
    if m and rally:
        cur[m.group(1)] = [p.split(':')[-1] for p in ('1:' + m.group(2)).split()]
    if line.startswith(('No error', 'No order', '  - line')) or 'order(s)' in line or line.startswith('Final'):
        print(line)
