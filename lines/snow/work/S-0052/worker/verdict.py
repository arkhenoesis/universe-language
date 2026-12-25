"""Counts for the verdict, from out_judge_sonotaco.txt (true meteors, open pairs as two / as one). Groups 7, 8: all pairs open."""
import re
t = {}
for b in open('out_judge_sonotaco.txt').read().split('### group ')[1:]:
    t[int(b.split()[0])] = tuple(map(int, re.search(r'true meteors: (\d+) .*?, (\d+) ', b).groups()))
t[7] = t[8] = (4, 1)
late, struck = {4, 10, 12}, {14, 16}
for name, S in (('13 found by the rule', set(t)-late-struck), ('16 with the three "8.000 s" rows', set(t)-struck)):
    for i, w in enumerate(('open pairs count as two', 'open pairs count as one')):
        low = sorted(k for k in S if t[k][i] < 4); print(f'{name}, {w}: {len(low)} of {len(S)} below four {low}; third = {len(S)/3:.1f}')
print({k: t[k] for k in sorted(t)})
