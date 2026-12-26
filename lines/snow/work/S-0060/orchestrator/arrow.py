"""Do gaps in the mud record have a direction?  High flow (top 5 % of station and month) on the first and on the last lost day, gaps of 2 to 30 days;
by length of gap; and the same with the flow moved by one and two years.  Built on the lead's own second_look.py.  Use: arrow.py FOLDER LIST"""
import sys,os,numpy as np
from multiprocessing import Pool
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'second_look.py')).read(); src=src[:src.index("if __name__")]
src=src.replace("    aft=fl.copy()","    if SHIFT is not None: return arrow(b,k,q,ok,fl)\n    aft=fl.copy()"); SHIFT=0
exec(compile(src,'second_look','exec'))
def arrow(b,k,q,ok,fl):
    out=[]
    for sh in (0,365,730,-365,-730):
        g=np.roll(fl,sh); o=np.roll(~np.isnan(q),sh); r=np.zeros((3,4))
        for x,y in zip(k[:-1],k[1:]):
            n=y-x-1
            if not 1<=n<=30: continue
            c=0 if n==1 else 1 if n<=7 else 2
            if o[x+1]: r[c,0]+=g[x+1]; r[c,1]+=1
            if o[y-1]: r[c,2]+=g[y-1]; r[c,3]+=1
        out.append(r)
    return b,np.array(out)
if __name__=='__main__':
    bas={w[0]:w[2][:4] for w in (l.split() for l in open(sys.argv[2])) if w and w[0].isdigit()}
    with Pool(4) as p: S=[s for s in p.map(one,[(sys.argv[1]+'/'+f,bas.get(f[:-4],'?')) for f in sorted(os.listdir(sys.argv[1])) if f.endswith('.rdb')],chunksize=4) if s]
    G=sorted({s[0] for s in S}); W=np.array([sum(s[1] for s in S if s[0]==g) for g in G]); rng=np.random.default_rng(3)
    f=lambda t:(t[0]/t[1])/(t[2]/t[3]); T0=W.sum(0)
    for name,c in (("gaps of 1 day",[0]),("2 to 7 days",[1]),("8 to 30 days",[2]),("2 to 30 days",[1,2])):
        t=T0[0][c].sum(0); z=[f(W[rng.integers(0,len(G),len(G)),0][:,c].sum((0,1))) for _ in range(2000)]
        print(f"{name:14s} gaps {int(t[1]):6d}  high flow: first day {100*t[0]/t[1]:.1f} %, last day {100*t[2]/t[3]:.1f} %  ratio {f(t):.2f} ({np.quantile(z,.025):.2f} to {np.quantile(z,.975):.2f})  flow moved by years: {f(T0[1:][:,c].sum((0,1))):.2f}")
