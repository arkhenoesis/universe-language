"""Even sheet, contacts anywhere inside or on the rim. Checks of the proof in inner_contacts.md. 40 digits. Orchestrator."""
from mpmath import mp,mpf,mpc,matrix,eigsy,acosh,sinh,sqrt,pi,rand,expj
import mpmath as m
mp.dps=40; m.mp.dps=40
import random; random.seed(82); worst=-1; gap=0
for t in range(300):
    n=random.randint(4,10); r=[random.choice([random.random()**.5,.999,1-10**random.uniform(-6,-1)]) for _ in range(n)]
    z=[mpc(a,0)*expj(random.uniform(0,6.283)) for a in r]
    P=matrix(n,n)
    for i in range(n):
        for j in range(n):
            if i!=j:
                P[i,j]=abs(z[i]-z[j])*abs(1-z[i]*z[j].conjugate())/((1-abs(z[i])**2)*(1-abs(z[j])**2))
                ch=1+2*abs(z[i]-z[j])**2/((1-abs(z[i])**2)*(1-abs(z[j])**2)); gap=max(gap,abs(P[i,j]/(sinh(acosh(ch))/2)-1))
    e=sorted(eigsy(P,eigvals_only=True)); worst=max(worst,e[-2]/e[-1])
print('300 tables, 4 to 10 contacts: P against sinh(distance)/2, largest relative gap %s; largest second/first eigenvalue %s'%(m.nstr(gap,3),m.nstr(worst,3)))
