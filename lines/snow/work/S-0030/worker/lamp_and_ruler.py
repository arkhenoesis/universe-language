"""S-0030, killing step. No measured table is opened.
Used: our printed tilts e (clm-3sq9h8sr); Son and others 2025: 0.030 +- 0.004 mag/Gyr,
median age of the exploding stars falls by 5.3 Gyr between z=0 and z=1.
Question: how large a false tilt e would ageing lamps make between z=0.295 and 0.934?
Sign: far lamps younger -> fainter -> look too far -> e > 0.
"""
import numpy as np
trap = np.trapezoid if hasattr(np, "trapezoid") else np.trapz
Z = np.array([0.295, 0.510, 0.706, 0.934]); X = np.log10(1 + Z)
SETS = {"Pantheon+": (-0.061, 0.060), "Union3": (0.006, 0.052), "DES-Dovekie": (0.009, 0.043)}
SLOPE, DSLOPE = 0.030, 0.004

def cosmic_time(om, w0, wa, h=0.68):
    a = np.linspace(1e-4, 1, 60001)
    ode = 1 - om
    E = np.sqrt(om*a**-3 + ode*a**(-3*(1+w0+wa))*np.exp(-3*wa*(1-a)))
    f = 1/(a*E); t = np.concatenate([[0], np.cumsum((f[1:]+f[:-1])/2*np.diff(a))])*9.778/h
    return a, t

def sfr(z):                      # Madau and Dickinson 2014, from memory
    return (1+z)**2.7/(1+((1+z)/2.9)**5.6)

def median_age(z, a, t, tp, beta):
    t0 = np.interp(1/(1+z), a, t)
    age = np.linspace(tp, t0-1e-3, 20000)
    ab = np.interp(t0-age, t, a)
    w = sfr(1/ab-1)*age**beta
    c = np.concatenate([[0], np.cumsum((w[1:]+w[:-1])/2*np.diff(age))]); c /= c[-1]
    return np.interp(0.5, c, age), trap(w*age, age)/trap(w, age)

def tilt(dm):                    # equal weights, zero point free: dm = 5 e log10(1+z) + const
    return np.polyfit(5*X, dm, 1)[0]

print("A. False tilt if the ageing is true and no light is lost")
print("world, delay law                         | age drop z=0->1 | dm 0.295->0.934 | false e")
res = {}
for wn, w in {"BAO+CMB world": (0.353, -0.42, -1.75), "standard world": (0.31, -1, 0)}.items():
    a, t = cosmic_time(*w)
    for dn, (tp, b, kind) in {"start 0.3 Gyr, median": (0.3, -1, 0), "start 0.3 Gyr, mean": (0.3, -1, 1),
                              "start 0.04 Gyr, mean": (0.04, -1.13, 1)}.items():
        A = lambda z: median_age(z, a, t, tp, b)[kind]
        drop = A(0)-A(1.0); dm = np.array([(A(0)-A(z))*SLOPE for z in Z])
        res[wn, dn] = (drop, dm)
        print(f"{wn:15s} {dn:24s} | {drop:5.2f} Gyr | {dm[-1]-dm[0]:.3f} mag | {tilt(dm):+.3f}")
print("The same shapes, stretched so that the drop is the printed 5.3 Gyr:")
vals = []
for k, (drop, dm) in res.items():
    e = tilt(dm*5.3/drop); vals.append(e); print(f"{k[0]:15s} {k[1]:24s} | {e:+.3f}")
a, t = cosmic_time(0.353, -0.42, -1.75)
lb = t[-1]-np.interp(1/(1+Z), a, t); L1 = t[-1]-np.interp(0.5, a, t)
v = tilt(5.3*lb/L1*SLOPE); vals.append(v); print(f"age falls like looking back in time      | {v:+.3f}")
v = tilt(5.3*Z*SLOPE); vals.append(v); print(f"age falls evenly with z                  | {v:+.3f}")
lo, hi = min(vals), max(vals)

print("\nB. Distance of our printed tilts from no ageing (0) and from the printed ageing, in errors")
for n, (e, s) in SETS.items():
    out = [(p-e)/np.hypot(s, p*DSLOPE/SLOPE) for p in (lo, hi)]
    print(f"{n:12s} e={e:+.3f} +- {s:.3f} | from 0: {e/s:+.1f} | from ageing: {out[0]:.1f} to {out[1]:.1f}"
          f" | after their correction e = {e-lo:+.3f} to {e-hi:+.3f}")

print("\nC. Share of light lost between 0.295 and 0.934 (95 percent, one-sided steps as on the page: e+1.96s)")
r = np.log((1+Z[-1])/(1+Z[0]))
for n, (e, s) in SETS.items():
    f = lambda q: 100*(1-np.exp(-2*q*r))
    print(f"{n:12s} no ageing: at most {f(e+1.96*s):4.1f} % | far lamps fainter by ageing: {f(e-lo+1.96*s):5.1f} %"
          f" | far lamps brighter by as much: {f(e+lo+1.96*s):4.1f} %")

print("\nD. Can both sides win? Chance that a set lies 2 errors from the wrong side, at the middle prediction")
from math import erf, sqrt
Phi = lambda x: .5*(1+erf(x/sqrt(2)))
p = (lo+hi)/2
for s in (0.060, 0.052, 0.043, 0.030, 0.020):
    print(f"error {s:.3f}: gap {p/s:.1f} errors, right in {100*Phi(p/s-2):.0f} percent of worlds")
