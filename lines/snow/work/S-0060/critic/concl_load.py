"""S-0060, attack on the conclusion: own reader. Args: rdb folder, list, out file (npz, outside the repository).
Keeps: flow (mean before median), every turbidity series apart, temperature there or not, codes."""
import sys, os, numpy as np, datetime as T
from multiprocessing import Pool
D0 = T.date(1990, 1, 1).toordinal(); N = T.date(2025, 9, 30).toordinal() - D0 + 1
def one(a):
    f, b = a; q = np.full(N, np.nan, 'f4'); q2 = q.copy(); e = np.zeros(N, bool); w = np.zeros(N, bool); c = np.zeros(N, bool); ser = {}; txt = np.zeros(N, bool); H = []
    for l in open(f):
        if l[0] == '#': continue
        p = l.rstrip('\n').split('\t')
        if p[0] == 'agency_cd': H = [(j, *h.split('_')) for j, h in enumerate(p) if j > 2 and not h.endswith('_cd')]; continue
        if p[0] != 'USGS': continue
        i = T.date.fromisoformat(p[2]).toordinal() - D0
        if not 0 <= i < N: continue
        for j, ts, par, st in H:
            if j >= len(p) or p[j] == '': continue
            try: v = float(p[j])
            except ValueError:
                if par == '63680': txt[i] = True
                continue
            if v <= -999990: continue
            cd = p[j + 1] if j + 1 < len(p) else ''
            if par == '00060':
                if st == '00003': q[i] = v
                else: q2[i] = v
                e[i] |= 'e' in cd
            elif par == '00010': w[i] = True
            else: ser.setdefault((ts, st), np.full(N, np.nan, 'f4'))[i] = v; c[i] |= '>' in cd
    q = np.where(np.isnan(q), q2, q); k = sorted(ser, key=lambda x: (x[1], x[0]))
    return os.path.basename(f)[:-4], b, q, e, w, c, txt, np.array([ser[x] for x in k], 'f4').reshape(len(k), N), [x[1] for x in k]
if __name__ == '__main__':
    bas = {l.split()[0]: l.split()[2][:4] for l in open(sys.argv[2])}
    fs = [(f"{sys.argv[1]}/{f}", bas[f[:-4]]) for f in sorted(os.listdir(sys.argv[1])) if f.endswith('.rdb')]
    with Pool(4) as p: R = p.map(one, fs, chunksize=4)
    o = dict(ids=np.array([r[0] for r in R]), bas=np.array([r[1] for r in R])); [o.update({f"{n}{i}": r[j]}) for i, r in enumerate(R) for n, j in zip("qewcxTk", range(2, 9))]
    np.savez(sys.argv[3], **o); print("read", len(R), "series of turbidity", sum(len(r[8]) for r in R), "stations with more than one", sum(len(r[8]) > 1 for r in R))
