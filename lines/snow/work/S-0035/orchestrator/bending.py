"""Own check: along-scan light bending at solar aspect 45 degrees, from vectors. In general relativity the bending seen at distance d from the Sun is (2GM/(c^2 d)) cot(chi/2), away from it."""
import numpy as np
xi = np.radians(45); r = np.tan(xi / 2); s = np.array([0, 0, 1.]); z = np.array([np.sin(xi), 0, np.cos(xi)])
e1 = np.array([np.cos(xi), 0, -np.sin(xi)]); e2 = np.cross(z, e1)
for th in (0.3, 1.0, 2.0):
    n = -e1*np.cos(th) - e2*np.sin(th); t = e1*np.sin(th) - e2*np.cos(th); c = n @ s; chi = np.arccos(c)
    a = 2/np.tan(chi/2)*(((n*c - s)/np.sin(chi)) @ t); S = sum(r**p*np.sin(p*th) for p in range(1, 200))
    print("angle %.1f: signal %.6f GM/(c^2 d), sum of r^p sin(p angle) %.6f, ratio %.6f (the page prints 2)" % (th, a, S, a/S))
