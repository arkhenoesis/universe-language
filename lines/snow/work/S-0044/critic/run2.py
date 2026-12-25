import sys; from run import *; from starts import *
class Hop:
    """solve, then shake the best model so far and solve again, `hops` times"""
    def __init__(s,st,hops): s.st,s.hops=st,hops
    def __call__(s,p,rng,sd):
        v=p.rand(rng,proj=sd%2==1) if s.st is None else s.st(p,rng,sd); best=-9;keep=v
        for i in range(s.hops):
            F,P,v=p.solve(v,stages=(50,50),last=250); j=F-p.kap*P
            if j>best-1e-9: best,keep=j,v
            L=p.unpack(keep.copy()); eps=rng.choice([.1,.3,.6,1.]); one=rng.integers(0,6)
            for q in range(5):
                if one==q or one==5: L[q]=L[q]+eps*rng.normal(size=L[q].shape)*np.sqrt((abs(L[q])**2).mean())
            if one in(2,3): L[one]=sgn(L[one])[0]
            v=p.pack(L)
        return keep
if __name__=="__main__":
    mode=sys.argv[1]; t0=time.time(); J=[]
    if mode=='pattern2':
        for nm,on in (('k=1 3+2',PAT[1]['3+2']),('k=2 3+1',PAT[2]['3+1']),('k=2 2+2',PAT[2]['2+2'])):
            for p,q,N in ((2,4,100),(4,2,60),(4,4,160),(4,6,40),(6,6,24)):
                for sn,st in (('balanced',balanced),('qubitflag',qubitflag)):
                    J+=batch(f'{nm} {p}x{q} {sn}',dict(dp=p,dq=q,fail=False,on=on),N,20000,st)
            for p,q,N in ((2,4,24),(4,4,32),(6,6,4)): J+=batch(f'{nm} {p}x{q} hop',dict(dp=p,dq=q,fail=False,on=on),N,30000,Hop(balanced,12),sz=2)
        for nm,on in (('k=3 3+0',PAT[3]['3+0']),('k=3 2+1',PAT[3]['2+1']),('k=4 2+0',PAT[4]['2+0']),('k=4 1+1',PAT[4]['1+1']),('k=5 1+0',PAT[5]['1+0'])):
            for p,q,N in ((1,1,40),(2,2,40),(2,4,40),(4,4,40)): J+=batch(f'{nm} {p}x{q}',dict(dp=p,dq=q,fail=False,on=on),N,20000)
        go(J,lambda n,kw:lineF(len(kw['on'])),'pattern2.pkl')
    print('wall',round(time.time()-t0),'s')
