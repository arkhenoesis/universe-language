"""Exact arrow D of neighbouring stays for the exchange model of S-0048 (matrices, no simulation)."""
import numpy as np, itertools, sys
EG=0.5772156649015329
def model(g,R,rr,G,p):
    N=len(g); F=list(itertools.product((0,1),repeat=N)); ix={f:i for i,f in enumerate(F)}; n=len(F)
    A=[np.zeros((n,n)) for _ in (0,1)]; J=[np.zeros((n,n)) for _ in (0,1)]
    for q in (0,1):
        for f in F:
            i=ix[f]
            for k in range(N):
                h=f[:k]+(1-f[k],)+f[k+1:]; a=R[k]*(1-rr[k] if f[k] else rr[k]); A[q][i,ix[h]]+=a; A[q][i,i]-=a
                if f[k]!=q: J[q][i,ix[h]]+=g[k]; A[q][i,i]-=g[k]
            a=G*((1-p) if q else p); J[q][i,i]+=a; A[q][i,i]-=a
    return A,J
def arrow(g,R,rr,G,p,log=True):
    A,J=model(g,R,rr,G,p); n=len(A[0]); one=np.ones(n)
    inv=[np.linalg.inv(-a) for a in A]; T=[inv[q]@J[q] for q in (0,1)]
    M=T[1]@T[0]; w,v=np.linalg.eig(M.T); s=np.abs(np.real(v[:,np.argmin(abs(w-1))])); s/=s.sum()   # start of a stay in 1
    start={1:s,0:s@T[1]}
    out=[]
    for q in (1,0):
        # matrix of E[phi(stay); state after] and moments
        def mom(a):
            Ai,Ji=A[a],J[a]; I=inv[a]
            if log:
                w_,V_=np.linalg.eig(-Ai); L=np.real(V_@np.diag(np.log(w_.astype(complex)))@np.linalg.inv(V_)); X=-(EG*np.eye(n)+L)@I@Ji; m1=-(EG*np.eye(n)+L)@one
                Y=(L@L+2*EG*L+(EG**2+np.pi**2/6)*np.eye(n))@one
            else: X=I@I@Ji; m1=I@one; Y=2*I@I@one
            return X,m1,Y
        X,m,Y=mom(q); X2,m2,Y2=mom(1-q); st=start[q]; nx=start[1-q]
        exy=st@X@m2; ex=st@m; ey=nx@m2; vx=st@Y-ex**2; vy=nx@Y2-ey**2
        out.append((exy-ex*ey)/np.sqrt(vx*vy))
    return out[0]-out[1],out
if __name__=='__main__':
    r=np.random.default_rng(48)
    print("balance, r = p:",arrow([1.],[.5],[.3],.7,.3)[0],arrow([1.,.2],[.5,2.],[.3,.3],.7,.3,False)[0])
    for N in (1,2,3):
        for log in (True,False):
            bad=[];tot=0;cor=[]
            for _ in range(20000 if N<3 else 6000):
                g=10**r.uniform(-2,2,N); R=10**r.uniform(-2,2,N); G=10**r.uniform(-2,2); p,h=r.uniform(.02,.98,2)
                D=arrow(g,R,[h]*N,G,p,log)[0]
                if abs(D)>1e-7:
                    tot+=1
                    if np.sign(D)!=np.sign(p-h): bad.append((abs(D),D,g.round(4),R.round(4),round(G,4),round(p,3),round(h,3)))
            bad.sort(key=lambda x:-x[0]); print(f"{N} defects, {'log' if log else 'length'}: {tot} cases with |D|>1e-7, wrong sign {len(bad)}")
            for b in bad[:3]: print("    ",b[1:])
