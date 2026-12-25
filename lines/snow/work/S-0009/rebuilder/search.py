"""Gradient search on lam2 over all cells. R = lam2(sigma)/(first-order lam2 for 1-1/sigma); R < 0 = violation. usage: search.py seed seconds"""
import sys, time
from scipy.optimize import minimize
from many import *
from attack import contacts, pattern, kinds
seed,TT=int(sys.argv[1]),float(sys.argv[2]); rng=np.random.default_rng(seed); t0=time.time(); q=-1; allR=[]
while time.time()-t0<TT:
    q+=1; k=['disc','L','strip','triangle'][q%4]; C=[2,1.05,10,1000][(q+q//4)%4]; n=[5,4,6,7][(q+q//8)%4]; kind=['many values']+kinds; kind=kind[q%9]
    P,T={'disc':lambda:disc(8),'triangle':lambda:triangle(14),'L':lambda:rect(12,12,keep=lambda x,y: not(x>.5 and y>.5)),'strip':lambda:rect(24,8,3,1)}[k]()
    rim=rim_nodes(P,T); c=contacts(rng,rim[::2],n,['even','anywhere'][q%2]); s=Many(P,T,c,hmax=.12,slope=.5,extra=[node(P,.5,.5)] if k=='L' else [])
    x=s.angles(1); e,y,Q0=s.eig(x,np.zeros((n-1,n-1))); w,V=np.linalg.eigh(Q0); N=V[:,np.argsort(abs(w))[:n-3]]
    g,U,m=s.G(np.ones(s.nc),0,True); d=U[m.dof]; d=d-d[:,:1]; Kd=np.einsum('tij,tjk->tik',m.Ke,d); tt=np.einsum('tik,til->tkl',Kd,d)
    B=np.zeros((s.nc,n-1,n-1)); np.add.at(B,m.par,tt); B=B*2*np.pi*Q0[:-1,:-1]; M=np.einsum('ia,eij,jb->eab',N[:-1],B,N[:-1])
    def ob(f):
        sg=C**f; a,ga=s.grad(sg); h=1-1/sg; W,Z=np.linalg.eigh(np.einsum('e,eab->ab',h,M)); b=W[-1]; gb=np.einsum('a,eab,b->e',Z[:,-1],M,Z[:,-1])/sg**2
        return a/b,(ga/b-a*gb/b**2)*sg*np.log(C)
    f0=np.clip(pattern(s,kind,rng)*.9+.02+.05*rng.random(s.nc),0,1); a0=ob(f0)[0]
    r=minimize(ob,f0,jac=True,method='L-BFGS-B',bounds=[(0,1)]*s.nc,options=dict(maxiter=40,maxfun=50)); z=s.lam(C**r.x,1); b=ob(r.x)[0]; l0=s.grad(C**r.x)[0]
    # second goal: lam2 itself upwards, with one part of the cells held at C
    hold=pattern(s,kind,rng)>.5; hold[rng.integers(s.nc)]=True
    def ob2(f): a,ga=s.grad(C**f); u=-np.log(max(-a,1e-300)) if a<0 else 700.; return -u/50,(-ga/max(-a,1e-300))*C**f*np.log(C)/50
    r2=minimize(ob2,np.where(hold,1,rng.random(s.nc)),jac=True,method='L-BFGS-B',bounds=[(1,1) if h else (0,1) for h in hold],options=dict(maxiter=25,maxfun=30)); z2=s.lam(C**r2.x,1)
    allR.append((C,b*z['lam']/l0)); print('%-8s n %d C %-5g %-17s R start %.3f end %.4f rechecked %.4f lam2 %.2e err %.0e | held cells %3d: lam2 %.2e err %.0e%s'%(k,n,C,kind,a0,r.fun,b*z['lam']/l0,z['lam'],z['err'],hold.sum(),z2['lam'],z2['err'],'  <<< POSITIVE' if max(z['lam']-5*z['err'],z2['lam']-5*z2['err'])>0 else ''),'%.0fs'%(time.time()-t0),flush=True)
for C in sorted({c for c,_ in allR}): print('C',C,'smallest R %.4f of'%min(b for c,b in allR if c==C),sum(c==C for c,_ in allR))
