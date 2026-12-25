"""The control of few_contacts.py. It was planned there, but the time limit (590 s) ended that run before it. Same rule, new seed (78).
Sheets whose conductance goes down to 0.8 at the rim and elsewhere: K is expected to fail for close contacts on a poor piece of rim. Orchestrator."""
import re,numpy as np
src=open('few_contacts.py').read().split("for name,C,low,n in")[0].replace('default_rng(77)','default_rng(78)'); exec(src)
tot=np.zeros(3,int); worst=0; big=0
for s in range(4):
    T=sheet(2,.8); D=[rim(T,1.02,.8,M,int(M*10)) for M in(48,64,96)]; x=np.linspace(0,2*np.pi,2000); t=np.zeros(3,int)
    for _ in range(400):
        y=contacts(rng.integers(5,9)); a,b,v=[second(P(y,d)) for d in D]; e=max(abs(v-a),abs(v-b)); big=max(big,e); t+=[v>3*e,v<-3*e,abs(v)<=3*e]
        if v>3*e: worst=max(worst,v)
    print('poor sheet %d, least rim conductance %.2f: violations %d, obey %d, unresolved %d'%(s,np.sqrt(T(.8,x)).min(),*t),flush=True); tot+=t
print('control, all: violations %d, obey %d, unresolved %d; largest violation %.1e; largest err %.1e'%(*tot,worst,big))
