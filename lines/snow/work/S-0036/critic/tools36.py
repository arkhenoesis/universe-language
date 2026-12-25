"""Critic, S-0036. Shared parts. The finder and the judge are the worker's (kill_step.py, learned.py up to the line that makes films).
The film maker below is the critic's own: the unseen thing has a push strength s, an answer b and a trap of its own (part w of the common trap).
In grains: s = charge, b = charge / mass (both against a seen grain), so mass = s / b."""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','4')
H_=os.path.dirname(os.path.abspath(__file__)); W_=os.path.join(H_,'..','worker'); sys.path.insert(0,W_)
args=sys.argv[1:]; sys.argv=sys.argv[:1]
sys.dont_write_bytecode=True
import numpy as np, kill_step as k
src=open(os.path.join(W_,'learned.py')).read().split('films={x:')[0]; L={}; exec(src,L); learn,basis=L['learn'],L['basis']
k.PAIR=0.; true=k.push
def film(B,rng,s=1.,b=1.,w=1.,pair=0.,replay=None,T=None):
    """own maker: velocity Verlet-like kicks, same constants. returns seen+unseen (T,B,10,2) and the unseen path at every small step"""
    T=T or k.T; n=10; dt=k.DT/k.SUB; tr=k.K0*np.array([1.05,.95]); x=rng.normal(0,.9,(B,n,2)); v=rng.normal(0,k.V0/2**.5,(B,n,2)); ou=np.zeros((B,1,2)); q=rng.uniform(.85,1.15,(B,n)); q[:,-1]=s
    S=q[:,None,:]*(1+rng.normal(0,pair,(B,n,n))); S[:,-1]*=b; S[:,np.arange(n),np.arange(n)]=0; g=np.zeros((B,1,1)); out=np.zeros((T,B,n,2)); tw=np.ones((1,n,1)); tw[0,-1]=w; path=[]
    for t in range(-1000*k.SUB,T*k.SUB):
        if replay is not None: x[:,-1]=replay[t+1000*k.SUB]
        path.append(x[:,-1].copy()); ou=ou*(1-dt/.1)+rng.normal(0,1,ou.shape)*48*np.sqrt(20*dt)
        a=(true(x[:,:,None]-x[:,None])*S[...,None]).sum(2)-tr*tw*x+9*np.stack([x[...,1],-x[...,0]],-1)+ou-g*v
        v=v+dt*a; x=x+dt*v; g=np.clip(4*((v[:,:-1]**2).sum(-1).mean(1)/k.V0**2-1),-.3,6.)[:,None,None]
        if t>=0 and t%k.SUB==0: out[t//k.SUB]=x; out[t//k.SUB,:,-1]=x[:,-1] if replay is None else replay[min(t+1001*k.SUB-k.SUB+1,len(replay)-1)]
    return out,np.array(path)
cut=lambda a:a-a.mean(1,keepdims=True)
def misfit(P,R,h,push):
    """what the nine still do when law and unseen thing are taken off (middle size of the leftovers, mm/s^2)"""
    q=cut(R-push(P-h[:,None]))[50:-50]; return 1.4826*np.median(np.abs(q)),np.sqrt((q**2).mean())
