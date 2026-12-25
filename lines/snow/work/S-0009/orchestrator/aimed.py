"""Aimed test of K. few_control.txt showed that few_contacts.py cannot see a violation (0 found on partly poor sheets): its contacts seldom
sit on the poor piece of rim. Here 4 to 6 contacts stand around the place of LEAST rim conductance, neighbours 0.08 to 0.35 apart.
The same procedure for good sheets (sigma >= 1.02) and poor ones. Rule fixed before the run: as in few_contacts.py (3 err, waves 48, 64, 96).
The test counts only if the control finds violations. First two lines: even sheets, where the answer is known. Orchestrator."""
import numpy as np
src=open('few_contacts.py').read().split("for name,C,low,n in")[0].replace('default_rng(77)','default_rng(79)'); exec(src)
x=np.linspace(0,2*np.pi,2000,endpoint=False)
def run(name,T,s0,q,n):
    D=[rim(T,s0,.8,M,int(M*q)) for M in(48,64,96)]; k=np.sqrt(T(.8,x)); x0=x[k.argmin()]; t=np.zeros(3,int); worst=0; near=-9; big=0
    for _ in range(n):
        g=rng.uniform(.08,.35,rng.integers(3,6)); y=np.r_[0,np.cumsum(g)]; y=x0+y-y[-1]*rng.uniform(.2,.8)
        a,b,v=[second(P(y,d)) for d in D]; e=max(abs(v-a),abs(v-b)); big=max(big,e); t+=[v>3*e,v<-3*e,abs(v)<=3*e]; near=max(near,v)
        if v>3*e: worst=max(worst,v)
    print('%-22s least rim conductance %.2f: violations %3d, obey %3d, unresolved %3d; largest value %+.1e; largest violation %.1e; largest err %.1e'%(name,k.min(),*t,near,worst,big),flush=True)
for s in(1.02,.95): run('even %.2f'%s,lambda u,x,s=s:s*s+0*x,s,5,200)
for i in range(6): run('poor sheet %d'%i,sheet(2,.7),1.02,10,200)
for i in range(6): run('good sheet %d'%i,sheet(2),1.02,10,200)
