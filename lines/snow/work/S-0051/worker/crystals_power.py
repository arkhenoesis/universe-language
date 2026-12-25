"""How many crystals would the second idea need? Printed CSD totals of 1 Jan 2026 only (P41 1249, P43 1169, P3121 1234, P3221 1005)."""
from math import sqrt
from scipy.stats import norm
a, b, c, d = 1249, 1169, 1234, 1005; tot = a+b+c+d
for n, k, l in ((a, a+b, "P41 of P41+P43"), (c, c+d, "P3121 of P3121+P3221"), (a+c, tot, "both")): print("%-24s %.1f%% of %d, %.1f errors from half" % (l, 100*n/k, k, (n/k-.5)*2*sqrt(k)))
cod = tot*0.535/1.4                      # COD has about 535,000 entries; CSD taken as 1.4 million (from memory)
for q, l in ((1, "all"), (.3, "molecule without a hand (guess 30%)"), (.15, "and hand really measured (guess half)")):
    n = cod*q; print("COD, both pairs, %-40s about %4.0f; power for 55.1%% against 50%%: %.2f, for 53.3%%: %.2f" % (l, n, *(norm.sf(1.96-2*sqrt(n)*x) for x in (.051, .033))))
