from lab import *
import pickle
J2=np.array([[0.,-1],[1,0]])
def realify(M): return np.kron(M.real,np.eye(2))+np.kron(M.imag,J2)
def bal(rng,d):
    Q=np.linalg.qr(rng.normal(size=(d,d)))[0]; s=np.ones(d); s[:d//2]=-1; return (Q*s)@Q.T
def balanced(p,rng,sd):
    """nearly flat states, A and C with as many +1 as -1"""
    v=p.rand(rng,proj=sd%2==1); L=p.unpack(v)
    for i,d in ((0,p.dp),(1,p.dq)): L[i]=np.eye(d)/d**.5+.1*rng.normal(size=(d,d))/d; L[2+i]=np.array([bal(rng,d) for _ in range(3)])
    return p.pack(L)
def qubitflag(p,rng,sd):
    """A and C start as real forms of random complex qubit (or larger) observables: real d = 2 x complex d/2"""
    L=p.unpack(p.rand(rng,proj=sd%2==1))
    for i,d in ((0,p.dp),(1,p.dq)):
        h=d//2; L[i]=np.eye(d)/d**.5+.05*rng.normal(size=(d,d))/d; o=[]
        for _ in range(3):
            G=rng.normal(size=(h,h))+1j*rng.normal(size=(h,h)); G=G+G.conj().T; G-=np.trace(G)/h*np.eye(h); o.append(realify(sgn(G)[0]))
        L[2+i]=np.array(o)
    return p.pack(L)
def known():
    """the two extreme models in dimension 4x4 (parts a,c,A,C,X with five outcomes), found by lab.py itself"""
    try: return pickle.load(open('known.pkl','rb'))
    except Exception: pass
    out={}
    for nm,kw,F0 in (('one',dict(dp=4,dq=4,fail=False),R6),('half',dict(dp=4,dq=4,kap=12.),9.)):
        for sd in range(5000):
            p=Prob(**kw); rng=np.random.default_rng(sd+1000 if nm=='one' else sd); F,P,v=p.solve(balanced(p,rng,sd) if nm=='one' else p.rand(rng))
            if abs(F-F0)<1e-8:
                a,c,A,C,X=p.fg(v,False)[2][:5]
                if nm=='one': X=np.concatenate([X,0*X[:,:1]],1)
                out[nm]=(a,c,A,C,X); break
    pickle.dump(out,open('known.pkl','wb')); return out
class Near:
    """start = known model, rotated, with noise, failure put into chosen settings / outcomes"""
    def __init__(s,**k): s.__dict__.update(k)
    def __call__(s,p,rng,sd):
        K=known(); a,c,A,C,X=[x.copy() for x in K[s.base]]; f=s.f if s.f is not None else 0
        X=X[p.on]
        if s.mode=='settings':             # failure of weight t in f settings
            t=rng.random()
            for h in rng.permutation(len(p.on))[:f]: X[h,4]=np.sqrt(t)*np.linalg.qr(rng.normal(size=(16,16)))[0]; X[h,:4]*=np.sqrt(1-t)
        if s.mode=='outcomes':             # some outcomes b are turned into failures
            for h in range(len(p.on)):
                bs=rng.permutation(4)[:f]; X[h,4]=X[h,4]+X[h,bs].sum(0); X[h,bs]*=.1
        if s.mode=='between':              # path from one known model to the other in a random common frame
            a2,c2,A2,C2,X2=K['half']; t=rng.random(); O=np.linalg.qr(np.eye(4)+s.eps*3*rng.normal(size=(4,4)))[0]; U=np.linalg.qr(np.eye(4)+s.eps*3*rng.normal(size=(4,4)))[0]; W=np.kron(O,U)
            mix=lambda x,y:(1-t)*x+t*y
            A=mix(A,O@A2@O.T);C=mix(C,U@C2@U.T);a=mix(a,O@a2@O.T);c=mix(c,U@c2@U.T); X=mix(X,W@X2[p.on]@W.T)
        L=[a,c,A,C,X]; L=[x+s.eps*rng.normal(size=x.shape)/x.shape[-1]**.5 for x in L]
        full=p.unpack(1e-3*p.rand(rng)); # place 4x4 model in a bigger space if dims are bigger
        if (p.dp,p.dq)!=(4,4):
            ip=np.arange(4);iq=np.arange(4); ii=(ip[:,None]*p.dq+iq).ravel(); w=rng.random()*.5
            full[0]+=w*np.eye(p.dp)/2; full[1]+=w*np.eye(p.dq)/2; full[2]+=np.array([bal(rng,p.dp) for _ in range(3)]); full[3]+=np.array([bal(rng,p.dq) for _ in range(3)])
            full[0][:4,:4]=L[0]; full[1][:4,:4]=L[1]; full[2][:,:4,:4]=L[2]; full[3][:,:4,:4]=L[3]
            full[4]=.5*rng.normal(size=full[4].shape)/p.n**.5; full[4][:,:,ii[:,None],ii]=L[4]
            return p.pack(full)
        return p.pack(L)
if __name__=="__main__":
    k=known(); print({q:[x.shape for x in k[q]] for q in k})
    for q in k:
        a,c,A,C,X=k[q]; print(q,'spectra of the halves',np.linalg.svd(a)[1].round(4),np.linalg.svd(c)[1].round(4),'traces A',np.trace(A,axis1=1,axis2=2).round(3),'C',np.trace(C,axis1=1,axis2=2).round(3))
        print('  ranks of B',[[int((np.linalg.eigvalsh(x.T@x)>1e-6).sum()) for x in X[h]] for h in range(6)]); print('  anticommutators of A',[np.abs(np.linalg.eigvalsh(A[i]@A[j]+A[j]@A[i])).round(3).tolist() for i,j in ((0,1),(0,2),(1,2))])
    # hit rate of kinds of starts for 6 sqrt 6
    for nm,st in (('random',None),('balanced',balanced),('qubitflag',qubitflag)):
        for d in ((4,4),(2,4)):
            p=Prob(*d,fail=False); h=0
            for sd in range(60):
                rng=np.random.default_rng(777+sd); F,_,_=p.solve(p.rand(rng) if st is None else st(p,rng,sd)); h+=F>R6-1e-6
            print(nm,d,'hits of 6 sqrt 6:',h,'of 60',flush=True)
