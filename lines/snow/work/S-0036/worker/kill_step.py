"""S-0036, killing step. Invented films only; no measured table is opened.
Ten places in a trap (mm, s). Nine are seen. The tenth thing is unseen and pushes the nine like a grain.
body     a grain: trap, brake, common shaking, AND the nine push it back
half, heavy, tenth   the same, but the nine push it only 1/2, 1/4, 1/10 as hard
glider   a hill that moves in the same trap with the same shaking, but nobody can push it
circle3, circle12   a hill that circles at 0.7 mm in 3 s or 12 s
wander   a hill whose middle wanders at random (reach 0.7 mm, 0.5 s)
Path of the unseen thing: 'given' (true path + smooth error), or 'found' moment by moment from the leftovers of the nine,
with the law of the nine known up to a fault of 5 percent in each pair push. The finder knows nothing of a law for the unseen thing.
Test 1 (the proposed one): does it obey a law of its own? Leftover of trap + brake + pushes, in mm/s^2 (as in the open question)
Test 2 (the answer b): how strongly do the nine push it back? 1 = like a grain, 0 = not at all. Everything is seen from the middle
of the nine, and the unseen thing pushes that middle; so a hill that answers nothing still shows 1/9. This 1/9 is taken off.
Laws are learned on the first half of a film and judged on the second.  Usage: kill_step.py FILMS"""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','4')
import numpy as np
from scipy.signal import savgol_filter
A,K0,V0,LA,DT,SUB,T=90.,200.,13.3,.8,.005,4,8000      # size of push, trap, speed, reach: like the film of ten grains
FAULT=.05                                              # fault of each pair push in the law the finder uses
PAIR=0.                                                # unequal pushes in the invented world itself, fixed for each pair
B=int(sys.argv[1]) if len(sys.argv)>1 else 20
KINDS=['body','half','heavy','tenth','glider','circle3','circle12','wander']
def push(e):                                           # push on the first from the second, e = first - second
    r=np.sqrt((e**2).sum(-1)+.01); return (A*np.exp(-r/LA)*(1/r+1/LA)/r*LA/r)[...,None]*e
