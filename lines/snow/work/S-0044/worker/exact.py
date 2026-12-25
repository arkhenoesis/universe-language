"""Turn the numerical Gram matrices into an exact certificate over Q(sqrt6). Writes cert_acc.json, cert_fail.json.
Everything here is only a search; the proof is what verify.py checks."""
import sys,json,pickle,numpy as np
from fractions import Fraction as Fr
from face import *
from q6 import Q, solve_exact
from fixx import XI
UN=10**9
FREE=[(0,1,2),(0,1,0,2,0),(0,1,0,2,1,0,1)]   # three coefficients of X fixed by the exact conditions
def exactX(part):
    if part=='fail': return {tuple(map(int,k)):Q(*v) for k,v in json.load(open('cert_acc.json'))['X'].items()}
    X={tuple(map(int,k)):Q(Fr(v,10000)) for k,v in XI.items()}
    for w in FREE: X[w]=Q(0)
    return X
def main(part):
    ks,z,t,xi=pickle.load(open(f'num_fix_{part}.pkl','rb')); assert xi==XI
    var,blocks=build(6,6,11); fb=[b for b in facial(blocks) if b[2].shape[1] and b[0].startswith(part)]
    z=z[1:];p=0;G={}
    for (nm,W,B,_,_,_),k in zip(fb,ks):
        m=k*(k+1)//2;zz=z[p:p+m];p+=m;M=np.zeros((k,k))
        for a,(i,j) in enumerate((i,j) for j in range(k) for i in range(j+1)): M[i,j]=M[j,i]=zz[a]/(1 if i==j else 2**.5)
        M+=t*np.eye(k); key=tuple(W); G[key]=G.get(key,0)+B@M@B.T
    X=exactX(part); out={'part':part,'unit':UN,'blocks':[]}
    BL=[]
    for W,g in G.items():
        W=list(W);ix={w:i for i,w in enumerate(W)}
        # average over the relabellings that keep the class
        ps=[p for p in P3 if all(rel(p,w) in ix for w in W)]
        g=sum(g[np.ix_([ix[rel(p,w)] for w in W],[ix[rel(p,w)] for w in W])] for p in ps)/len(ps)
        if part=='acc': J=[(),(0,),(1,),(2,),(0,1)]
        else: J=[W[0]]; assert len(W[0])<=1
        BL.append((W,J,g))
    # exact kernel relations  u = sum_j c_uj j  on the kernel vectors
    if part=='acc':
        # model matrices are sqrt6 * rational
        O3=[[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]]
        Xm=[]
        for i in (1,2,3):
            d=[1 if a in(0,i) else 0 for a in range(4)]
            Xm.append([[Q(0,Fr(1,2)*((d[a] if a==b else 0)-Fr(sum(O3[k][a]*d[k]*O3[k][b] for k in range(4)),3))) for b in range(4)] for a in range(4)])
        def ev(w):
            v=[Q(1),Q(0),Q(0),Q(0)]
            for c in reversed(w): v=[sum((Xm[c][a][b]*v[b] for b in range(4)),Q(0)) for a in range(4)]
            return v+[Q(1)]
    else: ev=lambda w:[Q((-1)**len(w))]
    orbs=set();data=[]
    for W,J,g in BL:
        R=[w for w in W if w not in J]; KJ=[ev(j) for j in J]
        # solve c K_J = K_u
        C=[]
        for u in R: C.append(solve_exact([[KJ[j][r] for j in range(len(J))] for r in range(len(J))],ev(u))[0])
        ri=[W.index(w) for w in R]; Y=g[np.ix_(ri,ri)]; Y0=np.rint(Y*UN).astype(object)
        print('block',len(W),'min eig Y',np.linalg.eigvalsh(Y)[:2])
        key={}
        for a,u in enumerate(R):
            for b,v in enumerate(R): key.setdefault(o(red(u[::-1]+v)),[]).append((a,b))
        data.append((R,J,C,Y0,key)); orbs|=set(key)
        for u in W:
            for v in J: orbs.add(o(red(u[::-1]+v)))
    maxj=max(len(j) for _,J,_,_,_ in data for j in J); short=sorted([g for g in orbs if len(g)<=6+maxj],key=lambda g:(len(g),g)); 
    longg=[g for g in orbs if len(g)>6+maxj]
    tg={g:Q(0) for g in orbs}
    if part=='acc': tg[()]=Q(0,1); tg[(0,)]=Q(-3)
    else: tg[()]=Q(3,-1)
    for k,v in X.items(): tg[o(k)]=tg[o(k)]+v*6
    def sums(Yl):   # orbit sums of sum_uv Y_uv p_u^* p_v ; Yl list of dict (a,b)->Q
        r={}
        def ad(g,x): r[g]=r[g]+x if g in r else x
        for (R,J,C,_,_),Y in zip(data,Yl):
            nJ=len(J); T=[[Q(0)]*len(R) for _ in range(nJ)]   # T_jb = sum_a c_aj Y_ab
            for (a,b),y in Y.items():
                ad(o(red(R[a][::-1]+R[b])),y)
                for j in range(nJ):
                    if C[a][j]: T[j][b]=T[j][b]+C[a][j]*y
            for j in range(nJ):
                for b in range(len(R)):
                    if T[j][b]: ad(o(red(J[j][::-1]+R[b])),T[j][b]*(-2))
                for l in range(nJ):
                    s=sum((T[j][b]*C[b][l] for b in range(len(R)) if T[j][b]),Q(0))
                    if s: ad(o(red(J[j][::-1]+J[l])),s)
        return r
    Yl=[{(a,b):Q(Fr(int(Y0[a,b]),UN)) for a in range(len(R)) for b in range(len(R)) if Y0[a,b]} for R,_,_,Y0,_ in data]
    cur=sums(Yl); delta={}
    for g in longg:
        cnt=sum(len(k.get(g,[])) for *_,k in data); delta[g]=(tg[g]-cur.get(g,Q(0)))*Fr(1,cnt)
    M=[]; 
    fullmask=lambda g:[{ab:Q(1) for ab in k.get(g,[])} for *_,k in data]
    # long corrections spill to short words
    base={g:cur.get(g,Q(0)) for g in short}
    Yc=[{ab:delta[g] for g in longg for ab in k.get(g,[])} for *_,k in data]
    sp_=sums(Yc)
    for g in short: base[g]=base[g]+sp_.get(g,Q(0))
    cols=[]
    for g in short:
        s=sums(fullmask(g)); assert all(len(x)<=6+maxj for x in s if s[x]); cols.append([s.get(x,Q(0)) for x in short])
    print('short orbits',len(short),'long',len(longg),flush=True)
    A=[[cols[c][r] for c in range(len(short))] for r in range(len(short))]
    nx=len(FREE) if part=='acc' else 0
    A=[[Q(-6 if g==o(w) else 0) for w in FREE[:nx]]+r for g,r in zip(short,A)]
    sol,free=solve_exact(A,[tg[g]-base[g] for g in short]); print('free',[short[f-nx] for f in free]); assert all(f>=nx for f in free)
    for w,v in zip(FREE[:nx],sol): X[w]=v; print('X',w,float(v),v.js())
    sol=sol[nx:]; out['X']={''.join(map(str,k)):v.js() for k,v in X.items()}
    for g,s in zip(short,sol): delta[g]=s
    print('largest correction %.2e long %.2e short'%(max(abs(float(delta[g])) for g in longg),max(abs(float(delta[g])) for g in short)))
    for (R,J,C,Y0,key) in data:
        Yf=Y0.astype(float)/UN
        for g,l in key.items():
            for a,b in l: Yf[a,b]+=float(delta[g])
        print('final Y min eig',np.linalg.eigvalsh(Yf)[:3])
        out['blocks'].append({'words':[''.join(map(str,w)) for w in R],'pivots':[''.join(map(str,w)) for w in J],
          'C':[[x.js() for x in c] for c in C],'Y0':[[int(Y0[a,b]) for b in range(a+1)] for a in range(len(R))]})
    out['delta']={''.join(map(str,g)):v.js() for g,v in delta.items() if v}
    json.dump(out,open(f'cert_{part}.json','w'),separators=(',',':'))
if __name__=='__main__':
    for p in sys.argv[1:]: main(p)
