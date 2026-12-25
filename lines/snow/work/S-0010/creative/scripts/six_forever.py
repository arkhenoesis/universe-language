# The six by hand: three planes at right angles, two equal bodies 90 degrees apart in each. True pulls (not only the tide) on a watcher at x, minus the pull at 0.
# Compared with one body of the same mass at the same distance 1. Also: signed sources (two are enough), and all bodies in the plane of the watchers.
import numpy as np
P=[(0,1,.3),(1,2,.8),(2,0,1.2)];e=np.eye(3)
def bodies(t):return np.array([e[i]*np.cos(t+f+k*np.pi/2)+e[j]*np.sin(t+f+k*np.pi/2)for i,j,f in P for k in(0,1)])
pull=lambda x,B:((B-x)/np.linalg.norm(B-x,axis=1)[:,None]**3).sum(0)
T=np.linspace(0,2*np.pi,200);X=np.random.default_rng(1).normal(size=(40,3));X/=np.linalg.norm(X,axis=1)[:,None]
print("closest approach of two bodies: %.2f"%min(np.linalg.norm(b[:,None]-b,axis=2)[~np.eye(6,dtype=bool)].min()for b in map(bodies,T)))
for r in(.1,.03,.01,.003):
    six=max(np.linalg.norm(pull(r*x,bodies(t))-pull(0*x,bodies(t)))for x in X for t in T[::10])/6;one=max(np.linalg.norm(pull(r*x,e[:1])-pull(0*x,e[:1]))for x in X)
    print("watcher at %.3f: difference of pulls, six %.2e, one body %.2e, ratio %.3f"%(r,six,one,six/one))
