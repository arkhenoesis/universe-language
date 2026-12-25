# Mean of the crowd (1, 0.6, 0.2) in three directions, angle searched on a log scale: th = exp(-u). Expected limit 0.2/3 = 0.066667.
from mpmath import mp,mpf,cosh,sinh,acosh,cos,sin,pi,log,exp,findroot,diff
mp.dps=600
P=[(mpf(1),mpf(0)),(mpf(6)/10,2*pi/3),(mpf(2)/10,4*pi/3)]
def F(r,th,t):
    s=0
    for q,ph in P:
        s+=(acosh(cosh(t*r)*cosh(t*q)-sinh(t*r)*sinh(t*q)*cos(th-ph))/t)**2
    return s
def gold(f,a,b,n=110):
    g=(mpf(5)**.5-1)/2;c=b-g*(b-a);d=a+g*(b-a);fc,fd=f(c),f(d)
    for _ in range(n):
        if fc<fd:b,d,fd=d,c,fc;c=b-g*(b-a);fc=f(c)
        else:a,c,fc=c,d,fd;d=a+g*(b-a);fd=f(d)
    return (a+b)/2
for t in(10,50,150,500):
    best=lambda r:F(r,exp(-gold(lambda u:F(r,exp(-u),t),mpf(-1),mpf(t),60)),t)
    print(t,mp.nstr(gold(best,mpf(0),mpf(6)/10,60),6))
