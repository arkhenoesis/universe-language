# part C: the three pointwise inequalities for u in [-1,1], v = sqrt(2-u^2)
import numpy as np
t=(2/3)**.5; u=np.linspace(-1,1,2000001); v=np.sqrt(2-u*u); s6=6**.5
R=2*t*(s6-abs(u)-v)-t*t; g=np.sign(u)*np.maximum(1-np.sqrt(R),0); g1=1-(10/3-4*t)**.5; dl=t/2+g1**2/(2*t)
print('min R',R.min(),' g(1)',g1,' delta',dl,' 6 delta',6*dl,' sqrt6-delta',s6-dl)
print('plus ',(s6-(t/2+(1-g)**2/(2*t)+u+v)).min(),' minus',(s6-(t/2+(1+g)**2/(2*t)-u+v)).min(),' fail',(dl-(t/2+g**2/(2*t))).min())
