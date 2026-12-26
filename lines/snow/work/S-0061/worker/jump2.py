"""Practice only. Reads jump.pkl. Rain digits choose the year; temperature against neighbours is the judge."""
import sys,os,math,pickle,numpy as np,warnings
warnings.simplefilter('ignore')
M=sys.argv[1];N=int(sys.argv[2]);sys.argv=[sys.argv[0],M,str(N)]
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import hand as H
D=pickle.load(open(f'{M}/jump{N}.pkl','rb'));ids=H.pr[:N];n=len(D)
xy=np.array([H.pos[i] for i in ids]);p=math.pi/180
A=np.array([d[1] for d in D]) # station, tmax/tmin, year
dist=np.hypot((xy[:,None,0]-xy[None,:,0])*111,(xy[:,None,1]-xy[None,:,1])*111*np.cos(xy[:,None,0]*p));np.fill_diagonal(dist,1e9)
nb=dist.argsort(1)[:,:6];print('middle distance of the 6 neighbours, km',round(np.median(np.take_along_axis(dist,nb,1))))
d=A-np.nanmean(A[nb],axis=1);W=4
J=np.full((n,2,61),np.nan)
for y in range(W,61-W+1):
    a=d[:,:,y-W:y];b=d[:,:,y:y+W];ok=((~np.isnan(a)).sum(2)>=3)&((~np.isnan(b)).sum(2)>=3)
    J[:,:,y]=np.where(ok,np.nanmean(b,2)-np.nanmean(a,2),np.nan)
J=np.dstack([J[:,0],J[:,1],J[:,0]-J[:,1]]).transpose(0,2,1) # max, min, day range
G=np.array([H.prof(x[0],100) for x in D]);aj=np.abs(J)
print('spread of jumps, robust sd (max, min, range)',np.round([1.483*np.nanmedian(aj[:,k]) for k in range(3)],2))
rng=np.random.default_rng(1)
for cut in (0,8,15,25,40):
    E=[(i,int(np.nanargmax(g))) for i,g in enumerate(G) if not np.all(np.isnan(g)) and np.nanmax(g)>=cut]
    out=[]
    for k in range(3):
        r=[];own=[];ctl=[]
        for i,y in E:
            v=aj[i,k,y];
            if np.isnan(v): continue
            far=[t for t in range(61) if abs(t-y)>=6 and not np.isnan(aj[i,k,t])]
            oth=[j for j in rng.choice(n,12) if j!=i and not np.isnan(aj[j,k,y])]
            if len(far)<5 or not oth: continue
            own.append(v);r.append(np.mean(aj[i,k,far]));ctl.append(np.mean(aj[oth,k,y]))
        own,r,ctl=map(np.array,(own,r,ctl));q=[(own[z].mean()/r[z].mean(),own[z].mean()/ctl[z].mean()) for z in (rng.integers(0,len(own),len(own)) for _ in range(500))]
        out.append(f'{own.mean():.2f} vs {r.mean():.2f} (x{own.mean()/r.mean():.2f}, {np.percentile([a for a,_ in q],2.5):.2f}-{np.percentile([a for a,_ in q],97.5):.2f}; other stations same year x{own.mean()/ctl.mean():.2f}) over 1 degree {np.mean(own>1):.2f}')
    print('rain change >=',cut,'stations',len(own),'| max',out[0],'| min',out[1],'| range',out[2])
# profile over years around the rain border
E=[(i,int(np.nanargmax(g))) for i,g in enumerate(G) if not np.all(np.isnan(g)) and np.nanmax(g)>=15]
print('mean jump (max and min) at the rain border + k years:',' '.join(f'{k:+d}:{np.nanmean([aj[i,:2,y+k] for i,y in E if 0<=y+k<61]):.3f}' for k in range(-8,9)))
# reverse: the strongest jumps; is the rain profile high there?
R=np.full(G.shape,np.nan)
for i,g in enumerate(G):
    m=~np.isnan(g)
    if m.sum()>=20: R[i,m]=g[m].argsort().argsort()/(m.sum()-1)
B=np.nanmax(aj[:,:2],axis=1)
for c in (.5,1,1.5,2,3):
    a=[];b=[]
    for i in range(n):
        if np.all(np.isnan(B[i])): continue
        y=int(np.nanargmax(B[i]))
        if B[i,y]<c: continue
        a.append(R[i,y]);b+=list(R[rng.choice(n,10),y])
    a=np.array(a);b=np.array(b);a=a[~np.isnan(a)];b=b[~np.isnan(b)]
    if len(a): print('strongest jump over',c,'C: stations',len(a),'rain digits in their top tenth',round((a>=.9).mean(),3),'other stations',round((b>=.9).mean(),3))
