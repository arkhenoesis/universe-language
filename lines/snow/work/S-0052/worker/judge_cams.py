"""Groups 7 and 8 (CAMS, 2014): no places to be had. Plan: 'one' needs heights, times, speeds and zenith distance to agree
within the errors; 'two' needs begin AND end heights that differ by more than 10 km; else open. usage: judge_cams.py DATAFOLDER"""
import sys, csv, numpy as np
from itertools import combinations
R = list(csv.reader(open(sys.argv[1]+'/mdc/C2014.csv'), delimiter=';')); h = {k: i for i, k in enumerate(R[0])}
for k, rows in ((7, range(12509, 12513)), (8, range(13591, 13595))):
    r = [R[j+1] for j in rows]; g = lambda x, q: float(x[h[q]] or 'nan'); print(f'### group {k}')
    for i, x in enumerate(r):
        s = (g(x,'Dayy')%1)*86400; print(f'  {i+1} CAMS entry {x[0]} {x[h["Ano"]]} {x[h["Yr"]]}-{x[h["Mn"]]}-{int(g(x,"Dayy"))} {int(s//3600):02d}:{int(s%3600//60):02d}:{s%60:05.2f} HB {g(x,"HB")}+-{g(x,"delta_HB")} HE {g(x,"HE")}+-{g(x,"delta_HE")} brightest at {g(x,"HM")} Vi {g(x,"Vi")}+-{g(x,"delta_Vi")} vg {g(x,"Vg")}+-{g(x,"delta_Vg")} RA {g(x,"RA")}+-{g(x,"delta_RA")} Dec {g(x,"DECL")}+-{g(x,"delta_DECL")} dur {g(x,"dur")} mag {g(x,"mv")} cZ {x[h["cZ"]] or "empty"}')
    for a, b in combinations(range(len(r)), 2):
        A, B = r[a], r[b]; d = lambda q: g(B,q)-g(A,q); e = lambda q: np.hypot(g(A,'delta_'+q), g(B,'delta_'+q)); dt = d('Dayy')*86400
        v = 'two' if abs(d('HB')) > 10 and abs(d('HE')) > 10 else 'open'
        print(f'     {a+1}-{b+1}: dt {dt:+.2f} s, begin {d("HB"):+.1f} km ({abs(d("HB"))/e("HB"):.0f} sigma), end {d("HE"):+.1f} km ({abs(d("HE"))/e("HE"):.0f} sigma), speed {d("Vi"):+.2f} ({abs(d("Vi"))/e("Vi"):.1f} sigma) -> {v}')
