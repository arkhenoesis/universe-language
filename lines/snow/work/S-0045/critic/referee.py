"""Referee's own test of short.md (parts A, B, C). numpy only.
Model: sources M_A (ends A x B1), M_C (ends C x B2), general B measurement on B1 x B2.
usage: referee.py  -> prints everything"""
import numpy as np, time, sys
r=np.sqrt(2/3); s6=np.sqrt(6); g1=1-np.sqrt(10/3-4*r); d=r/2+g1**2/(2*r)
S=np.array([[-1,-1,-1],[-1,1,1],[1,-1,1],[1,1,-1]]); T=[0,2,1]
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def H(X): return (X+X.conj().T)/2
def rnd(sh,cx): return rng.normal(size=sh)+(1j*rng.normal(size=sh) if cx else 0)
def fun(X,f):
    w,v=np.linalg.eigh(H(X)); return (v*f(w))@v.conj().T
def sgn(X): return fun(X,lambda w:np.where(w>=0,1.,-1.))
def ops(A,C):
    x=[np.kron(A[i],C[i]) for i in range(3)]; y=[-np.kron(A[T[i]],C[i]) for i in range(3)]
    return x,y
def pov(n,k,cx,rank=None):
    G=[rnd((n,rank or n),cx) for _ in range(k)]; E=[g@g.conj().T for g in G]
    q=fun(sum(E),lambda w:1/np.sqrt(np.maximum(w,1e-300))); return [H(q@e@q) for e in E]
def rand(dA,dC,b1,b2,cx,commC=False,rk=None):
    n=lambda M:M/np.linalg.norm(M)
    def src(a,b):
        M=rnd((a,b),cx)*(10.**(-rng.uniform(0,2)*np.arange(b)/b))
        if rk: M=M@np.diag([1.]*min(rk,b)+[0.]*(b-min(rk,b)))
        return n(M)
    A=[sgn(rnd((dA,dA),cx)) for _ in range(3)]
    if commC:
        Q=np.linalg.qr(rnd((dC,dC),cx))[0]; C=[(Q*rng.choice([-1.,1.],dC))@Q.conj().T for _ in range(3)]
    else: C=[sgn(rnd((dC,dC),cx)) for _ in range(3)]
    return [src(dA,b1),src(dC,b2),A,C,pov(b1*b2,5,cx),pov(b1*b2,5,cx)]
def parts(MA,MC,E): 
    K=np.kron(MA,MC); return [H(K@e@K.conj().T) for e in E]
def scores(m):
    MA,MC,A,C,Ee,Eo=m; x,y=ops(A,C); s=parts(MA,MC,Ee); t=parts(MA,MC,Eo)
    f=lambda s,x:sum(S[b,i]*np.trace(s[b]@x[i]).real for b in range(4) for i in range(3))
    return f(s,x),f(t,y),sum(np.trace(a).real for a in s[:4]),sum(np.trace(a).real for a in t[:4])
def seesaw(m,e,o,al,cx,it=300,commC=False,fix=False):
    """maximise e F_e + o F_o - al (p_e+p_o); every step is exact or monotone"""
    MA,MC,A,C,Ee,Eo=m; dA,b1=MA.shape; dC,b2=MC.shape; last=-9
    for k in range(it):
        x,y=ops(A,C); I=np.eye(dA*dC)
        Xe=[e*sum(S[b,i]*x[i] for i in range(3))-al*I for b in range(4)]+[0*I]
        Xo=[o*sum(S[b,i]*y[i] for i in range(3))-al*I for b in range(4)]+[0*I]
        K=np.kron(MA,MC); new=[]
        for E,X in ((Ee,Xe),(Eo,Xo)):
            Y=[H(K.conj().T@z@K) for z in X]; c=max(0,-min(np.linalg.eigvalsh(z)[0] for z in Y)); 
            for _ in range(2):   # E_b=V_b^+ V_b, sum=1: linearise a convex function, polar step
                V=[fun(q,lambda w:np.sqrt(np.maximum(w,0)))@(z+c*np.eye(len(z))) for q,z in zip(E,Y)]
                G=sum(v.conj().T@v for v in V); q=fun(G,lambda w:1/np.sqrt(np.maximum(w,1e-28)))
                E=[H(q@v.conj().T@v@q) for v in V]
                R=np.eye(b1*b2)-sum(E); E[0]=H(E[0]+R) if np.linalg.eigvalsh(H(R))[0]>-1e-9 else E[0]
            new.append(E)
        Ee,Eo=new
        Ef=[(q,X) for q,X in zip(Ee+Eo,Xe+Xo)]
        def top(M,other,left):
            Q=0
            for q,X in Ef:
                q4=q.reshape(b1,b2,b1,b2); X4=X.reshape(dA,dC,dA,dC)
                if left: Q=Q+np.einsum('cy,xypq,dq,edac->epax',other,q4,other.conj(),X4,optimize=True).reshape(dA*b1,dA*b1)
                else: Q=Q+np.einsum('ax,xypq,ep,edac->dqcy',other,q4,other.conj(),X4,optimize=True).reshape(dC*b2,dC*b2)
            w,z=np.linalg.eigh(H(Q)); w=(w-w[0]+1e-3)**2   # power step: also monotone, does not collapse at once
            M=((z*w)@(z.conj().T@M.reshape(-1))).reshape(M.shape); return M/np.linalg.norm(M)
        if not fix: MA=top(MA,MC,True); MC=top(MC,MA,False)
        for side in (0,1):
            if side==1 and commC: break
            s=parts(MA,MC,Ee); t=parts(MA,MC,Eo); h=[0,0,0]
            for i in range(3):
                for b in range(4):
                    if side==0:
                        h[i]=h[i]+e*S[b,i]*np.einsum('acde,ec->ad',s[b].reshape(dA,dC,dA,dC),C[i])
                        h[T[i]]=h[T[i]]-o*S[b,i]*np.einsum('acde,ec->ad',t[b].reshape(dA,dC,dA,dC),C[i])
                    else:
                        h[i]=h[i]+e*S[b,i]*np.einsum('acde,da->ce',s[b].reshape(dA,dC,dA,dC),A[i])-o*S[b,i]*np.einsum('acde,da->ce',t[b].reshape(dA,dC,dA,dC),A[T[i]])
            if side==0: A=[sgn(z) for z in h]
            else: C=[sgn(z) for z in h]
        m=[MA,MC,A,C,Ee,Eo]; f=scores(m); val=e*f[0]+o*f[1]-al*(f[2]+f[3])
        if k>60 and abs(val-last)<1e-12: break
        last=val
    return val,m
