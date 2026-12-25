"""The pair model that touches the pair line at p_e + p_o = 1.5: what is it, does it pass the line nearby, and what do its halves give for all six settings?"""
from run2 import *
np.set_printoptions(precision=4,suppress=True,linewidth=160)
AL=2*6**.5-3; BE=6-2*6**.5
def best_B(p,v,it=400):
    """keep a,c,A,C; optimise only B (convex problem: every local best is the best)"""
    L=p.unpack(v); base=[x.copy() for x in L[:4]]; sh=L[4].shape; rng=np.random.default_rng(0); Y=L[4]+.3*rng.normal(size=sh)/p.n**.5
    def f(y):
        J,g=p.fg(p.pack(base+[y.reshape(sh)])); return J,p.unpack(g)[4].ravel()
    y=minimize(f,Y.ravel(),jac=True,method='L-BFGS-B',options=dict(maxiter=it,maxcor=20,ftol=1e-15,gtol=1e-10)).x
    return p.pack(base+[y.reshape(sh)])
if __name__=="__main__":
    t0=time.time(); d=pickle.load(open('pairedge.pkl','rb'))
    for nm in ('pair s~1.5 2x4 balanced','pair s~1.5 4x4 qubitflag'):
        kw,js,b,_=d[nm]; p=Prob(**kw); F,P,(a,c,A,C,X,B,rho,K)=p.fg(b[3],False)
        ph=np.einsum('hbij,ji->h',B,rho); Fh=np.einsum('hbij,hbji->h',B,K); print(nm,'\n F',Fh,'p',ph,'F-line',F-AL*ph.sum()-BE,'check',check(a,c,A,C,B,p.on))
        U,sa,Va=np.linalg.svd(a); W,sc,Vc=np.linalg.svd(c); print(' a',sa,'c',sc)
        for q,R,V in (('A',A,U),('C',C,W)):
            for x in range(3): print(' ',q,x+1,'eig',np.linalg.eigvalsh(R[x]).round(3),'Schmidt frame diag',np.diag(V.T@R[x]@V))
            print('  products tr(rho-weighted)',[(i+1,j+1,round(float(np.trace(R[i]@R[j]@(a@a.T if q=='A' else c@c.T))),4)) for i,j in ((0,1),(0,2),(1,2))])
        # slope along the edge through this point
        for s in (1.4,1.45,1.48,1.495,1.505,1.52,1.55,1.6):
            q=Prob(p.dp,p.dq,kap=KS,on=[0,3],P0=s/6,mu=3000.); m=[]
            for tr in range(4):
                rng=np.random.default_rng(tr); L=q.unpack(q.norm(b[3].copy(),False)); L=[x+(0,.003,.02,.06)[tr]*rng.normal(size=x.shape)/x.shape[-1]**.5 for x in L]
                f,pp,_=q.solve(q.pack(L)); m.append((f-AL*6*pp-BE,6*pp))
            print('  near: target s',s,'best F-line %+.7f at s=%.5f'%max(m))
        # these halves with all six settings
        q=Prob(p.dp,p.dq,kap=KS); L=q.unpack(q.rand(np.random.default_rng(3))); L[0],L[1],L[2],L[3]=a,c,A,C; v=best_B(q,q.pack(L)); f,pp,(_,_,_,_,_,B,rho,K)=q.fg(v,False)
        print(' all six, same halves: F',f,'P',pp,'F-line',over(f,pp),'p_h',np.einsum('hbij,ji->h',B,rho),'F_h',np.einsum('hbij,hbji->h',B,K))
        f,pp,v=q.solve(v); print(' then everything free: F',f,'P',pp,'F-line',over(f,pp),flush=True)
    print('wall',round(time.time()-t0),'s')
