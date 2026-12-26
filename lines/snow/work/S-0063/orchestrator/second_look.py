"""The lead's second look at S-0063: own program from the raw estimates; nothing of worker or critic imported (only the orbit table is shared).   Use: second_look.py DATA_FOLDER
Different on purpose: no shells.  For every visit one straight fit:  magnitude - 5 log(Earth distance) = a + n log(Sun distance) + c t,  t = days from the passage,
on ten-day middles of every observer; the arrow is what the clock term says at 50 days, before minus after (above 0: brighter after).  Every comet and visit has its own n.
Habit: the share of the spread that lies between comets (one-way analysis of spread), chance by dealing the visits out to the comets anew, 20,000 times.  Prints summary numbers only."""
import sys,os,numpy as np
D=sys.argv[1]; z=dict(np.load(D+'/orbits.npz')); num=list(z['num']); g=np.random.default_rng(63)
FRESH=[4,8,24,37,63,66,68,116,118,123,126,144,154,155,185,217]; APART=[21,26,41,49,62,71,240]; EYE=[ord(c) for c in 'SMBIEO']; CAM=[ord(c) for c in 'CZVk']
def arrow(a,i,T,W):
    best=None
    for S in (EYE,CAM):
        b=a[np.isin(a[:,1],S)&(a[:,3]==0)&(a[:,4]==0)&(abs(a[:,0]-T)<=W)]
        if len(b)<8: continue
        cell={}
        for x in b: cell.setdefault((x[2],int((x[0]-T)//10)),[]).append((x[0]-T,x[6]-5*np.log10(np.interp(x[0],z['t'],z['d'][:,i])),np.log10(np.interp(x[0],z['t'],z['r'][:,i]))))
        P=np.array([np.median(v,0) for v in cell.values()]); t,y,r=P.T
        if (t<0).sum()<3 or (t>0).sum()<3 or t.min()>-30 or t.max()<30: continue
        if best is None or len(P)>len(best): best=P
    if best is None: return None
    t,y,r=best.T; X=np.c_[np.ones(t.size),t/100,r-r.mean()]; w=np.ones(t.size)
    pen=np.diag([0,0,.02])*t.size; pr=np.array([0,0,10.])                           # weak pull of the slope towards 10, for visits with little range
    for _ in range(20): c=np.linalg.solve(X.T*w@X+pen,X.T*w@y+pen@pr); e=abs(y-X@c); w=1/np.maximum(e,.15)
    return -c[1]                                                                    # y(-50)-y(+50) = -c, c per 100 days
def many(Y,n):
    "habit number for many rows at once; n = visits of each comet, side by side in a row"
    st=np.r_[0,np.cumsum(n)[:-1]]; N=n.sum(); k=n.size; S=np.add.reduceat(Y,st,1); Q=(Y*Y).sum(1); m=Y.sum(1)/N; R=(S*S/n).sum(1)
    B=(R-N*m*m)/(k-1); Wn=(Q-R)/(N-k); s=(B-Wn)/((N-(n**2).sum()/N)/(k-1)); return s/(s+Wn)
def icc(v): return many(np.concatenate(v)[None],np.array([len(x) for x in v]))[0]
def go(L,W,cap=2.5):
    V={}
    for n in L:
        i=num.index(n); a=np.load(f'{D}/obs_test/{n}.npz')['a']; T=[x for x in z['T'][i] if x==x]
        if z['T0'][i]>0 and all(abs(z['T0'][i]-x)>300 for x in T): T.append(z['T0'][i])
        v=[arrow(a,i,t,W) for t in T if t+60<2461400.5]; v=[x for x in v if x is not None]
        if len(v)>1: V[n]=np.clip(v,-cap-.6,cap+.6) if cap else np.array(v)
    return V
def say(name,V):
    v=list(V.values()); h=icc(v); al=np.concatenate(v); nn=np.array([len(x) for x in v]); ch=many(g.permuted(np.tile(al,(20000,1)),axis=1),nn)
    bs=[]
    for _ in range(4000):
        s=[v[j] for j in g.integers(0,len(v),len(v))]; bs.append(icc(s))
    mm=np.array([x.mean() for x in v]); lo=[icc([x for j,x in enumerate(v) if j!=i]) for i in range(len(v))]
    print(f"{name:34s} comets {len(v):2d} visits {al.size:3d}  habit {h:+.2f} ({np.nanquantile(bs,.025):+.2f} to {np.nanquantile(bs,.975):+.2f})  chance {(ch>=h).mean():.3f}  without one {min(lo):+.2f} to {max(lo):+.2f} | middle arrow {np.median(mm):+.2f}, brighter after {(mm>0).sum()} of {len(v)}")
if __name__=='__main__':
    for W in (180,120):
        V=go(FRESH+APART,W); say(f"all, days to {W}",V); say(f"fresh, days to {W}",{k:x for k,x in V.items() if k in FRESH})
    say("all, days to 180, no cap",go(FRESH+APART,180,None))
    two={k:x for k,x in go(FRESH+APART,180).items()}; say("  two visits only",{k:x for k,x in two.items() if len(x)==2}); say("  three or more",{k:x for k,x in two.items() if len(x)>2})
    z2=np.load(D+'/result_by_visit.npz'); C,A=z2['C'],np.clip(z2['A'],-3.1,3.1); say("worker's arrows, my habit number",{c:A[C==c] for c in np.unique(C)})
