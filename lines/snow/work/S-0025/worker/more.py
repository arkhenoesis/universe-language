"""S-0025, after the first run (not planned in criteria.md): how firm is it? Usage: python3 -I more.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shared import *
def sub(rows, y, C, M, T):
    k = np.concatenate([np.arange(SL[c].start, SL[c].stop) for c in rows]); return y[k], C[np.ix_(k, k)], M[k], T[np.ix_(k, k)]
print('== printed error against pure counting noise, along the motion')
for c, b in zip(ALL, BL):
    if c in DENS:
        Pm = noise_cov(c, c, DENS[c], DENS[c], DENS[c]); g = S if c in VEC else np.ones(1); print('  %-10s printed %.2f counting %.2f' % (c, np.sqrt(g@b@g), np.sqrt(g@Pm@g)))
C0, M, T = setup(0, True); C1, _, _ = setup(1, True); Ca = C0.copy()
for i, a in enumerate(ALL):                       # only the counting noise of common sources is shared; everything else in the printed errors is separate
    for b in ALL[i+1:]:
        f = f_common(a, b, 1)
        if f: K = noise_cov(a, b, f*np.sqrt(DENS[a]*DENS[b]), DENS[a], DENS[b]); Ca[SL[a], SL[b]] = K; Ca[SL[b], SL[a]] = K.T
print('  smallest eigenvalue with counting noise only: %.4f' % np.linalg.eigvalsh(Ca)[0])
print('== all seven'); run('correlation of the counting noise, scaled', Y0, C1, M, T); run('only counting noise is shared', Y0, Ca, M, T)
print('== rows without common sources, or fewer rows')
for rows in (['NVSS','CatWISE','MALS'], ['RACS-low','CatWISE','MALS'], ['NVSS','CatWISE','MALS','LoTSS-DR2'], ['RACS-low','CatWISE','MALS','LoTSS-DR2']):
    run('independent: '+' '.join(rows), *sub(rows, Y0, C0, M, T))
for rows in (VEC, ['NVSS','RACS-low','CatWISE'], [c for c in ALL if c != 'VLASS'], [c for c in ALL if c != 'MALS']):
    run('founding errors: '+' '.join(r[:5] for r in rows), *sub(rows, Y0, C0, M, T)); run('shared sources: '+' '.join(r[:5] for r in rows), *sub(rows, Y0, C1, M, T))
print('== by hand: four surveys, all with the direction held fixed (table 3, negative binomial), minus the expected value')
F = {'NVSS':(1.36,.30,.435),'RACS-low':(1.73,.285,.454),'RACS-mid':(1.15,.33,.443),'VLASS':(.55,.33,.456)}
def fixed(a, b, f):
    global VEC
    keep = VEC; VEC = []; import shared; shared.VEC = []
    r = noise_cov(a, b, f*np.sqrt(DENS[a]*DENS[b]), DENS[a], DENS[b])[0,0]/np.sqrt(noise_cov(a, a, DENS[a], DENS[a], DENS[a])[0,0]*noise_cov(b, b, DENS[b], DENS[b], DENS[b])[0,0]); VEC = keep; shared.VEC = keep; return r
n = list(F)
for i, a in enumerate(n):
    for b in n[i+1:]:
        d = F[a][0]-F[a][2]-F[b][0]+F[b][2]; sa, sb = F[a][1], F[b][1]; o = []
        for sc in (0, .5, 1): r = fixed(a, b, f_common(a, b, sc)) if sc else 0; o.append('%.2f: %.1f' % (r, d/np.sqrt(sa*sa+sb*sb-2*r*sa*sb)))
        print('  %-9s minus %-9s %+.2f   correlation: errors apart  %s' % (a, b, d, ' | '.join(o)))
