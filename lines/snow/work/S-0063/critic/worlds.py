"""Worlds with known truth. Arrow sizes come from the practice comets' pool (order lost, sign by coin); real numbers of visits and
real season geometry of the test comets. No brightness of a test comet. Usage: worlds.py DATADIR PART(power|season|words)"""
import sys,numpy as np
D=sys.argv[1]; rng=np.random.default_rng(63); POOL=np.load(D+'/critic/pool.npz')['s']; IP=[21,41,49,62,71]
s=dict(np.load(D+'/critic/season.npz')); w=dict(np.load(D+'/critic/season40.npz'))
def noise(l,n): e=np.clip(.6*np.sqrt(3/np.minimum(l,60)),.15,.75); return np.where(n==1,e,e/2)
f11=~np.isin(s['C'],IP); f19=~np.isin(w['C'],IP); N40=noise(w['least'],w['ns'])
SETS={'11, worker rule':(s['C'][f11],s['X'][f11],np.full(f11.sum(),.3)),'16, worker rule':(s['C'],s['X'],np.full(len(f11),.3)),
      '19, wider rule':(w['C'][f19],w['X'][f19],N40[f19]),'24, wider rule':(w['C'],w['X'],N40)}
CAP=2.5
def parts(C,A,cap=CAP,mean=True):
    u,g=np.unique(C,return_inverse=True); Z=np.eye(len(u))[g]; k=Z.sum(0)
    m=np.median(Z.T@A/k) if mean else 0.; x=A-m
    if cap: x=np.clip(x,-cap,cap)
    return u,Z,k,x,m
def H(C,A,cap=CAP,mean=True,per=False):
    u,Z,k,x,m=parts(C,A,cap,mean); q=Z.T@x**2; n=((Z.T@x)**2-q)/(k*(k-1)); d=q/k
    return (n.sum()/d.sum(),n,d) if per else n.sum()/d.sum()
def pcoin(C,A,cap=CAP,B=600):
    u,Z,k,x,m=parts(C,A,cap); S=(rng.integers(0,2,(B,len(x)))*2-1)*x; q=Z.T@x**2
    t=((((S@Z)**2-q)/(k*(k-1))).sum(1)); o=(((Z.T@x)**2-q)/(k*(k-1))).sum(); return (1+(t>=o-1e-9).sum())/(B+1)
def boot(n,d,B=600):
    i=rng.integers(len(n),size=(B,len(n))); return np.quantile(n[i].sum(1)/d[i].sum(1),[.025,.05,.95,.975])
def world(S,h=0.,c=None,scale=1.,own=0.,lean=0.,one=False,nz=1.):
    "h planted share; c season strengths; own: spread of size between comets (log); lean: common arrow; one: a single comet carries all"
    C,X,E=S; u,g=np.unique(C,return_inverse=True); n=len(C); sg=lambda k:rng.choice(POOL,k)*rng.choice([-1,1],k)
    A=np.sqrt(h)*sg(len(u))[g]+np.sqrt(1-h)*sg(n)
    if one: A=sg(n); j=rng.choice(np.nonzero(np.bincount(g)>=3)[0]); A[g==j]=rng.choice([-1,1])*4+rng.normal(size=(g==j).sum())*.5
    A=A*scale*np.exp(own*rng.normal(size=len(u)))[g]+lean
    if c is not None: A=A+X@np.asarray(c)
    return A+rng.normal(size=n)*E*nz
def clean(C,X,A,cols=(0,1,2,4)):
    "take the season out: strengths fitted ONLY on differences between visits of the same comet, so a habit cannot enter"
    u,Z,k,_,_=parts(C,A); X=X[:,cols]; P=lambda v:v-Z@((Z.T@v).T/k).T
    xw,aw=P(X),np.clip(P(A),-CAP,CAP); lam=1.5**2/1.0**2          # weak pull to zero: strengths of 1 magnitude are thought usual, scatter 1.5
    b=np.linalg.solve(xw.T@xw+lam*np.eye(len(cols)),xw.T@aw); return A-X@b
