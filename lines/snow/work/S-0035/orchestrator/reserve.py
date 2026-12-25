"""Reserve pages for the planted faults: the rest of the pool that is not core, in the order of seed 37. Usage: python3 -I reserve.py REPO [FROM TO]"""
import sys, os, io, contextlib, random
R = sys.argv[1]; a, b = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 0); W = R + '/lines/snow/work/S-0035/worker/'
G = {}; sys.argv = ['draw.py', R]
with contextlib.redirect_stdout(io.StringIO()): exec(open(W + 'draw.py').read(), G)
P, n = G['P'], G['n']; used = set(open(W + 'draw_more.txt').read().split())
pool = sorted(k for k in P if k not in G['core'] and k not in G['corr'] and k not in G['rep'] and n(P[k]) >= 4 and k not in used)
order = random.Random(37).sample(pool, len(pool)); print('rest of the pool:', len(pool), '| seed 37')
for i, k in enumerate(order[:60], 1): print(i, k)
for i in range(a, b): print('\n=====', i + 1, order[i], '\n', G['body'](P[order[i]]).strip())