def steps(m):
    """slack of each line (>=0 expected; equalities as -|error|)"""
    MA,MC,A,C,Ee,Eo=m; x,y=ops(A,C); Fe,Fo,pe,po=scores(m)
    ra,rc=H(MA@MA.conj().T),H(MC@MC.conj().T); rho=np.kron(ra,rc)
    sq=lambda X:fun(X,lambda w:np.sqrt(np.maximum(w,0))); R=np.kron(sq(ra),sq(rc)); n=len(R); I=np.eye(n)
    pin=lambda X:fun(X,lambda w:np.where(w>1e-9,1/np.sqrt(np.maximum(w,1e-9)),0)); Ri=np.kron(pin(ra),pin(rc))
    ip=lambda X,Y:np.trace(R@X@R@Y).real
    out={}; U=[];k=[];gt=[]; F=(Fe,Fo); p=(pe,po)
    nl=abs(pe-1)<1e-9 and abs(po-1)<1e-9
    gf=lambda u:np.sign(u)*np.maximum(0,1-np.sqrt(np.maximum(0,10/3-2*r*(np.abs(u)+np.sqrt(np.maximum(0,2-u*u))))))
    for j,(z,E) in enumerate(((x,Ee),(y,Eo))):
        s=parts(MA,MC,E); L=[H(Ri@q@Ri) for q in s]
        out['red']=min(out.get('red',0),-max(np.abs(R@l@R-q).max() for l,q in zip(L,s)))
        a1=fun((z[1]-z[2])@(z[1]-z[2]),lambda w:np.sqrt(np.maximum(w,0))); a2=fun((z[1]+z[2])@(z[1]+z[2]),lambda w:np.sqrt(np.maximum(w,0)))
        u=(a1-a2)/2; v=(a1+a2)/2
        out['A1']=min(out.get('A1',0),-np.abs(u@u+v@v-2*I).max(),-np.abs(u@v-v@u).max())
        P,M=L[2]+L[3],L[0]+L[1]; G=P-M
        out['A2']=min(out.get('A2',9),ip(G,z[0]+u)+ip(P+M,v)-F[j])
        U.append(np.trace(rho@u@u).real); k.append(ip(z[0],u)); g=fun(u,gf); gt.append(ip(z[0],g))
        if nl: out['A3']=min(out.get('A3',9),np.sqrt(max(0,1+U[j]+2*k[j]))+np.sqrt(max(0,2-U[j]))-F[j])
        out['C5']=min(out.get('C5',9),gt[j]+s6*p[j]+d*(1-p[j])-F[j])
    out['A4_U']=-abs(U[0]-U[1]); out['A4_k']=-abs(k[0]+k[1]); out['A4_g']=-abs(gt[0]+gt[1])
    if nl: out["1'"]=min(np.sqrt(9*e*e+9*o*o+6*e*o)-e*Fe-o*Fo for e,o in ((1,1),(1,0),(0,1),(1,2),(3,1)))
    out['C']=(s6-d)*(pe+po)+2*d-Fe-Fo; out['St2']=(2*s6-3)*(pe+po)+6-2*s6-Fe-Fo
    return out
def noloss(m):
    for j in (4,5): m[j]=[m[j][0]+m[j][4]]+m[j][1:4]+[0*m[j][4]]
    return m
