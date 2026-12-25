"""Follow the edge F(P) of single models (no shared randomness): warm starts from the best models of edge.py, both ways in P."""
import sys; from run2 import *
P0S=np.array([.502,.505,.51,.52,.53,.55,.575,.6,.65,.7,.75,.8,.85,.9,.95,.98])
def follow(t):
    (p,q),v0,P1,sd=t; rng=np.random.default_rng(sd); out={}
    i0=int(abs(P0S-P1).argmin())
    for path in (range(i0,len(P0S)),range(i0-1,-1,-1)):
        v=v0
        for i in path:
            best=None
            for tr in range(2):
                pr=Prob(p,q,kap=KS,P0=P0S[i],mu=1000.); L=pr.unpack(v.copy())
                L=[x+(0 if tr==0 else rng.choice([.02,.1]))*rng.normal(size=x.shape)/x.shape[-1]**.5 for x in L]
                F,P,w=pr.solve(pr.pack(L),stages=(80,80),last=400); m=over(F,P)-1000*(P-P0S[i])**2
                if best is None or m>best[0]: best=(m,F,P,w)
            out[i]=best; v=best[3]
    return (p,q),out
if __name__=="__main__":
    t0=time.time(); d=pickle.load(open('edge.pkl','rb')); jobs=[]
    top=sorted(((over(b[1],b[2]),nm,kw,b) for nm,(kw,js,b,_) in d.items() if .505<b[2]<.995),key=lambda t:-t[0])
    for i,(o,nm,kw,b) in enumerate(top): jobs.append(((kw['dp'],kw['dq']),b[3],b[2],i)); print('start from',nm,'F-line %.5f'%o,'P %.4f'%b[2])
    best={}
    with Pool(4) as pool:
        for dim,out in pool.imap_unordered(follow,jobs):
            for i,m in out.items():
                if i not in best or m[0]>best[i][0]: best[i]=(*m,dim)
            pickle.dump(best,open('cont.pkl','wb'))
            print(dim,' '.join(f"{P0S[i]:.3f}:{over(m[1],m[2]):+.4f}" for i,m in sorted(out.items())),flush=True)
    for i in sorted(best):
        m,F,P,v,dim=best[i]; pr=Prob(*dim); _,_,(a,c,A,C,X,B,rho,K)=pr.fg(v,False); F2,P2,bad,im,nr=check(a,c,A,C,B,range(6))
        print(f"P={P:.5f} F={F:.6f} F-line={over(F,P):+.6f} dims {dim} chord slope from (1/2,9): {(F-9)/(P-.5):.4f} from (1,6sqrt6): {(R6-F)/(1-P):.4f} p_h={np.einsum('hbij,ji->h',B,rho).round(3)} eig a {np.linalg.svd(a)[1].round(3)} c {np.linalg.svd(c)[1].round(3)} check {abs(F-F2)+abs(P-P2)+bad:.0e}")
    print('wall',round(time.time()-t0),'s')