def film(kind,rng):
    n=10; x=rng.normal(0,.9,(B,n,2)); v=rng.normal(0,V0/2**.5,(B,n,2)); dt=DT/SUB; ou=np.zeros((B,1,2)); q=rng.uniform(.85,1.15,(B,n)); off=~np.eye(n,dtype=bool)
    back={'body':1.,'half':.5,'heavy':.25,'tenth':.1,'glider':0.}.get(kind); ph=rng.uniform(0,6.28,B); w=np.zeros((B,2)); wv=np.zeros((B,2)); out=np.zeros((T,B,n,2)); g=np.zeros((B,1,1))
    trap=K0*np.array([1.05,.95]); W=1+rng.normal(0,PAIR,(B,n,n)) if PAIR else np.ones((B,n,n))
    for t in range(-1000*SUB,T*SUB):
        s=(t+1000*SUB)*dt; ou=ou*(1-dt/.1)+rng.normal(0,1,ou.shape)*48*np.sqrt(20*dt)
        e=x[:,:,None]-x[:,None]; f=push(e)*(q[:,None]*W)[...,None]*off[None,:,:,None]; f=f.sum(2)
        if back is not None: f[:,-1]*=back
        a=f-trap*x+9*np.stack([x[...,1],-x[...,0]],-1)+ou-g*v
        v=v+dt*a; x=x+dt*v
        if back is None:
            if kind=='wander': wv=wv+dt*(-w*16-8*wv)+rng.normal(0,1,(B,2))*11.2*np.sqrt(dt); w=w+dt*wv; x[:,-1]=w
            else: p=6.2832*s/float(kind[6:])+ph; x[:,-1]=.7*np.stack([np.cos(p),np.sin(p)],-1)
        g=np.clip(4*((v[:,:-1]**2).sum(-1).mean(1)/V0**2-1),-.3,6.)[:,None,None]
        if t>=0 and t%SUB==0: out[t//SUB]=x
    return out
d=lambda a,m:savgol_filter(a,13,3,deriv=m,delta=DT,axis=0)
def smooth_error(err,tau,rng):
    k=max(1,int(tau/DT)); z=rng.normal(0,1,(T+8*k,2)); w=np.exp(-.5*(np.arange(-4*k,4*k+1)/k)**2); z=np.stack([np.convolve(z[:,a],w,'same') for a in(0,1)],1)[4*k:4*k+T]; return z*err/1.177/z.std()     # middle size = err
def leftover(P,rng):
    """what the nine do beyond the law of the nine, that law being known up to FAULT"""
    n=P.shape[1]; e=P[:,:,None]-P[:,None]; f=push(e)*(1+rng.normal(0,FAULT,(n,n)))[None,:,:,None]*~np.eye(n,dtype=bool)[None,:,:,None]
    return d(P,2)-f.sum(2)+K0*np.array([1.05,.95])*P-9*np.stack([P[...,1],-P[...,0]],-1)
def find(P,rng,R=None):
    """place of the unseen thing at every moment, from the nine alone"""
    n=P.shape[1]
    if R is None: R=leftover(P,rng)
    cut=lambda a,ax:a-a.mean(ax,keepdims=True); R=cut(R,1); g=np.arange(-3.2,3.21,.2); G=np.stack(np.meshgrid(g,g,indexing='ij'),-1).reshape(-1,2); h=np.zeros((T,2))
    t_=np.arange(0,T,2); H=np.zeros((len(t_),2)); C=np.zeros((len(t_),len(G)))
    for a in range(0,len(t_),250):
        q=t_[a:a+250]; f=cut(push(P[q][:,None]-G[None,:,None]),2); C[a:a+250]=((R[q][:,None]-f)**2).sum((2,3))
    m=len(g); C=C.reshape(-1,m,m)/(15.**2); M=C[0].copy(); back=[]; st=[(x,y) for x in(-1,0,1) for y in(-1,0,1)]                 # best chain of places, at most one cell per 0.01 s
    for t in range(1,len(C)):
        p=np.pad(M,1,constant_values=1e12); al=np.stack([p[1+x:1+x+m,1+y:1+y+m]+.5*(x*x+y*y) for x,y in st]); k=al.argmin(0); back.append(k); M=np.take_along_axis(al,k[None],0)[0]+C[t]
    i,j=np.unravel_index(M.argmin(),M.shape); H[-1]=g[i],g[j]
    for t in range(len(C)-2,-1,-1): x,y=st[back[t][i,j]]; i+=x; j+=y; H[t]=g[i],g[j]
    Pq=P[t_]; Rq=R[t_]; F=lambda H:(Rq-cut(push(Pq-H[:,None]),1)).reshape(len(H),-1)
    for _ in range(6):
        f=F(H); J=np.stack([(F(H+np.eye(2)[a]*1e-4)-f)/1e-4 for a in(0,1)],-1); N=np.einsum('tka,tkb->tab',J,J)+300*np.eye(2); s_=-np.linalg.solve(N,np.einsum('tka,tk->ta',J,f)[...,None])[...,0]; H=H+s_*np.minimum(1,.1/np.maximum(np.hypot(*s_.T),1e-9))[:,None]
    H=savgol_filter(H,9,3,axis=0); return np.stack([np.interp(np.arange(T),t_,H[:,a]) for a in(0,1)],1)
def judge(X,h,P):
    """film, path, seen places -> leftover in mm/s^2, answer b"""
    c=P.mean(1)
    a=savgol_filter(h,25,3,deriv=2,delta=DT,axis=0); y=a-savgol_filter(P,25,3,deriv=2,delta=DT,axis=0).mean(1)
    u=h-c; up=d(u,1); o=np.zeros(len(u)); C=[np.stack([u[:,a]*(b==0),u[:,a]*(b==1)],1) for a in(0,1) for b in(0,1)]+[up,np.stack([up[:,1],-up[:,0]],1)]
    r2=((h[:,None]-P)**2).sum(-1); ok=np.zeros(T,bool); ok[50:-50:4]=True; ok&=(r2.min(1)>.35**2)
    R=np.sqrt(r2+.01); e=h[:,None]-P; Q=[((np.exp(-R/l)/R)[...,None]*e).sum(1) for l in(.4,.8,1.6)]
    def fit(F,tr):
        M=np.stack(F,-1); m=M[tr].reshape(-1,M.shape[-1]); s=np.sqrt((m**2).mean(0))+1e-12; return M,np.linalg.solve((m/s).T@(m/s)+1e-6*len(m)*np.eye(len(s)),(m/s).T@y[tr].reshape(-1))/s
    half=np.arange(T)<T//2; M,p=fit(C+Q,ok&half); left=np.sqrt(((y-M@p)[ok&~half]**2).mean())
    return left,fit(C+[push(e).sum(1)],ok)[1][-1]-1/P.shape[1]
if __name__=='__main__':
    rng=np.random.default_rng(36); films={}
    for k in KINDS:
        films[k]=film(k,rng); X=films[k]; v=np.diff(X[:,:,:-1],axis=0)/DT; print('%-9s speed of the seen %.1f mm/s, farthest %.1f mm, reach of the unseen %.2f mm'%(k,np.sqrt((v**2).sum(-1).mean()),np.hypot(*np.moveaxis(X,-1,0)).max(),np.sqrt((X[:,:,-1]**2).sum(-1).mean())),flush=True)
    print('films of each kind:',B); print('%-22s %-9s %-16s %-32s %s'%('path','kind','place error mm','law of its own: left, mm/s^2','answer b')); med=lambda v:np.percentile(v,[50,10,90])
    for way,err,tau in(('given',.0,.05),('given',.05,.05),('given',.1,.05),('given',.1,.1),('found',0,0)):
        res={}
        for k in KINDS:
            r=[]
            for b in range(B):
                X=films[k][:,b]; P=X[:,:-1]+rng.normal(0,.003,X[:,:-1].shape); h=X[:,-1]+smooth_error(err,tau,rng) if way=='given' else find(P,rng); r.append([*judge(X,h,P),np.median(np.hypot(*(h-X[:,-1]).T))])
            r=np.array(r); res[k]=r; print('%-22s %-9s %-16.2f %5.0f (%.0f to %.0f)              %+.2f (%+.2f to %+.2f)'%(way+(' %.2f mm %.2f s'%(err,tau) if way=='given' else ''),k,np.median(r[:,2]),*med(r[:,0]),*med(r[:,1])))
        auc=lambda i,k,s:np.mean([(s*(x-y)>0) for x in res['body'][:,i] for y in res[k][:,i]])
        print('    chance that a body looks more like a body than this kind:\n      law of its own ',' '.join('%s %.2f'%(k,auc(0,k,-1)) for k in KINDS[1:]),'\n      answer         ',' '.join('%s %.2f'%(k,auc(1,k,1)) for k in KINDS[1:]),flush=True)
