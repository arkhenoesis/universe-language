"""S-0030 critic, statements A and B. Only printed numbers. No data table opened."""
import numpy as np
L = lambda z: 5*np.log10(1+np.asarray(z, float))
def look(z, om=.353, w0=-.42, wa=-1.75):          # looking back in time, any unit
    g = np.linspace(0, z, 4001)
    f = 1/((1+g)*np.sqrt(om*(1+g)**3+(1-om)*(1+g)**(3*(1+w0+wa))*np.exp(-3*wa*g/(1+g))))
    return np.sum((f[1:]+f[:-1])/2*np.diff(g))
def C(kind, z): return .159*(np.array([look(x) for x in z])/look(1.) if kind == "back in time" else np.array(z))
# relative errors of the ruler: DESI DR2 as printed (combined point 0.934 split into its two parts by my guess)
rel = {.295: .0094, .510: .0123, .706: .0102, .922: .009, .934: .0070, .955: .011, 1.321: .0115, 1.484: .0249, 2.330: .0136}
SET = {"worker's four (0.295 is not in the figure)": [.295, .510, .706, .934],
       "ruler points of figure 4 below z = 1": [.510, .706, .922, .955],
       "the same up to 1.484": [.510, .706, .922, .955, 1.321, 1.484],
       "all seven of figure 4, to 2.33": [.510, .706, .922, .955, 1.321, 1.484, 2.330]}
print("A1. Share of squares in a constant: plain / weighted with ruler errors; the last column is the same share for ANY tilt (1+z)^e")
for n, z in SET.items():
    w = np.array([rel[x] for x in z])**-2.
    sh = lambda c, w: 100*(w@c)**2/w.sum()/(w@c**2)
    o = np.ones(len(z))
    print(f"  {n:44s}", " | ".join(f"{k}: {sh(C(k,z),o):.0f} / {sh(C(k,z),w):.0f}" for k in ("back in time", "even in z")), f"| any tilt: {sh(L(z),o):.0f} / {sh(L(z),w):.0f}")
print("\nA2. How far the correction moves the lamps against the ruler, in errors (ruler errors plus lamps 0.02 mag a point)")
print("    length held without error / held with 0.064 mag / free")
for n, z in SET.items():
    s2 = (5/np.log(10)*np.array([rel[x] for x in z]))**2+.02**2; J = np.ones((len(z),)*2)
    for k in ("back in time", "even in z"):
        c = C(k, z); print(f"  {n:44s} {k:13s}", " / ".join(f"{np.sqrt(c@np.linalg.solve(np.diag(s2)+t*J, c)):.1f}" for t in (0, .064**2, 1e4)))
print("\nA3. Size of the step against the held length")
for r in (.097, .115): print(f"  step {r:.3f} mag = {r/.064:.1f} errors of the held length = ruler longer by {100*(10**(r/5)-1):.1f} %: 93.9 -> {93.9*10**(r/5):.1f} Mpc")
print(f"  DESI alone, standard law, printed 101.54 +- 0.73: {5*np.log10(101.54/93.9):.3f} mag above 93.9, error {5/np.log(10)*.73/101.54:.3f} mag")
print("  Correction at the near stars, z = 0.03 to 0.08 (they are in the figure and hold the lamps' zero point):", np.round(C("back in time", [.03, .08]), 3))
print("\nB. Upper limit on light lost, z = 0.295 to 0.934 (percent). e(measured) = e(loss) + e(lamps); fainter far lamps: e(lamps) > 0")
S = {"Pantheon+": (-.061, .060), "Union3": (.006, .052), "DES-Dovekie": (.009, .043)}; R = np.log(1.934/1.295)
f = lambda q: 100*(1-np.exp(-2*q*R))
for n, (e, s) in S.items():
    row = [f(e-a+1.96*s) for a in (0, .077, .116, -.077, -.116)]; small = [f(e-a+1.96*s) for a in (.018, .027)]
    wide = [f(e+1.96*np.hypot(s, t)) for t in (.05, .1, .2)]
    print(f"  {n:12s} steady {row[0]:.1f} | fainter +0.077, +0.116: {row[1]:.1f}, {row[2]:.1f} | brighter by as much: {row[3]:.1f}, {row[4]:.1f}"
          f" | weak ageing 0.007 mag/Gyr, fainter: {small[0]:.1f}, {small[1]:.1f} | drift unknown, 0 +- 0.05, 0.1, 0.2: " + ", ".join(f"{x:.0f}" for x in wide))
print("\nA4. The step at the figure's own ruler points below z = 1")
for k in ("back in time", "even in z"):
    c = C(k, [.510, .706, .922, .955]); m = c.mean(); print(f"  {k:13s} mean {m:.3f} mag = {m/.064:.1f} errors of the held length = ruler longer by {100*(10**(m/5)-1):.1f} %")
