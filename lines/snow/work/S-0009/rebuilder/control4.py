"""Control: sheets that are partly below 1. Is the break seen, and is it seen by four contacts already?
Four contacts break the claim if one of the roots of P12P34, P13P24, P14P23 is larger than the sum of the other two."""
import itertools, sys, time
def four(P,n,sqrt):
    """largest relative excess over all sets of four; > 0 means that this four breaks"""
    b=-9
    for i,j,k,l in itertools.combinations(range(n),4):
        a=sorted([sqrt(P[i,j]*P[k,l]),sqrt(P[i,k]*P[j,l]),sqrt(P[i,l]*P[j,k])]); b=max(b,(a[2]-a[1]-a[0])/a[2])
    return b
t0=time.time(); mode=sys.argv[1]; cnt={}
def add(big,small,tag=''): 
    k={(1,1):'broken, seen by some four',(1,-1):'broken, NOT seen by any four',(1,0):'broken, fours unresolved',(0,-1):'unresolved',(0,0):'unresolved',(0,1):'unresolved',(-1,-1):'holds',(-1,0):'holds',(-1,1):'holds but a four breaks (impossible)'}[big,small]
    cnt[k]=cnt.get(k,0)+1; return k
if mode=='exact':
    from exact import *
    rng=np.random.default_rng(77); shown=0
    for q in range(300):
        n=int(rng.integers(5,9)); d=1+10**rng.uniform(-2.5,.5)
        if q%2: X=np.sort(rng.random(n))*6.28; s=[rng.choice([1,2,10.]),rng.choice([1,1.2,3.]),1/d]; r=[*np.sort(rng.uniform(.1,.97,2)),1]; P=rings(X,r,s)
        else: X=np.sort(rng.normal(size=n)); s=[rng.choice([1,1.1,2,10.]),1/d]; P=cut(X,*s)
        e=spec(P)[1]; f=four(P,n,mp.sqrt); z=mp.mpf(10)**-45; g=lambda v:int(v>z)-int(v<-z); k=add(g(e),g(f))
        if 'NOT' in k and shown<4: shown+=1; print(k,'rings' if q%2 else 'cut','n',n,'sigma',[round(float(x),4) for x in s],'lam2 %.2e, best four %.2e'%(float(e),float(f)),'contacts',np.round(X,3).tolist())
else:
    import attack
    from many import *
    rng=np.random.default_rng(5)
    for q in range(200,235):
        s,sg,lab,a=attack.case(rng,q,True); x=s.angles(1); A=s.G(sg,0)-s.even(0); B=s.G(sg,1)-s.even(1); o=[]
        for D in (B+(B-A)/15,B): e,y,Qm=s.eig(x,D); o.append((e,four(Qm,s.n,np.sqrt)))
        E=[abs(o[0][i]-o[1][i])+1e-12 for i in (0,1)]; g=[int(o[0][i]>5*E[i])-int(o[0][i]<-5*E[i]) for i in (0,1)]
        print('%-9s %-17s C %-7g n %2d share of area below 1: %.2f lam2 %.2e err %.0e best four %.2e err %.0e  %s'%(lab[0],lab[1],lab[2],lab[4],s.area[sg<1].sum()/s.area.sum(),o[0][0],E[0],o[0][1],E[1],add(*g)),flush=True)
print(mode,cnt,'%.0fs'%(time.time()-t0))
