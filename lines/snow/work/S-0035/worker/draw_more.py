"""S-0035, step 2: 40 pages that are not core, same filter as draw.py, seed 36. Names only. Usage: python3 -I draw_more.py REPO"""
import sys, os, io, contextlib, random
R = sys.argv[1]; G = {}; sys.argv = ['draw.py', R]
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'draw.py')).read(), G)
P, n = G['P'], G['n']; pool = sorted(k for k in P if k not in G['core'] and k not in G['corr'] and k not in G['rep'] and n(P[k]) >= 4)
print('not core, same filter:', len(pool), '| seed 36, first 40')
print(*random.Random(36).sample(pool, 40), sep='\n')
