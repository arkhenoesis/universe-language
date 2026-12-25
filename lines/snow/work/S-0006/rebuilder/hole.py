"""Positive control: even sheet WITH a hole (outside the statement); the bounds need not hold, m = M = 1 there."""
import numpy as np
from sheet import *
for b in (.05,.15,.25,.45):
    P,T=rect(20,20,keep=lambda x,y: not(abs(x-.5)<b and abs(y-.5)<b)); c=[node(P,0,0),node(P,1,0),node(P,1,1),node(P,0,1)]
    m=Mesh(*grade(P,T,c+[node(P,.5+i*b,.5+j*b) for i in (-1,1) for j in (-1,1)],.1,.35),c); r=[]
    for l in (0,1): r.append(vfrom(*m.R(m.fields(np.ones(len(T)))[0]))); m=Mesh(*red(m.P,m.T,m.par),c)
    print('square hole of side %.1f: v = %.7f %.7f (two mesh levels)'%(2*b,*r))
