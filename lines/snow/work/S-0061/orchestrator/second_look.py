"""The lead's second look at S-0061: own program; nothing of worker or critic imported.   Use: second_look.py MATERIAL
Different on purpose: (1) twelve stations are loaded again and read from the original text, to test the packing both other programs share;
(2) beside K a RANK: where does the marked year's jump stand among the same station's own far borders (0.5 = no link); no large jump can carry it;
(3) the jump also with the MIDDLE neighbour instead of the mean."""
import sys,os,csv,io,gzip,time,datetime as T,urllib.request,warnings,numpy as np
from multiprocessing import Pool
M=sys.argv[1]; P=M+'/test/pack/'; D0=T.date(1950,1,1).toordinal(); N=T.date(2011,1,1).toordinal()-D0
dd=[T.date.fromordinal(D0+i) for i in range(N)]; Y=np.array([d.year-1950 for d in dd]); MI=Y*12+np.array([d.month-1 for d in dd])
warnings.simplefilter('ignore')
def cols(V,Q):
    ok=(Q==0)&(V!=-32768); v=V[0].astype(float); h=np.rint(v/254*100).astype(int); z=ok[0]&(v>0)&(h>=10)&(h<=199)
    dig=np.zeros((61,10)); np.add.at(dig,(Y[z],h[z]%10),1); t=[]
    for k in (1,2):
        n=np.bincount(MI[ok[k]],minlength=732); s=np.bincount(MI[ok[k]],V[k][ok[k]]/10,minlength=732)
        m=np.where(n>=20,s/np.maximum(n,1),np.nan).reshape(61,12); a=m-np.nanmean(m,0); t.append(np.where((~np.isnan(a)).sum(1)>=9,np.nanmean(a,1),np.nan))
    return dig,np.array(t)
def packed(i): z=np.load(P+i+'.npz'); return cols(z['V'],z['Q'])
def raw(i):
    r=urllib.request.Request(f'https://noaa-ghcn-pds.s3.amazonaws.com/csv.gz/by_station/{i}.csv.gz',headers={'User-Agent':'research script'})
    b=gzip.decompress(urllib.request.urlopen(r,timeout=60).read()).decode(); V=np.full((3,N),-32768); Q=np.zeros((3,N),int)
    for w in csv.reader(io.StringIO(b)):
        if w[2] in ('PRCP','TMAX','TMIN') and '1950'<=w[1][:4]<='2010':
            k=('PRCP','TMAX','TMIN').index(w[2]); t=T.date(int(w[1][:4]),int(w[1][4:6]),int(w[1][6:])).toordinal()-D0; V[k,t]=int(w[3]); Q[k,t]=bool(w[5])
    return cols(V,Q)
def G(a,b):
    o=np.array([a,b]); e=o.sum(1,keepdims=True)*o.sum(0)/o.sum(); z=o>0; return 2*(o[z]*np.log(o[z]/e[z])).sum()
if __name__=='__main__':
    ids=sorted(f[:-4] for f in os.listdir(P)); pos={l[:11]:(float(l[12:20]),float(l[21:30])) for l in open(M+'/ghcnd-inventory.txt')}
    rng=np.random.default_rng(61); same=0; pick=rng.choice(ids,12,replace=False)
    for i in pick:
        a,b=raw(i),packed(i); same+=np.array_equal(a[0],b[0]) and np.allclose(a[1],b[1],equal_nan=True); time.sleep(.5)
    print("packs equal to the original text:",same,"of",len(pick))
    with Pool(4) as p: R=p.map(packed,ids,chunksize=40)
    dig=np.array([r[0] for r in R]); t=np.array([r[1] for r in R]); la,lo=np.radians(np.array([pos[i] for i in ids]).T); x=np.array([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)]).T
    c=x@x.T; np.fill_diagonal(c,-2); nb=np.argsort(-c,1)[:,:6]
    def jumps(ref,EITHER):
        d=t-ref(t[nb],1); J=np.full((len(ids),2,61),np.nan)
        for b in range(4,58):
            l,r=d[:,:,b-4:b],d[:,:,b:b+4]; J[:,:,b]=np.where(((~np.isnan(l)).sum(2)>=3)&((~np.isnan(r)).sum(2)>=3),abs(np.nanmean(r,2)-np.nanmean(l,2)),np.nan)
        return (np.nanmean(J,1),np.nanmax(J,1)) if EITHER else (J.mean(1),J.mean(1))
    mark=np.zeros(len(ids),int)
    for s in range(len(ids)):
        best=34
        for b in range(4,58):
            l,r=dig[s,b-4:b].sum(0),dig[s,b:b+4].sum(0)
            if l.sum()>=100 and r.sum()>=100:
                g=G(l,r)
                if g>=34 and (mark[s]==0 or g>best): best=g; mark[s]=b
    print("marked",(mark>0).sum())
    for name,ref,EITHER in (("mean of neighbours; both temperatures needed; over 1 C = average of the two",np.nanmean,False),("mean of neighbours; one temperature is enough; over 1 C = maximum OR minimum",np.nanmean,True),("middle neighbour; as the line before",np.nanmedian,True)):
        J,X=jumps(ref,EITHER); rows=[]
        for s in np.where(mark>0)[0]:
            away=(abs(np.arange(61)-mark[s])>=8)&~np.isnan(J[s]); far=J[s][away]; j=J[s,mark[s]]
            if np.isnan(j) or len(far)<5: continue
            la0,lo0=pos[ids[s]]; rows.append([j,far.mean(),(far<j).mean()+.5*(far==j).mean(),100*(X[s,mark[s]]>1),100*(X[s][away]>1).mean(),np.floor(la0/10)*1000+np.floor(lo0/10),np.floor(la0/5)*1000+np.floor(lo0/5)])
        A=np.array(rows); f=lambda B:np.array([B[:,0].mean()/B[:,1].mean(),B[:,2].mean(),(B[:,3]-B[:,4]).mean()]); v=f(A); W=[]
        for col in (5,6):
            g=[A[A[:,col]==q] for q in np.unique(A[:,col])]; W.append(np.array([f(np.concatenate([g[k] for k in rng.integers(0,len(g),len(g))])) for _ in range(1000)]))
        print(f"{name}: usable {len(A)}")
        for k,n in enumerate(("K","rank of the marked jump (0.5 = no link)","over 1 C, marked minus other, per 100")):
            q=[np.quantile(w[:,k],[.025,.975]) for w in W]; q=max(q,key=lambda e:e[1]-e[0]); print(f"   {n:42s} {v[k]:.3f} ({q[0]:.3f} to {q[1]:.3f})")
        sh=[]
        for _ in range(200):
            m2=rng.permutation(mark[mark>0]); u=[]
            for s,b in zip(np.where(mark>0)[0],m2):
                far=J[s][abs(np.arange(61)-b)>=8]; far=far[~np.isnan(far)]
                if len(far)>=5 and not np.isnan(J[s,b]): u.append((J[s,b],far.mean()))
            u=np.array(u); sh.append(u[:,0].mean()/u[:,1].mean())
        print(f"   years shuffled between stations: K {np.mean(sh):.3f} +- {np.std(sh):.3f}, highest of 200: {max(sh):.3f}")
