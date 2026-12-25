# 16 rim contacts, even sheet (1) with one disc of conductance k. Outline and contact places are NOT used. The certificate: some spot <= v_min, some >= v_max.
# Noise: every four-contact resistance has an independent relative error e. Bound kept only as v +- 4 standard errors (propagated).
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../../S-0006/creative/scripts"))
import numpy as np, itertools, scipy.sparse as sp, scipy.sparse.linalg as sl
r=np.random.default_rng(20261225);n=96
import sheet;S=sheet.Sheet(n)
def table(c,C):
    H=np.zeros((n+1,n));H[:-1]+=c/2;H[1:]+=c/2;V=np.zeros((n,n+1));V[:,:-1]+=c/2;V[:,1:]+=c/2;g=np.r_[H.ravel(),V.ravel()];M=(n+1)**2
    W=sp.coo_matrix((g,(S.i,S.j)),(M,M)).tocsr();W=W+W.T;lu=sl.splu((sp.diags(np.asarray(W.sum(1)).ravel())-W).tocsc()[1:,1:])
    B=np.zeros((M,len(C)));B[C,range(len(C))]=1;U=np.zeros((M,len(C)));U[1:]=lu.solve(B[1:]);G=U[C];d=np.diag(G);return d[:,None]+d[None]-2*G
q=np.array(list(itertools.combinations(range(16),4))).T;a,b,c_,d_=q
def val(D):
    A=(D[a,c_]+D[b,d_]-D[a,b]-D[c_,d_])/2;B=(D[a,c_]+D[b,d_]-D[b,c_]-D[a,d_])/2;lo=np.full(len(a),1e-9);hi=np.full(len(a),1e9)
    for _ in range(80):
        m=np.sqrt(lo*hi);up=np.exp(-np.pi*m*A)+np.exp(-np.pi*m*B)>1;lo=np.where(up,m,lo);hi=np.where(up,hi,m)
    x,y=A*np.exp(-np.pi*lo*A),B*np.exp(-np.pi*lo*B);return lo,lo*np.hypot(x,y)/(x+y)   # value, its error per unit relative error of both R
Y,X=(np.mgrid[:n,:n]+.5)/n
if __name__=="__main__":
    C=[S.node((i+.5)/4) for i in range(16)];v0,_=val(table(np.ones((n,n)),C));print("even sheet: v from %.4f to %.4f (grid)"%(v0.min(),v0.max()),"quartets",len(v0))
    print("disc: radius, distance of its edge from the rim, k | true certificate | with errors 0.1%, 1%, 3% (largest z = (1-v)/error)")
    for R,x0 in((.2,.5),(.1,.5),(.1,.85),(.05,.5),(.05,.9),(.03,.95)):
        for k in(.01,.5,2,100):
            v,s=val(table(np.where((X-x0)**2+(Y-.5)**2<R*R,k,1.),C));v=v/v0;txt=[]
            for e in(1e-3,1e-2,3e-2):
                m=v*(1+s*e/v*r.normal(size=len(v)));t=(m+4*s*e).min() if k<1 else (m-4*s*e).max();txt.append("%.3f"%t if (t<1)==(k<1) else "nothing")
            print("  %.2f %.2f %-5g | %.3f | "%(R,1-x0-R,k,v.min() if k<1 else v.max()),txt)