def table(name,ms):
    w={}
    for m in ms:
        for a,b in steps(m).items(): w[a]=min(w.get(a,9),b)
    print(name,' '.join(f'{a}:{b:.2e}' for a,b in w.items()),flush=True)
dims=[(2,2,2,2),(2,3,3,2),(3,2,4,3),(2,4,2,4),(4,2,4,2),(3,3,3,3),(2,2,4,4),(4,3,4,3),(1,3,2,3),(4,4,4,4)]
WE=((1,1),(1,2),(2,1),(1,.3))
def job(a):
    """(kind, dims, seed, seconds): restarts until the time is over; returns the best value per weight and the worst slacks"""
    global rng
    kind,D,seed,sec=a; rng=np.random.default_rng(seed); t0=time.time(); best={}; spec={}; w={}; n=0
    while time.time()-t0<sec:
        cx=kind=='complex'; cc=kind=='B'; e,o=WE[n//2%4] if kind in('real','fixed rho') else (1,1)
        m=rand(*D,cx,commC=cc)
        if n%2 and kind!='fixed rho':      # half of the starts near the maximally mixed state
            for j in (0,1):
                M=np.eye(*m[j].shape)+.3*rnd(m[j].shape,cx); m[j]=M/np.linalg.norm(M)
        loss=kind in('C','St2','B'); al={'C':s6-d,'St2':2*s6-3,'B':2*s6-3}.get(kind,0)
        val,m=seesaw(m if loss else noloss(m),e,o,al,cx,it=300,commC=cc,fix=kind=='fixed rho'); n+=1
        if val>best.get((e,o),-9): spec[(e,o)]=[np.linalg.eigvalsh(H(q@q.conj().T)).round(3).tolist() for q in m[:2]]
        best[(e,o)]=max(best.get((e,o),-9),float(val))
        for q,z in steps(m).items(): w[q]=min(w.get(q,9),float(z))
    return kind,D,n,best,w,spec
if __name__=='__main__':
    from multiprocessing import Pool
    t0=time.time()
    u=np.linspace(-1,1,200001); v=np.sqrt(2-u*u); R=lambda u:10/3-2*r*(u+np.sqrt(2-u*u)); g=np.sign(u)*np.maximum(0,1-np.sqrt(R(np.abs(u))))
    print('part C on a grid: d',d,'g(1)',g1,'min R',R(u).min(),'bracket+ minus sqrt6',(r/2+(1-g)**2/(2*r)+u+v).max()-s6,'bracket-',(r/2+(1+g)**2/(2*r)-u+v).max()-s6,'failed bracket minus d',(r/2+g*g/(2*r)).max()-d)
    print('--- random models: smallest slack per line (equalities: minus the largest error)')
    for cx in (0,1):
        for lab,f in (('loss',lambda m:m),('no loss',noloss)):
            table(('complex ' if cx else 'real ')+lab,[f(rand(*dims[i%len(dims)],cx)) for i in range(1000)])
    table('real, singular rho',[noloss(rand(4,3,4,3,0,rk=2)) for i in range(500)])
    print("bounds of 1' for the weights",{q:round(float(np.sqrt(9*q[0]**2+9*q[1]**2+6*q[0]*q[1])),6) for q in WE},'2d',2*d,'6-2sqrt6',6-2*s6,flush=True)
    big=(4,4,4,4); J=[('real',big,s,80) for s in range(4)]+[('fixed rho',big,s,40) for s in range(2)]+[('fixed rho',(4,3,4,3),2,40)]+[('real',D,9,25) for D in ((2,3,3,3),(3,2,4,3),(3,3,3,3),(2,4,4,4),(4,2,4,2),(4,3,4,3),(3,4,3,4),(4,4,4,3))]
    J+=[(k,big,s,50) for k in('C','St2') for s in (5,6)]+[(k,D,7,25) for k in('C','St2') for D in ((3,3,3,3),(4,3,4,4))]+[('B',D,8,20) for D in((2,3,3,3),(3,3,3,3),(4,2,4,2))]+[('complex',(2,2,2,2),3,20)]
    P=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.+0j,-1])]; I2=np.eye(2)/np.sqrt(2)
    x,y=ops(P,P); pr=lambda x:[sum(S[b,i]*x[i] for i in range(3))/4+np.eye(4)/4 for b in range(4)]+[np.zeros((4,4))]
    m=[I2,I2,P,P,pr(x),pr(y)]; print('Pauli model: smallest eigenvalue of E',min(np.linalg.eigvalsh(q)[0] for q in m[4]+m[5]),'F_e,F_o,p_e,p_o',scores(m)); table('Pauli model',[m])
    with Pool(4) as p:
        for k,D,n,b,w,sp in p.imap(job,J,chunksize=1):
            print(k,D,'starts',n,'best',{q:round(z,6) for q,z in b.items()}); print('    ',' '.join(f'{q}:{z:.1e}' for q,z in w.items()),'\n     spectra of rho_A, rho_C at the best (1,1):',sp.get((1,1)),flush=True)
    print(f'{time.time()-t0:.0f} s')
