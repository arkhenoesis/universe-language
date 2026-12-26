"""The lead's second look at S-0060: own program from the raw files; nothing of worker or critic imported.
Differs on purpose: R by comparing inside each station and month (Mantel-Haenszel); mud on lost days not by a straight rule but by
the mean mud of days in the same class of flow (12 classes a station, the top ones narrow).   Use: second_look.py FOLDER LIST"""
import sys,os,datetime as T,numpy as np
from multiprocessing import Pool
D0=T.date(1990,1,1).toordinal(); N=T.date(2025,9,30).toordinal()-D0+1; MON=np.array([T.date.fromordinal(D0+i).month for i in range(N)])
def one(a):
    f,b=a; q=np.full(N,np.nan); m=np.full(N,np.nan); head=None
    for l in open(f):
        if l[0]=='#': continue
        w=l.rstrip('\n').split('\t')
        if w[0]=='agency_cd': head=w; continue
        if w[0]!='USGS': continue
        i=T.date.fromisoformat(w[2]).toordinal()-D0
        if not 0<=i<N: continue
        for h,c in zip(head[3:],w[3:]):
            if h.endswith('_cd'): continue
            try: v=float(c)
            except ValueError: continue
            if v==-999999: continue
            if '_00060_' in h and (np.isnan(q[i]) or h.endswith('_00003')): q[i]=v
            if '_63680_' in h and np.isnan(m[i]): m[i]=v
    k=np.where(~np.isnan(m))[0]
    if len(k)<1000: return None
    state=np.zeros(N,int); state[k]=1; starts=[]                                   # 1 there, 2 lost in a gap of 1 to 30 days
    for x,y in zip(k[:-1],k[1:]):
        if 1<y-x<=31: state[x+1:y]=2; starts.append(x+1)
    ok=(state>0)&~np.isnan(q); 
    if ok.sum()<1000: return None
    fl=np.zeros(N,bool); mh=np.zeros(2); raw=np.zeros(4)
    for mo in range(1,13):
        z=ok&(MON==mo)
        if z.sum()<20: continue
        c=np.quantile(q[z],.95); h=z&(q>c); fl|=h; o=z&~h; L=state==2; n=z.sum()
        mh+=[(h&L).sum()*o.sum()/n,(o&L).sum()*h.sum()/n]; raw+=[(h&L).sum(),h.sum(),(o&L).sum(),o.sum()]
    aft=fl.copy()
    for s in (1,2,3): aft[s:]|=fl[:-s]
    st=np.zeros(N,bool); st[starts]=True; risk=np.zeros(N,bool); risk[1:]=(state[:-1]==1)&(state[1:]>0); risk&=~np.isnan(q)
    B=np.array([(st&aft&risk).sum(),(aft&risk).sum(),(st&~aft&risk).sum(),(~aft&risk).sum()],float)
    there=ok&(state==1)&(q>0); e=np.unique(np.quantile(q[there],[.1,.2,.3,.4,.5,.6,.7,.8,.9,.95,.99])); c=np.searchsorted(e,q); mud=np.zeros(N)
    for j in range(len(e)+1):
        z=there&(c==j); mud[ok&(c==j)]=(m[z]*q[z]).mean() if z.any() else 0
    L=ok&(state==2); return b,mh,raw,B,mud[L].sum()/mud[ok].sum(),q[L&(q>0)].sum()/q[ok&(q>0)].sum(),L.sum()/ok.sum()
if __name__=='__main__':
    bas={}
    for l in open(sys.argv[2]):
        w=l.split()
        if w and w[0].isdigit(): bas[w[0]]=w[2][:4]
    fs=[(sys.argv[1]+'/'+f,bas.get(f[:-4],'?')) for f in sorted(os.listdir(sys.argv[1])) if f.endswith('.rdb')]
    with Pool(4) as p: S=[s for s in p.map(one,fs,chunksize=4) if s]
    G=sorted({s[0] for s in S}); W=[[s for s in S if s[0]==g] for g in G]; print("stations",len(S),"basins",len(G))
    def nums(x):
        h=sum(s[1] for s in x); r=sum(s[2] for s in x); b=sum(s[3] for s in x); a=np.array([s[4:] for s in x]).mean(0)
        return [h[0]/h[1],r[0]/r[1]/(r[2]/r[3]),b[0]/b[1]/(b[2]/b[3]),a[0]/a[2],a[1]/a[2]]
    v=nums(S); g=np.random.default_rng(60); z=np.array([nums([s for j in g.integers(0,len(G),len(G)) for s in W[j]]) for _ in range(2000)])
    for n,x,lo,hi in zip(["R inside station and month","R pooled","B gap begins at a flood","M mud unseen / days lost","W water unseen / days lost"],v,*np.quantile(z,[.025,.975],axis=0)): print(f"{n:30s} {x:.3f}  ({lo:.2f} to {hi:.2f})")
    a=np.array([s[4:] for s in S]); print("mean station loses: mud %.3f water %.3f days %.3f"%tuple(a.mean(0)))
