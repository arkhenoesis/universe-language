"""Reader: invented lines with known answers, then (with OMNI_DIR) three printed lines worked out by hand in practice.md."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, omni as O
def line(y,d,h,m,B,By,Bz,V,AL):
    # the format statement of the page, written out word by word
    w=[f'{y:4d}',f'{d:4d}',f'{h:3d}',f'{m:3d}',' 51',' 51','   5','   5','   0','   1132','     42',' 99.99','     81',f'{B:8.2f}','    1.11','    2.22','    3.33',f'{By:8.2f}',f'{Bz:8.2f}','    0.03','    0.52',f'{V:8.1f}','  -416.2','    -8.6','    -1.7','   7.33','   70907.','  2.54','   1.69','   1.78','   9.6']+['   12.34']*6+['   777',f'{AL:6d}','    55']+['     1']*4+['   0.73','  6.0','     0.39     0.24     0.16']
    return ''.join(w)
L=[line(2030,1,0,0,5,0,-5,400,-120),   # straight south: 400*25*1 = 10000
   line(2030,1,0,5,5,0,5,400,30),      # straight north: 0, dip -30
   line(2030,1,0,10,2,-2,0,500,-7),    # 90 degrees: 500*4*(1/4) = 500
   line(2030,2,1,15,9999.99,9999.99,9999.99,400,-1),
   line(2030,2,1,20,5,3,-4,99999.9,99999)]
d=O.read(L); q=O.supply(d); print('words a line',[len(x.split()) for x in L]); print('supply',q,'AL',d['AL'],'slot',O.slot(d))
assert np.allclose(q[:3],[10000,0,500]) and np.isnan(q[3:]).all() and d['AL'][3]==-1 and np.isnan(d['AL'][4]) and list(O.slot(d))==[0,1,2,303,304]
print('invented lines: right')
x=np.nan; q=O.bridge(np.array([x,1,x,3,x,x,5,x,9,7,x])); print('bridge',q)
assert np.array_equal(q,np.array([x,1,2,3,x,x,5,7,9,7,x]),equal_nan=True)
L=[line(2030,1,0,5*i,5,0,-5,400,-100-i) for i in range(6)]; L[2]=line(2030,1,0,10,5,0,-5,99999.9,-50); L[1]=line(2030,1,0,5,5,0,-5,200,-101); L[3]=line(2030,1,0,15,5,0,-5,600,-103)
q=O.bridge(O.supply(O.read(L))); print('supply, step 2 was missing between 5000 and 15000:',q); assert np.allclose(q,[10000,5000,10000,15000,10000,10000])
print('bridge on invented lines: right')
