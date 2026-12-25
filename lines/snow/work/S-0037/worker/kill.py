"""S-0037, killing step: hidden thing in invented films with the real films' picture rate, length and reading error. Law learned from the film.
Two starts for each film; the path with the smaller leftover of the seen ones counts. Guard: more than a fifth of the time outside the cloud = open.
Word: b >= 0.25 gives way, b <= 0.10 does not, else open (bars of S-0036).   Usage: kill.py CODE FILMS OUT SECONDS"""
import sys,time,json; from multiprocessing import Pool; from answer import *; from films import *
CODE,NF,OUT,LIM=sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4]); t0=time.time()
def job(a):
    c,k,s=a
    if time.time()-t0>LIM: return None
    H=tools(CODE); X,X0,q=film(c,k,[s]); X,X0=X[0],X0[0]; S=[i for i in range(X.shape[1]) if i!=q]; r=dict(cloud=c,kind=k,film=s,true={},found=[])
    for no in(.003,.005,.01):
        Z=X0+np.random.default_rng(s).normal(0,1,X0.shape)*no*np.array([1,1,2]); T=table(H,Z[:,S]); h0=X0[::2,q,:2][:T.M]; r['true'][str(no)]=answer(H,T,h0)
    T=table(H,X[:,S]); h0=X0[::2,q,:2][:T.M]; r['truth_left']=answer(H,T,h0)[1]
    for seed in(0,1):
        h=H.find(T,rounds=8,life=False,seed=seed,amp=(1.,1.4)[seed])[0]; r['found'].append([float(np.median(np.hypot(*(h-h0).T))),*map(float,answer(H,T,h))])
    return r
if __name__=='__main__':
    J=[(c,k,s) for s in range(100,100+NF) for k in('body','glider','low') for c in('10','9','13')]
    with Pool(4) as p, open(OUT,'w') as f:
        for r in p.imap_unordered(job,J):
            if r: f.write(json.dumps(r,default=float)+'\n'); f.flush()
    print('seconds',time.time()-t0)
