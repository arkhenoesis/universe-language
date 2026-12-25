"""Critic's own check, invented sheets only. The eight readings are taken by a whole circuit: sheet + contacts + voltmeter.
Sheet: linear triangles, conductivity [[sx,-h],[h,sy]] per cell (h: Hall part). Written without the worker's code. Seeded."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.ndimage import gaussian_filter
from scipy.optimize import brentq
rng=np.random.default_rng(2016); M=28; P=M+1
node=lambda i,j:i*P+j
I,J=np.meshgrid(range(M),range(M),indexing='ij'); I=I.ravel(); J=J.ravel()
T1=np.c_[node(I,J),node(I+1,J),node(I+1,J+1)]; T2=np.c_[node(I,J),node(I+1,J+1),node(I,J+1)]
D1=np.array([[-1,1,0],[0,-1,1.]]); D2=np.array([[0,1,-1],[-1,0,1.]])      # gradients (x,y) on both kinds of triangle
def fourport(sx,sy,h,width=0):
    """4x4 table: currents into the contacts = G * voltages of the contacts. width: rim nodes beside each corner under metal"""
    n=P*P; r=[];c=[];v=[]
    for T,D in ((T1,D1),(T2,D2)):
        L=np.zeros((len(sx),2,2)); L[:,0,0]=sx; L[:,1,1]=sy; L[:,0,1]=-h; L[:,1,0]=h
        k=.5*np.einsum('ai,eab,bj->eij',D,L,D); r.append(np.repeat(T,3,1).ravel()); c.append(np.tile(T,(1,3)).ravel()); v.append(k.ravel())
    K=sp.csr_matrix((np.concatenate(v),(np.concatenate(r),np.concatenate(c))),shape=(n,n))
    con=[]
    for a,b in ((0,0),(M,0),(M,M),(0,M)):
        s={node(a,b)}
        for w in range(1,width+1): s|={node(abs(a-w),b),node(a,abs(b-w))}
        con.append(sorted(s))
    live=np.asarray(abs(K).sum(1)).ravel()>0; m=np.concatenate(con); fr=np.setdiff1d(np.where(live)[0],m)
    B=sp.csr_matrix((np.ones(len(m)),(m,np.repeat(range(4),[len(s) for s in con]))),shape=(n,4))
    KB=K@B; X=sl.splu(sp.csc_matrix(K[fr][:,fr])).solve(KB[fr].toarray())
    return (B.T@KB).toarray()-(B.T@K).tocsc()[:,fr]@X
def eight(G,Rc=(0,0,0,0),gv=0.,gg=0.):
    """Rc: contact resistances; gv: leak between the two voltmeter leads; gg: leak of each voltmeter lead to ground (current returns at ground)"""
    Z=np.zeros((4,4)); Z[:3,:3]=np.linalg.inv(G[:3,:3]); Z=Z+np.diag(np.asarray(Rc,float)); out=[]          # voltages of the leads = Z i + shift
    for a,b,p,q in ((2,1,3,4),(1,2,3,4),(3,2,4,1),(2,3,4,1),(4,3,1,2),(3,4,1,2),(1,4,2,3),(4,1,2,3)):
        a,b,p,q=a-1,b-1,p-1,q-1; L=lambda k:np.r_[Z[k],1.]; e=np.eye(5); A=np.zeros((5,5)); f=np.zeros(5)   # unknown: 4 currents, shift
        A[0]=e[a]; f[0]=1; A[1]=L(b); A[2,:4]=1
        A[3]=e[p]+gv*(L(p)-L(q))+gg*L(p); A[4]=e[q]+gv*(L(q)-L(p))+gg*L(q)
        x=np.linalg.solve(A,f); out.append((L(p)-L(q))@x)
    return np.array(out)
def vdp(x,y): x,y=abs(x),abs(y); return brentq(lambda r:np.exp(-np.pi*x/r)+np.exp(-np.pi*y/r)-1,1e-9*(x+y),20*(x+y))
def halves(v): return vdp((v[0]-v[1])/2,(v[2]-v[3])/2),vdp((v[4]-v[5])/2,(v[6]-v[7])/2)
def unit(G): return G*halves(eight(G))[0]      # scale so that the measured sheet value is 1
def gap(v): a,b=halves(v); return 2*abs(a-b)/(a+b)
def z(size=2.5): f=gaussian_filter(rng.normal(size=(M,M)),size,mode='nearest'); return ((f-f.mean())/f.std()).ravel()
print('1. ideal voltmeter: largest gap in 30 sheets each')
hole=((I-14)**2+(J-10)**2>25)*1.
for name,f in (('uneven, points',lambda:(np.exp(2*z()),)*2+(0*I,0)),('uneven, wide contacts',lambda:(np.exp(2*z()),)*2+(0*I,4)),
  ('uneven, anisotropic by place',lambda:(np.exp(2*z()),np.exp(2*z()),0*I,3)),('uneven with a hole',lambda:(lambda s:(s,s,0*I,3))(np.exp(z())*hole))):
    print('  %-30s %.1e'%(name,max(gap(eight(fourport(*f()))) for _ in range(30))))
G=[fourport(*(lambda s:(s,s,0*s))(np.exp(z()))) for _ in range(30)]
print('  uneven, each contact 10 to 10000 times the sheet: %.1e'%max(gap(eight(g,10**rng.uniform(1,4,4))) for g in G))
print('2. ONE field direction, B not reversed (or a magnet): median / largest gap in 40 sheets')
def infield(lc,lh,mob=False):
    o=[]
    for _ in range(40):
        rx=np.exp(-lc*z()); rh=.5*rx if mob else .5*np.exp(lh*z()); d=rx**2+rh**2; o.append(gap(eight(fourport(rx/d,rx/d,rh/d))))
    return '%.3f / %.3f'%(np.median(o),max(o))
print('  even',infield(0,0),'| uneven resistance, even Hall resistance',infield(1,0),'| even resistance, uneven Hall',infield(0,.5),'| both uneven',infield(1,.5))
E=[fourport(np.ones(M*M),np.ones(M*M),0*I)]*1; U=[fourport(*(lambda s:(s,s,0*s))(np.exp(2*z()))) for _ in range(200)]; H=[fourport(*(lambda s:(s,s,0*s))(np.exp(.5*z()))) for _ in range(200)]
share=lambda S,f:np.mean([gap(f(g))>.1 for g in S])
print('3. noise on each of the eight readings: share sent back (even / very uneven)')
for s in (.01,.03,.05,.1): 
    f=lambda g:eight(g)*(1+s*rng.normal(size=8)); print('  %.2f: %.3f / %.3f'%(s,share(E*600,f),np.mean([share(U,f) for _ in range(3)])))
print('4. one bad contact, no noise. Rc in parts of the input resistance of the voltmeter. Gap in the even square; share sent back mildly / very uneven')
for kind in ('between leads','to ground'):
    for x in (0,.01,.1,.3,1,3):
        def f(g,x=x):
            g=unit(g); leak=1e-7; r=np.zeros(4); r[rng.integers(4)]=x/leak
            return eight(g,r,*((leak,0) if kind=='between leads' else (0,leak)))
        print('  leak %-13s Rc/Rin %-4g: %.3f | %.3f | %.3f'%(kind,x,max(gap(f(E[0])) for _ in range(8)),share(H,f),share(U,f)))
print('5. all contacts the same Rc, no noise: even gap | share mildly, very uneven')
for x in (.1,1):
    def f(g,x=x): return eight(unit(g),np.full(4,x/1e-7),0,1e-7)
    print('  to ground %-4g: %.3f | %.3f | %.3f'%(x,gap(f(E[0])),share(H,f),share(U,f)))
print('6. one of the eight readings wrong by a factor, even square: gap')
for k in (1.1,1.2,1.3,1.5,2,0.5):
    v=eight(E[0]); v[4]*=k; print('  factor %.1f: %.3f'%(k,gap(v)))
