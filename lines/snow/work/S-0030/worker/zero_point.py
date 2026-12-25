"""S-0030, second killing step. Printed fits stand in for the data; no measured table is opened.
Son and others 2025, figure 4: "after the correction the lamps match the ruler". There the ruler's
scale is held at r_d h = 93.9 +- 2.8 (their number). Question: how much of the better match is a
constant step, which a free zero point would swallow, and how much is shape?
"""
import numpy as np
Z = np.array([0.295, 0.510, 0.706, 0.934]); X = np.log10(1+Z)
def mu(z, om, w0, wa):
    g = np.linspace(0, z, 4001)
    E = np.sqrt(om*(1+g)**3+(1-om)*(1+g)**(3*(1+w0+wa))*np.exp(-3*wa*g/(1+g)))
    return 5*np.log10((1+z)*np.sum((1/E[1:]+1/E[:-1])/2*np.diff(g)))
M = lambda p: np.array([mu(z, *p) for z in Z])
ruler = {"ruler, BAO+CMB, changing dark energy": (0.353, -0.42, -1.75), "ruler alone, standard law": (0.297, -1, 0)}
lamps = {"DES5Y, standard law (0.352)": (0.352, -1, 0), "DES5Y, their w0wa fit": (0.376, -0.820, -1.771),
         "Pantheon+, their w0wa fit": (0.319, -0.923, -0.634)}
# size of the correction at the four redshifts: two shapes, 0.159 mag at z=1
def look(z, om=0.353, w0=-0.42, wa=-1.75):
    g = np.linspace(0, z, 4001)
    E = np.sqrt(om*(1+g)**3+(1-om)*(1+g)**(3*(1+w0+wa))*np.exp(-3*wa*g/(1+g)))
    f = 1/((1+g)*E); return np.sum((f[1:]+f[:-1])/2*np.diff(g))
shapes = {"like looking back in time": 0.159*np.array([look(z) for z in Z])/look(1.0), "evenly with z": 0.159*Z}
print("A. The correction itself, magnitudes at z =", Z)
for n, c in shapes.items():
    print(f"{n:26s}", np.round(c, 3), f"mean {c.mean():.3f}, rest {c.std():.3f}, share of squares in the constant {100*c.mean()**2/np.mean(c**2):.0f} %")
print(f"Printed error of the fixed scale, 2.8/93.9, in magnitudes: {5*np.log10(1+2.8/93.9):.3f}")
print("\nB. Lamps minus ruler (magnitudes): constant step / tilt e of the rest")
sp = lambda d: (d.mean(), np.polyfit(5*X, d, 1)[0])
for rn, r in ruler.items():
    for ln, l in lamps.items():
        d = M(l)-M(r); s = f"{rn:38s} {ln:28s} before {sp(d)[0]:+.3f} / {sp(d)[1]:+.3f}"
        for c in shapes.values(): s += f" | after {sp(d-c)[0]:+.3f} / {sp(d-c)[1]:+.3f}"
        print(s)
print("\nC. Error of the tilt e, invented lamps of error s_l at each ruler step, ruler errors 0.9, 1.2, 1.0, 0.7 %")
print("   (sizes from memory; steps 1.32 and 1.48 with 1.2 and 1.5 % and twice the lamp error)")
def err(z, rel, sl):
    s = np.hypot(5/np.log(10)*np.array(rel), sl); A = np.c_[np.ones(len(z)), 5*np.log10(1+np.array(z))]
    return np.sqrt(np.linalg.inv(A.T@(A/s[:, None]**2))[1, 1])
for sl in (0.0, 0.01, 0.02, 0.03):
    a = err(Z, [.009, .012, .010, .007], [sl]*4)
    b = err([*Z, 1.321, 1.484], [.009, .012, .010, .007, .012, .015], [sl]*4+[2*sl]*2)
    c = err(Z, [.009/1.4, .012/1.4, .010/1.4, .007/1.4], [sl]*4)
    print(f"lamp error {sl:.2f} mag: four steps {a:.3f}, six steps {b:.3f}, four steps with ruler errors 1.4 times smaller {c:.3f}")
