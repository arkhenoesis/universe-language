"""The one sheet that the blind rebuild flagged (attack_11.txt: strip, one poor cell, contrast 100, v above M by 6e-9).
Orchestrator. The rebuilder was not told. Uses the rebuilder's meshes (a copy of its files of that hour, in flagged_files/), but another formula for M - v:
exact for every sigma:  R(sigma) - R(even) = - integral over the poor cell of (sigma - M) grad U_sigma . grad W_even,
with U, W the potentials of the current pair and of the voltage pair. No small difference of large numbers."""
import sys, re, types, numpy as np
sys.path.insert(0,'flagged_files'); import sheet as S
src=open('flagged_files/attack.py').read(); ns={}
head=src.split('st=collections')[0].replace('seed,N=int(sys.argv[1]),int(sys.argv[2])','seed,N=11,240'); exec(head,ns)
rng=ns['rng']; found=[]
for q in range(240):
    k=ns['shapes'][q%5]; kind=ns['kinds'][q%8]; C=ns['Cs'][(q//2+q//40)%6]
    P,T=ns['shape'](k); rim=S.rim_nodes(P,T); n=len(rim)
    if q%3==0: i=rng.integers(n); c=rim[(i+np.array([0,1,2,3]))%n]
    elif q%3==1: i=rng.integers(n); c=rim[(i+np.sort(np.r_[0,1,rng.choice(np.arange(2,n),2,False)]))%n]
    else: c=rim[np.sort(rng.choice(n,4,False))]
    stub=types.SimpleNamespace(cen=P[T].mean(1),P0=P,T0=T,nc=len(T),c=list(c))
    sg=ns['pattern'](stub,kind,C)
    if k=='strip' and kind=='one cell' and C==100: found.append((q,P,T,c,sg))
print('strips with one odd cell, contrast 100:',[f[0] for f in found])
for q,P,T,c,sg in found:
    M=sg.max(); m=sg.min(); odd=np.flatnonzero(sg==(m if (sg==m).sum()<(sg==M).sum() else M))
    print('sheet',q,'contacts',P[c].tolist(),'odd cell centre',P[T[odd]].mean(1).round(3).tolist(),'value',sg[odd],'rest',np.unique(np.delete(sg,odd)))
    sh=S.Sheet(P,T,c,hmax=.1*np.ptp(P,0).max(),slope=.35)
    base=np.delete(sg,odd)[0]; even=np.full(sh.nc,base)
    for l in (0,1,2):
        me=sh.mesh(l); U,_=me.fields(sg); W,_=me.fields(even); Ra,Rb=me.R(U); A,B=me.R(W)
        da=-((sg-base)*me.cellsum(U[:,0],W[:,2],sh.nc)).sum(); db=-((sg-base)*me.cellsum(U[:,1],W[:,3],sh.nc)).sum()
        # exact even values obey the equation with v=base; first order in da, db is enough (they are tiny)
        a,b=np.exp(-np.pi*base*A),np.exp(-np.pi*base*B); dv=-base*(a*da+b*db)/(a*A+b*B)
        old=S.vfrom(Ra,Rb)/S.vfrom(A,B)*base-base
        print('  level %d: dRa %.3e dRb %.3e  (v - rest)/range by integral %+.4e   by dividing two solved v %+.4e'%(l,da,db,dv/(M-m),old/(M-m)))
# --- the flagged one (sheet 238) with the EXACT even 4 x 1 strip in place of the solved one ---
import mpmath as mp
mp.mp.dps=30
q,P,T,c,sg=found[2]
f=lambda K,Kp:Kp/K-mp.mpf(1)/2      # rectangle 2K x K' = 4 x 1
k=mp.findroot(lambda k:mp.ellipk(1-k*k)/mp.ellipk(k*k)-mp.mpf(1)/2,(mp.mpf('0.99'),mp.mpf('0.999')))
K=mp.ellipk(k*k)
X=[mp.re(mp.ellipfun('sn',(mp.mpf(float(P[i][0]))-2)*K/2+1j*mp.mpf(float(P[i][1]))*K/2,m=k*k)) if not(abs(P[i][0]-2)<1e-12 and P[i][1]>.9) else mp.inf for i in c]
if mp.inf in X:   # contact at the middle of the upper edge is the pole of sn: turn the half plane
    X=[mp.mpf(0) if x==mp.inf else -1/(x) for x in X]
d=lambda i,j:X[i]-X[j]
a=abs(d(0,3)*d(1,2)/(d(0,2)*d(1,3))); b=abs(d(0,1)*d(2,3)/(d(0,2)*d(1,3)))
print('exact even strip: a+b-1 = %s   a = %s  b = %s'%(mp.nstr(a+b-1,3),mp.nstr(a,10),mp.nstr(b,10)))
base=100.; sh=S.Sheet(P,T,c,hmax=.1*np.ptp(P,0).max(),slope=.35); even=np.full(sh.nc,base)
for l in (0,1,2):
    me=sh.mesh(l); U,_=me.fields(sg); W,_=me.fields(even); A,B=me.R(W)
    da=-((sg-base)*me.cellsum(U[:,0],W[:,2],sh.nc)).sum(); db=-((sg-base)*me.cellsum(U[:,1],W[:,3],sh.nc)).sum()
    ea,eb=[-mp.log(x)/(mp.pi*base) for x in (a,b)]
    which=min(((abs(A-ea)+abs(B-eb),a,b,ea,eb),(abs(A-eb)+abs(B-ea),b,a,eb,ea)),key=lambda t:t[0])
    _,aa,bb,EA,EB=which
    # full equation, 30 digits, no expansion
    v=mp.findroot(lambda v:mp.exp(-mp.pi*v*(EA+da))+mp.exp(-mp.pi*v*(EB+db))-1,base)
    print('  level %d: two parts %.4e and %.4e   (M - v)/range = %s'%(l,float(aa)*da,float(bb)*db,mp.nstr((base-v)/99,5)),' solver error in Ra, Rb: %.1e %.1e'%(A-float(EA),B-float(EB)))
