"""Truth against word, for the worker's words and the critic's, on four lists. Also: misses of a forecast, shells, smaller lists.
Usage: words.py DATADIR"""
import sys
sys.argv=[sys.argv[0],sys.argv[1],'none']
from worlds import *
LIK=np.array([.9,.3,.5,.5,.3])
def season_low(C,X,A):
    "lowest H after taking out each season effect at its likely strength, alone, with either sign, and all together"
    h=[H(C,A-s*LIK[j]*X[:,j]) for j in range(5) for s in (1,-1)]+[H(C,A-X@(LIK*np.array([1,a,1,1,b]))) for a in (1,-1) for b in (1,-1)]; return min(h)
def judge(S,A,sub=None):
    C,X,E=S; h,n,d=H(C,A,per=True); q=boot(n,d,300); p=pcoin(C,A,B=400)
    h0,n0,d0=H(C,A,None,per=True); w=('keeps' if h0>.4 and pcoin(C,A,None,300)<.01 else 'no strong' if boot(n0,d0,300)[2]<.5 else 'cannot tell')
    loo=min((n.sum()-n[i])/(d.sum()-d[i]) for i in range(len(n)))
    k=np.ones(len(C),bool) if sub is None else sub
    if h>=.4 and p<.05:
        if loo<.2: c='one comet'
        elif season_low(C,X,A)<.25: c='season'
        elif sub is not None and H(C[k],A[k])<.2: c='known only'
        else: c='keeps'
    elif q[3]<.5: c='no strong'
    else: c='cannot tell'
    return w,c
def miss(C,A):
    u=np.unique(C); cm={c:A[C==c].mean() for c in u}; L=[]
    for c in u:
        x=A[C==c]; o=np.mean([cm[k] for k in u if k!=c]); L.append((np.abs(np.diff(x)).mean(),np.abs(x[1:]-o).mean(),np.abs(x[1:]).mean()))
    return np.mean(L,0)
if __name__=='__main__':
    LISTS={'11 (a)':(SETS['11, worker rule'],None),'16 and 11 alone (b)':(SETS['16, worker rule'],f11),'19 wider (c)':(SETS['19, wider rule'],None),'24 and 19 alone':(SETS['24, wider rule'],f19)}
    TR={'no habit':dict(h=0),'H .3':dict(h=.3),'H .5':dict(h=.5),'H .7':dict(h=.7),'H .85':dict(h=.85),'no habit, common lean 2':dict(h=0,lean=2.),'season only, 3 x likely, small arrows':dict(h=0,scale=.4,c=3*LIK),'one comet carries all':dict(h=0,one=True),'H .5, small arrows':dict(h=.5,scale=.5),'H .7, small arrows':dict(h=.7,scale=.5)}
    CW=['keeps','no strong','one comet','season','known only','cannot tell']
    for nm,(S,sub) in LISTS.items():
        print(nm,'| worker: keeps, no strong, cannot tell | critic:',', '.join(CW))
        for t,kw in TR.items():
            r=[judge(S,world(S,**kw),sub) for _ in range(300)]; print('   %-40s'%t,' '.join(Q([x[0]==w for x in r]) for w in ('keeps','no strong','cannot tell')),' | ',' '.join(Q([x[1]==w for x in r]) for w in CW),flush=True)
    S=LISTS['19 wider (c)'][0]; u=np.unique(S[0])
    print('19 wider, some comets taken out by chance: false alarms, H .5, H .7 (critic word keeps)')
    for n in (17,15,13,12,10):
        z=[]
        for h in (0,.5,.7):
            r=[]
            for _ in range(250):
                k=np.isin(S[0],rng.choice(u,n,replace=False)); T=tuple(x[k] for x in S); r.append(judge(T,world(T,h))[1]=='keeps')
            z.append(Q(r))
        print('   ',n,'comets',z,flush=True)
    print('forecast of the next arrow, mean miss in magnitudes (last, mean of the others, none), and how often last beats none')
    for h in (0,.3,.5,.7,.85): r=np.array([miss(S[0],world(S,h)) for _ in range(400)]); print('    H %.2f'%h,np.round(r.mean(0),2),Q(r[:,0]<r[:,2]))
    # shells
    C=s['C']; M=s['M']; g=np.unique(C,return_inverse=True)[1]; t=np.arange(8)*20+10.; R=[]
    for hh in (0,.7):
        R=[]
        for _ in range(400):
            a=(np.sqrt(hh)*(rng.choice(POOL,g.max()+1)*rng.choice([-1,1],g.max()+1))[g]+np.sqrt(1-hh)*rng.choice(POOL,len(C))*rng.choice([-1,1],len(C)))[:,None]*t/50+rng.normal(size=M.shape)*.35
            m1=np.array([x[k].mean() for x,k in zip(a,M)]); m2=np.array([50*(t[k]@x[k])/(t[k]@t[k]) for x,k in zip(a,M)]); R.append((H(C,m1,None),H(C,m2,None)))
        print('arrow grows with the day, planted H %.1f, real shells of the 16: plain mean of shells %.2f, arrow at day 50 %.2f'%(hh,*np.median(np.array(R),0)))
