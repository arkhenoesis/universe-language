"""S-0035, five trial pages. Every number typed from the page. Usage: python3 -I trial.py"""
from math import comb, sqrt, erfc, exp
S = lambda lo, hi, c, t: print(f'  {t}: allowed {lo:.4g} to {hi:.4g}, calculated {c:.4g} ->', 'fits' if lo <= c <= hi else 'DOES NOT FIT', '|', 'sharp' if not lo <= 2*c <= hi and not lo <= c/2 <= hi else 'blunt')
print('1 clm-uhpjbew9'); [print(f'  w {w}: D = w - 1/2 = {w-.5:.2f}; border eta_c^2 = 1/2 + D = {.5+w-.5:.2f} = w') for w in (.5, .6, .75, .9, 1)]
print('2 clm-dxap27tk'); S(16.5, 17.5, 1500/88, '17 percent = 15/88'); S(4.5, 5.5, 500/98, '5 percent = 5/98')
a, n, b, m = 15, 88, 5, 98; K = a + b; T = n + m
P = {x: comb(n, x)*comb(m, K-x)/comb(T, K) for x in range(K+1)}
one = sum(P[x] for x in P if x >= a); two = sum(p for p in P.values() if p <= P[a]*(1+1e-9))
p = K/T; d = a/n - b/m; z = d/sqrt(p*(1-p)*(1/n+1/m)); zc = (d-.5*(1/n+1/m))/sqrt(p*(1-p)*(1/n+1/m))
for t, v in (('Fisher, two sides', two), ('Fisher, one side', one), ('normal, two sides', erfc(z/sqrt(2))), ('normal, corrected, two sides', erfc(zc/sqrt(2))), ('normal, one side', erfc(z/sqrt(2))/2)): S(.0075, .0085, v, 'p = 0.008, ' + t)
print('3 clm-983pdy2n: no formula and no errors on the page -> not testable. Beside the rule: if the shift goes like a^2 x memory,')
print('  0.18^2 x 300 =', round(.18**2*300, 2), '| 0.55^2 x 30 =', round(.55**2*30, 2), '| at 3 s a =', round(sqrt(.18**2*300/3), 2), '(above 1: no limit)')
print('4 clm-zatqhs3w'); q = 10**.5
S(2.45e-4, 2.55e-4, 7.8e-4/q, '2.5e-4 = 7.8e-4 less 0.5 dex'); S(2.45e-3, 2.55e-3, 7.8e-4*q, '2.5e-3 = 7.8e-4 plus 0.5 dex'); S(1.95e-4, 2.05e-4, 6.2e-5*q, '2.0e-4 = 6.2e-5 plus 0.5 dex')
S(4.75/1.25, 4.85/1.15, 1/(1-3/4), 'f2/fs = (1-0)/(1-3/4), couplings 0 and 3/4')
S(0, 1.1e-3, 7.8e-4, 'title: below about 1e-3'); S(4.75e-5, 9, 6.2e-5, 'bound for every range not below the one for long ranges')
print('  beside the rule (Cassini gamma - 1 = 2.1 +- 2.3 e-5, from memory, not on the page): fs = (z x 2.3 - 2.1)/2 e-5 =', {z: round((z*2.3-2.1)/2, 2) for z in (1.645, 1.96, 2)}, 'page: 1.2')
print('5 clm-vfgqq3y5'); [print(f'  r {r}: lower {1-2**(-(r+1)/2):.3f} upper {2**(r/2):.3f}', 'ok' if 1-2**(-(r+1)/2) <= 2**(r/2) else 'CROSS') for r in (-4, -2, -1, 0, 1, 2, 4)]
print('  r = 0 at k = (N - S)/2: half of the known N - S. With k or 4k instead of 2k: all, or a quarter -> sharp')
