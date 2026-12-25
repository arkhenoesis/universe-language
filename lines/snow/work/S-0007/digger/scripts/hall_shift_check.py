"""Shift: does adding a constant c to rho_xy change the averaged van der Pauw value? Corner squares 3/8, a = 1. (Exact answer: no.)"""
import numpy as np, hall_counterexample as hc
from hall_quadrants import pat, A
for c in (0., 1., 2.): print('c = %.0f  rho_xy between %.0f and %.0f   v on grids 32, 64, 128: ' % (c, c-1, c+1), ' '.join('%.5f' % A(pat(3)+c, n) for n in (32, 64, 128)), flush=True)