Q=lambda x:'%3.0f'%(100*np.mean(x))
if __name__=='__main__':
    part=sys.argv[2]
    if part=='power':
        for nm,S in SETS.items():
            print(nm,'visits',len(S[0]))
            for cap in (None,CAP):
                z=[]
                for h in (0,.3,.5,.7): 
                    z.append([(H(S[0],A,cap),pcoin(S[0],A,cap,400),*boot(*H(S[0],A,cap,per=True)[1:],300)) for A in (world(S,h) for _ in range(500))])
                z=np.array(z); print('  cap',cap,'| no habit: 99 of 100 below %.2f'%np.quantile(z[0,:,0],.99))
                for j,h in enumerate((0,.3,.5,.7)): r=z[j]; print('    H %.1f: middle %.2f (5 to 95: %.2f %.2f); coin 1 in 100: %s; coin 1 in 20: %s; H over .40: %s; both .40 and 1 in 100: %s; upper 95 end below .5: %s; true H inside the 95 range: %s'%(h,np.median(r[:,0]),*np.quantile(r[:,0],[.05,.95]),Q(r[:,1]<.01),Q(r[:,1]<.05),Q(r[:,0]>.4),Q((r[:,0]>.4)&(r[:,1]<.01)),Q(r[:,4]<.5),Q((r[:,2]<h)&(r[:,5]>h))))
        S=SETS['16, worker rule']; k=~np.isin(S[0],IP); print('16 pass (coin 1 in 100, H over .40) AND the 11 alone point the same way (H11 above 0 / above .2)')
        for kw in (dict(h=0),dict(h=.3),dict(h=.5),dict(h=.7)):
            r=[(H(S[0],A),pcoin(S[0],A,B=400),H(S[0][k],A[k])) for A in (world(S,**kw) for _ in range(600))]; r=np.array(r); a=(r[:,0]>.4)&(r[:,1]<.01); print('  ',kw,Q(a),Q(a&(r[:,2]>0)),Q(a&(r[:,2]>.2)))
        r=[]                                   # habit only in the five that print already knows
        for _ in range(600):
            A=world(S,.0); B=world(S,.8); A=np.where(k,A,B); r.append((H(S[0],A),pcoin(S[0],A,B=400),H(S[0][k],A[k])))
        r=np.array(r); a=(r[:,0]>.4)&(r[:,1]<.01); print('   habit .8 in the five in print, none in the 11:',Q(a),Q(a&(r[:,2]>0)),Q(a&(r[:,2]>.2)))
        for own,lean in ((.7,0),(0,1.),(0,2.),(.7,1.)):
            print('   no habit, sizes differ by comet %.1f, common lean %.1f: coin 1 in 100 in:'%(own,lean),[Q([pcoin(S[0],world(S,0,own=own,lean=lean),B=400)<.01 for _ in range(500)]) for S in SETS.values()])
    if part=='season':
        for nm in ('16, worker rule','19, wider rule'):
            C,X,E=S=SETS[nm]; print(nm)
            for j,n in enumerate(s['names']): 
                x=X[:,j]; hh=H(C,x,None); line='   %-42s size of the thing %.2f; H of the thing alone %.2f'%(n,np.sqrt((x**2).mean()),hh)
                for scale in (1.,.5):
                    need=None
                    for c in (.5,1,2,3,4,6,8):
                        v=np.zeros(5); v[j]=c
                        if np.median([H(C,world(S,0,v,scale)) for _ in range(80)])>.4: need=c; break
                    line+=' | arrows x%.1f: strength for a middle H of .40: %s'%(scale,need)
                print(line)
            for f in (1,2,3):
                for scale in (1.,.5):
                    r=[]
                    for _ in range(300):
                        c=np.array([.9,rng.choice([-1,1])*.3,.5,.5,rng.choice([-1,1])*.3])*f; A=world(S,0,c,scale); B=clean(C,X,A); r.append((H(C,A),pcoin(C,A,B=300),H(C,B),pcoin(C,B,B=300)))
                    r=np.array(r); print('   all five at %d times a likely strength, arrows x%.1f, no habit: middle H %.2f, passes (.40 and 1 in 100) %s; after cleaning %.2f, passes %s'%(f,scale,np.median(r[:,0]),Q((r[:,0]>.4)&(r[:,1]<.01)),np.median(r[:,2]),Q((r[:,2]>.4)&(r[:,3]<.01))))
            for h in (.5,.7):
                r=[]
                for _ in range(300): A=world(S,h); B=clean(C,X,A); r.append((H(C,A),H(C,B)))
                print('   true habit %.1f, no season: middle H %.2f, after cleaning %.2f'%(h,*np.median(np.array(r),0)))
