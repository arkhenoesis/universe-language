"""Steps 3 and 4 for the groups of SonotaCo. usage: judge.py DATAFOLDER"""
import sys, numpy as np
from itertools import combinations
from datetime import date, timedelta
from groups import *
from geo import *
D = sys.argv[1]
ROWS = {1:[9705,9707,9708,9709],2:[11101,11102,11103,11104],3:[15783,15784,15785,15787],4:[25140,25141,25142,25143,25144],5:[25905,25906,25907,25908],6:[26066,26067,26068,26069,26070],
 9:list(range(22475,22482)),10:[6229,6230,6231,6232],11:list(range(9213,9218)),12:[14705,14706,14707,14708],13:list(range(26180,26186)),14:[862,863,864,865],15:[20846,20847,20848,20849],16:[25847,25848,25850,25851],17:[43449,43450,43451,43452],18:[43908,43909,43910,43911]}
def groups_of(n, one):
    p = list(range(n))
    def f(x):
        while p[x] != x: x = p[x]
        return x
    for a, b in one: p[f(a)] = f(b)
    return len({f(x) for x in range(n)})
def judge(d, dt): return 'one' if d < 5 and abs(dt) < 2 else 'two' if d > 20 else 'open'
if __name__ == '__main__':
    for k, r in ROWS.items():
        y = G[k][7]; s = np.load(f'{D}/S{y}.npz'); w = date(y,1,1).toordinal()-date(1858,11,17).toordinal()-1
        T = {q: s['q_'+q][r] for q in ('lon1','lat1','h1','lon2','lat2','h2','dur')}; T['t'] = (s['q_mjd'][r]-w)*86400
        o = date(y,1,1)+timedelta(days=int(T['t'][0]//86400)-1); print(f'\n### group {k} {G[k][6]} {o} | n {len(r)}')
        for i in range(len(r)):
            c = T['t'][i] % 86400; j = r[i]
            print(f'  {i+1} SonotaCo row {j+1} {int(c//3600):02d}:{int(c%3600//60):02d}:{c%60:05.2f} dur {T["dur"][i]:.2f} begin {T["lat1"][i]:.3f} {T["lon1"][i]:.3f} {T["h1"][i]:.1f} km end {T["lat2"][i]:.3f} {T["lon2"][i]:.3f} {T["h2"][i]:.1f} km vg {s["vg"][j]:.1f}+-{s["evg"][j]:.1f} RA {s["ra"][j]:.1f}+-{s["era"][j]:.1f} mag {s["mag"][j]:.1f} cams {s["q_ncam"][j]:.0f}/{s["q_ncamo"][j]:.0f} Er {s["q_er"][j]:.2f} {s["q_shower"][j]}')
        one, op = [], []
        for a, b in combinations(range(len(r)), 2):
            c = {q: float(v) for q, v in compare({q: v[a] for q, v in T.items()}, {q: v[b] for q, v in T.items()}).items()}
            v = judge(c['d'], c['dt']); (one if v == 'one' else op if v == 'open' else []).append((a, b))
            print(f'     {a+1}-{b+1}: {c["d"]:7.1f} km at {c["h"]:.0f} km height (common {c["common"]:.0f}); dt {c["dt"]:+.2f} s, at that height {c["dth"]:+.2f} s; begins {c["dbeg"]:.1f} ends {c["dend"]:.1f} km; tracks {c["ang"]:.1f} deg -> {v}')
        n = len(r); print(f'  => true meteors: {groups_of(n, one)} (open counted as two), {groups_of(n, one+op)} (open counted as one); pairs one {len(one)} open {len(op)} two {n*(n-1)//2-len(one)-len(op)}')
