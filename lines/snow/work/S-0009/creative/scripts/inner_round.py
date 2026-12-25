# Contacts inside a round sheet, two or more: core radius a, conductance core k, ring s, both >= 1. Exact series, no grid.
# q* = largest q with exp(pi q d) having one positive eigenvalue; the law K says q* >= 1. For four contacts q* is the plain value v.
import numpy as np,time
from scipy.optimize import minimize
nn=np.arange(1,1200)
def G(z,a,k,s=1.):                       # potential of a point source, uniform sink on the rim, own parts left out
    kk=k/s;m=(1-kk)/(1+kk);r=abs(z);t=np.angle(z);N=len(z);g=np.zeros((N,N));al=1/(1+m);e=lambda u:np.exp(nn*np.log(max(u,1e-300)));xa=e(a*a)
    f=lambda v:(-np.log(v)if v>=a else -np.log(a)-np.log(v/a)/kk)
    for i in range(N):
        for j in range(i):
            p,q=(i,j)if r[i]<=r[j]else(j,i);x,y=r[p],r[q];c=np.cos(nn*(t[p]-t[q]))
            if x>=a:T=((e(x)+m*e(a*a/x))*e(y)+m*e(a*a/(x*y))+e(x/y))/(1-m*xa);cl=1.
            elif y>=a:T=(e(x*y)+e(x/y))/(al*(1-m*xa));cl=1/al
            else:
                V=1+xa;F=1-xa;A=(V-F/kk)/2;B=(V+F/kk)/2          # outer solution A r^n + B r^-n inside the core, F = minus the flux at a
                T=(A/B*e(x*y/(a*a))+e(x/y))/kk;cl=1/kk
            c2=0. if y<a else cl                                  # weight of the mirror part (x y)^n, slow when both are near the rim
            w=np.exp(1j*(t[p]-t[q]));T=T-cl*e(x/y)-c2*e(x*y);g[i,j]=g[j,i]=(f(y)+(T*c/nn).sum()-cl*np.log(abs(1-x/y*w))-c2*np.log(abs(1-x*y*w)))/(2*np.pi*s)
    return g
def qst(d):
    lo,hi=.02,50.;o=~np.eye(len(d),dtype=bool)
    for _ in range(36):
        q=np.sqrt(lo*hi);E=np.pi*q*d;L=np.exp(E-E.max())*o;s=1/np.sqrt(L.sum(1));e=np.linalg.eigvalsh(L*np.outer(s,s))[-2]
        if e<=1e-13:lo=q
        else:hi=q
    return lo
if __name__=="__main__":
    rng=np.random.default_rng(2);z=.95*np.sqrt(rng.random(5))*np.exp(2j*np.pi*rng.random(5));z[:3]/=abs(z[:3]);o=~np.eye(5,dtype=bool)
    ex=-(np.log(abs(z[:,None]-z)+np.eye(5))+np.log(abs(1-z[:,None]*z.conj())))/(2*np.pi)
    print("(first run was wrong: slow series for rim pairs, see inner_round_first_run_wrong.txt)");print("even sheet against closed form, three contacts on the rim: %.1e"%abs(G(z,.5,1.)-ex)[o].max(),"; reciprocity/continuity at the core border: %.1e"%abs(G(np.array([.3,.5-1e-9,.8j]),.5,7.)-G(np.array([.3,.5+1e-9,.8j]),.5,7.)).max())
    def make(p,m,rim,mode):
        a=.03+.94/(1+np.exp(-p[0]));K=np.exp(min(abs(p[1]),12));r=.99/(1+np.exp(-p[2:2+m]));r[:rim]=1;return r*np.exp(1j*p[2+m:2+2*m]),a,(K,1.)if mode==0 else(1.,K)
    def f(p,*w):
        z,a,(k,s)=make(p,*w);D=abs(z[:,None]-z)+9*np.eye(len(z));return 9 if D.min()<.01 else qst(-2*G(z,a,k,s))
    for mode,name in((0,"good core, ring 1"),(1,"core 1, good ring")):
        for m,rim in((4,2),(4,1),(4,0),(6,2)):
            t1=time.time();R=[]
            while time.time()-t1<4:p=np.r_[rng.normal(),rng.uniform(0,9),rng.normal(1,2,m),rng.uniform(0,6.283,m)];R.append((f(p,m,rim,mode),p))
            R.sort(key=lambda x:x[0]);b=[x[0]for x in R];o=min((minimize(f,x[1],args=(m,rim,mode),method="Nelder-Mead",options=dict(maxfev=250,maxiter=250))for x in R[:3]),key=lambda o:o.fun);z,a,ks=make(o.x,m,rim,mode)
            print("%-18s %d contacts, %d on the rim: %4d random, lowest q* %.5f; after climbs %.6f (core radius %.2f, core/ring %s, contact radii %s)"%(name,m,rim,len(b),b[0],o.fun,a,np.round(ks,1),abs(z).round(3)),flush=True)
