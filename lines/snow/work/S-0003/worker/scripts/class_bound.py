"""Lower bound of section 3 for unequal units: smallest d allowed by the four conditions (grid, d by bisection)."""
import numpy as np
al, be, r = np.meshgrid(np.geomspace(.002, 3, 260), np.geomspace(.002, 3, 260), np.linspace(0, 1, 401), indexing='ij'); s = 1-r; h = al+be; W = r/al+s/be
d = np.maximum.reduce([h/(1+h), (1+s*al+r*be)/(2+h), W*h/(1+h+h*W), s/(1+r/al), r/(1+s/be)]); i = np.unravel_index(d.argmin(), d.shape)
print('any units: d >=', d.min().round(4), 'at a, b, r =', (1/al[i]).round(2), (1/be[i]).round(2), r[i].round(3)); e = d[np.arange(260), np.arange(260)]; print('equal units: d >=', e.min().round(4))
