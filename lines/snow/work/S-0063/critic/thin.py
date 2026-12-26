"""PRACTICE comets under the wider rule (shells of 40 days, days 20 to 180): size and error of a visit, full and thinned to few estimates.
Sizes only, no sign, no agreement between visits. Writes the sizes, order shuffled, no comet, to DATADIR/critic/pool.npz. Usage: thin.py DATADIR"""
import sys,numpy as np
D=sys.argv[1]; z=dict(np.load(D+'/orbits.npz')); num=list(z['num']); rng=np.random.default_rng()
PR=[2,6,10,19,22,45,67,81,88,103]; KIND=[[ord(c) for c in 'SMBIEO'],[ord(c) for c in 'CZVk']]
def side(o,y): return np.median([np.median(y[o==k]) for k in np.unique(o)])
def arrow(d,o,y,pick=None):
    t=[];a=[];w=[]
    for lo in (20,60,100,140):
        A=np.nonzero((d>lo)&(d<=lo+40))[0]; B=np.nonzero((d<-lo)&(d>=-lo-40))[0]
        if min(len(A),len(B))<2: continue
        if pick: A,B=[rng.choice(x,min(pick,len(x)),replace=False) for x in (A,B)]
        t.append(lo+20.); a.append(side(o[A],y[A])-side(o[B],y[B]))
    t,a=np.array(t),np.array(a); return (50*(t@a)/(t@t),t,a) if len(t) else None
def load(shift=0.,slope=10.):
    out=[]
    for n in PR:
        a=np.load(f'{D}/obs/{n}.npz')['a']; i=num.index(n); a=a[(a[:,3]==0)&(a[:,4]==0)&np.isfinite(a[:,6])]
        P=[p for p in z['T'][i] if p==p]
        if z['T0'][i]>0 and all(abs(z['T0'][i]-p)>300 for p in P): P.append(z['T0'][i])
        for p in sorted(P):
            c=[]
            for S in KIND:
                b=a[np.isin(a[:,1],S)&(abs(a[:,0]-p-shift)<=180)]
                if len(b)<4: continue
                y=b[:,6]-5*np.log10(np.interp(b[:,0],z['t'],z['d'][:,i]))-slope*np.log10(np.interp(b[:,0]-shift,z['t'],z['r'][:,i]))
                r=arrow(b[:,0]-p-shift,b[:,2],y)
                if r: c.append((len(r[1]),len(b),b[:,0]-p-shift,b[:,2],y,r))
            if c: out.append((n,round(p),max(c,key=lambda q:q[:2])))
    return out
if __name__=='__main__':
    v=load(); A=np.array([x[2][5][0] for x in v]); print('visits',len(v),'comets',len({x[0] for x in v}),'| arrow at day 50: middle size %.2f, root mean square %.2f, 90 percent below %.2f'%(np.median(abs(A)),np.sqrt((A**2).mean()),np.quantile(abs(A),.9)))
    for s in (40,80,120,160):
        x=np.array([q[2][5][2][q[2][5][1]==s][0] for q in v if s in q[2][5][1]]); print('  middle day',s,'n',len(x),'root mean square %.2f, middle %.2f, per 50 days %.2f'%(np.sqrt((x**2).mean()),np.median(abs(x)),np.median(abs(x))*50/s))
    for k in (2,3,5,10):
        e=np.array([np.std([arrow(*x[2][2:5],pick=k)[0] for _ in range(60)]) for x in v]); f=np.array([np.std([arrow(x[2][2][m],x[2][3][m],x[2][4][m],pick=k)[0] for _ in range(60)]) for x in v for m in [abs(x[2][2])<=60] if arrow(x[2][2][m],x[2][3][m],x[2][4][m])])
        print('  thinned to',k,'estimates a side: scatter of the arrow, middle %.2f, 90 percent below %.2f; days 20 to 60 only: %.2f, %.2f'%(np.median(e),np.quantile(e,.9),np.median(f),np.quantile(f,.9)))
    for nm,kw in (('no slope taken out inside shells',dict(slope=0.)),('+3 days',dict(shift=3.)),('-3 days',dict(shift=-3.)),('+1 day',dict(shift=1.)),('-1 day',dict(shift=-1.))):
        u={x[:2]:x[2][5][0] for x in load(**kw)}; d=np.array([u[x[:2]]-a for x,a in zip(v,A) if x[:2] in u]); print('  ',nm,': change of the arrow, middle size %.2f, 90 percent below %.2f, mean %+.2f'%(np.median(abs(d)),np.quantile(abs(d),.9),d.mean()))
    np.savez(D+'/critic/pool.npz',s=rng.permutation(abs(A)))
