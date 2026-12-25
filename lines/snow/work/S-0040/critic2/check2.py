# Small checks for referee2.md. Needs numpy only.
import numpy as np
rng=np.random.default_rng(1)
print("== A. regular pentagon cone, u on the axis")
c=np.sqrt(-np.cos(4*np.pi/5)); R=np.array([[np.cos(2*np.pi*i/5),np.sin(2*np.pi*i/5),c] for i in range(5)])
u=np.array([0,0,1.]); mn=lambda x:(R@x).min()       # x in K iff mn(x)>=0 (self-dual)
print("self-dual: min <r_i,r_j> =",(R@R.T).min().round(12))
def P(B): B=np.atleast_2d(B); return B.T@np.linalg.solve(B@B.T,B)
fs=[R[[i]] for i in range(5)]+[R[[i,(i+1)%5]] for i in range(5)]
print("(b) least defect:",min(mn(u-P(F)@u) for F in fs).round(12))
print("(a) rays:",min(mn(P(F)@r) for F in fs[:5] for r in R).round(6)," edges:",min(mn(P(F)@r) for F in fs[5:] for r in R).round(6))
print("angle of an edge face:",np.degrees(np.arccos(R[0]@R[1]/(R[0]@R[0]))).round(3))
print("step 1, p_G-p_F for ray F in edge G:",mn(P(R[[0,1]])@u-P(R[[0]])@u).round(6))
print("== B. smooth non-round self-dual cone: section = upper half l3 ball, lower half l1.5 ball")
def r(t):
    x,y=np.cos(t),np.sin(t); q=3 if y>=0 else 1.5
    return (abs(x)**q+abs(y)**q)**(-1/q)
T=np.linspace(0,2*np.pi,7201)[:-1]; rr=np.array([r(t) for t in T]); X=np.c_[rr*np.cos(T),rr*np.sin(T)]
h=np.array([(X@np.array([np.cos(t),np.sin(t)])).max() for t in T[::40]])
rm=np.array([r(t+np.pi) for t in T[::40]])
print("self-duality r(-v)h(v)-1, largest size:",abs(rm*h-1).max().round(6))
pr=np.array([r(t)*r(t+np.pi) for t in T]); print("(b) needs r(v)r(-v)>=1; range:",pr.min().round(5),pr.max().round(5))
print("== C. step 4 identities, step 7 Ky Fan and equality, complex 4x4")
def proj(n,k):
    q,_=np.linalg.qr(rng.normal(size=(n,k))+1j*rng.normal(size=(n,k))); return q@q.conj().T
ip=lambda a,b:np.trace(a@b).real; I=np.eye(4); e4=0; kf=9
for _ in range(500):
    p,q=proj(4,rng.integers(1,4)),proj(4,rng.integers(1,4)); w,v=np.linalg.eigh(p+q-I)
    m=(v*(w>1e-12))@v.conj().T
    e4=max(e4,abs(sum(1-w**2)-ip(p-q,p-q)),abs(ip(p-m,p-m)+ip(q-m,q-m)-sum(1-abs(w))))
    a=proj(4,1)+proj(4,1)+proj(4,1); kf=min(kf,ip(a,proj(4,2))-np.linalg.eigvalsh(a)[:2].sum())
print("identity error",e4,"; Ky Fan slack",round(kf,4))
print("== D. step 13 last sentence: PSD 2x2 real, <X,Y>_g=tr(XgYg), u=g^-1")
g=np.array([[2,.5],[.5,1]]); ug=np.linalg.inv(g); B=lambda X,Y:np.trace(X@g@Y@g)
low=9; dual=9
for _ in range(5000):
    x,y=rng.normal(size=(2,2)); E=np.outer(x,x); Y=np.outer(y,y)
    dual=min(dual,B(E,Y)); low=min(low,np.linalg.eigvalsh(ug-B(ug,E)/B(E,E)*E)[0])
print("least <E,Y>_g",dual>=-1e-12,"; (b) least eigenvalue",round(low,12),"; u =",ug.round(4).tolist())
# self-duality: g PSD g = PSD. (a) for rays is automatic. So (a),(b) hold, u is not c*1.
