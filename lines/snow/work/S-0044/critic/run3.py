import sys; from run2 import *
REF=lambda n,kw: max(R6-kw['kap'],9-kw['kap']/2)          # best of the two known points at this slope
def pats():
    d=pickle.load(open('pattern.pkl','rb'))
    try: d.update(pickle.load(open('pattern2.pkl','rb')))
    except Exception: pass
    return d
class FromPattern:
    """start from the best models with k = 1 or 2 dead settings; the dead ones get random effects, failure is allowed"""
    def __init__(s,key,on): s.key,s.on=key,on
    def __call__(s,p,rng,sd):
        d=pats(); kw,_,b,_=d[s.key]; q=Prob(**kw); a,c,A,C,X=q.fg(b[3],False)[2][:5]
        eps=rng.choice([.01,.1,.3]); L=p.unpack(p.rand(rng)); L[4]*=rng.choice([.03,.3,1.])/p.n**.5
        for i,h in enumerate(s.on): L[4][h]=.03*L[4][h]; L[4][h][:4]+=X[i]
        dead=[h for h in range(6) if h not in s.on]
        for h in dead: L[4][h][4]+=rng.random()*np.eye(p.n)
        for i,x in enumerate((a,c,A,C)): L[i]=x+eps*rng.normal(size=x.shape)/x.shape[-1]**.5
        return p.pack(L)
if __name__=="__main__":
    mode=sys.argv[1]; t0=time.time(); J=[]
    if mode=='main':
        for (p,q),N in {(2,2):200,(3,3):200,(2,3):100,(2,4):400,(4,2):200,(3,4):200,(4,4):800,(5,5):120,(2,6):120,(4,6):80,(6,6):80,(2,8):60,(8,8):12}.items():
            J+=batch(f'slope* {p}x{q} random',dict(dp=p,dq=q,kap=KS),N,40000)
            if p%2==0 and q%2==0:
                for sn,st in (('balanced',balanced),('qubitflag',qubitflag)): J+=batch(f'slope* {p}x{q} {sn}',dict(dp=p,dq=q,kap=KS),N//2,50000,st)
        J+=batch('slope* 4x4 outer 6,3',dict(dp=4,dq=4,oa=6,oc=3,kap=KS),80,60000)+batch('slope* 3x5 outer 5,3',dict(dp=3,dq=5,oa=5,oc=3,kap=KS),80,60000)
        for (p,q),N in {(2,4):40,(4,4):60}.items():
            for st,sn in ((balanced,'bal'),(None,'rnd')): J+=batch(f'slope* {p}x{q} hop {sn}',dict(dp=p,dq=q,kap=KS),N,70000,Hop(st,12),sz=2)
        go(J,REF,'main.pkl')
    if mode=='slopes':
        for kap in (9,9.8,10.6,11.0,11.2,11.6,11.8,12.2,12.8):
            for (p,q),N in {(2,4):80,(4,4):160,(6,6):12}.items():
                J+=batch(f'slope {kap} {p}x{q} balanced',dict(dp=p,dq=q,kap=kap),N,80000,balanced)
            J+=batch(f'slope {kap} 4x4 near one',dict(dp=4,dq=4,kap=kap),40,81000,Near(base='one',mode='none',f=0,eps=.1))
        go(J,REF,'slopes.pkl')
    if mode=='near':
        for eps in (.03,.2):
            for base in ('one','half'):
                for f in range(1,6): J+=batch(f'near {base} fail in {f} settings eps={eps}',dict(dp=4,dq=4,kap=KS),40,90000,Near(base=base,mode='settings',f=f,eps=eps))
            for f in (1,2,3): J+=batch(f'near one fail of {f} outcomes eps={eps}',dict(dp=4,dq=4,kap=KS),40,91000,Near(base='one',mode='outcomes',f=f,eps=eps))
            J+=batch(f'between eps={eps}',dict(dp=4,dq=4,kap=KS),160,92000,Near(base='one',mode='between',f=0,eps=eps))
            J+=batch(f'between in 6x6 eps={eps}',dict(dp=6,dq=6,kap=KS),16,93000,Near(base='one',mode='between',f=0,eps=eps))
        d=pats()
        for pre,on in (('k=1 3+2',PAT[1]['3+2']),('k=2 3+1',PAT[2]['3+1']),('k=2 2+2',PAT[2]['2+2'])):
            for dim in ('2x4','4x4'):
                key=max((k for k in d if k.startswith(f'{pre} {dim}')),key=lambda k:d[k][2][0]); p,q=map(int,dim.split('x'))
                J+=batch(f'from {pre} {dim} ({d[key][2][0]:.4f})',dict(dp=p,dq=q,kap=KS),80,94000,FromPattern(key,on))
        go(J,REF,'near.pkl')
    if mode=='edge':       # best model WITHOUT shared randomness at given P
        for P0 in (.5,.55,.6,.65,.7,.75,.8,.85,.9,.94,.97,.985,.995,1.):
            for (p,q),N in {(2,4):60,(4,4):100}.items(): 
                J+=batch(f'edge P~{P0} {p}x{q}',dict(dp=p,dq=q,kap=KS,P0=P0,mu=300.),N,95000,balanced)
            J+=batch(f'edge P~{P0} 4x4 near one',dict(dp=4,dq=4,kap=KS,P0=P0,mu=300.),40,96000,Near(base='one',mode='between',f=0,eps=.1))
        go(J,lambda n,k:C0,'edge.pkl')
    print('wall',round(time.time()-t0),'s')
