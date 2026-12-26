"""Practice storms only. Part 1: the silences in the frame of the known track. Part 2: path, speed and heading from
the silences alone (likelihood on a grid; the width, share and time spread come from the OTHER practice storms)."""
import sys,os,json,math,datetime as D,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from storms import storms
M=sys.argv[1];H0=D.datetime(1990,1,1)
S={s['id']:s for s in storms(M+'/hurdat2.txt') if s['year']%2}
J=json.load(open(M+'/silence12.json'))
def track(s,la0,lo0,t0):
    T=[];X=[];Y=[]
    for q in s['pts']:
        t=q[0];h=(D.datetime(int(t[:4]),int(t[4:6]),int(t[6:8]),int(t[8:10]),int(t[10:12]))-H0).total_seconds()/3600-t0
        T.append(h);X.append((q[4]-lo0)*111.2*math.cos(la0*math.pi/180));Y.append((q[3]-la0)*111.2)
    g=np.arange(max(-36,T[0]),min(36,T[-1])+.01,.25)
    return g,np.interp(g,T,X),np.interp(g,T,Y)
st={}
for i,o in J.items():
    s=S[i];la0,lo0=s['land'][3:5];t0=o['t0'];g,X,Y=track(s,la0,lo0,t0);r=[]
    for la,lo,x in o['rows']:
        if x is None: continue
        px=(lo-lo0)*111.2*math.cos(la0*math.pi/180);py=(la-la0)*111.2
        d=np.hypot(X-px,Y-py);k=int(d.argmin());a=min(k+1,len(g)-1);b=max(k-1,0)
        side=np.sign((X[a]-X[b])*(Y[k]-py)-(Y[a]-Y[b])*(X[k]-px)) # + = right of the track
        r.append((px,py,(x[0]-t0) if x else np.nan,side*d[k],g[k]))
    k0=int(np.abs(g).argmin());k1=min(k0+48,len(g)-1);dx,dy=X[k1]-X[k0],Y[k1]-Y[k0];dt=g[k1]-g[k0]
    st[i]=dict(name=s['name'],a=np.array(r),v=math.hypot(dx,dy)/dt,head=math.degrees(math.atan2(dx,dy))%360,X=X,Y=Y,g=g)
A=np.vstack([z['a'] for z in st.values()]);sil=~np.isnan(A[:,2])
print('Part 1: distance from track (right +), stations, silent >=12h, median hours from closest pass, middle half')
for lo,hi in ((-400,-200),(-200,-100),(-100,-50),(-50,0),(0,50),(50,100),(100,200),(200,400)):
    m=(A[:,3]>=lo)&(A[:,3]<hi);k=m&sil;e=A[k,2]-A[k,4]
    print(lo,hi,m.sum(),k.sum(),round(k.sum()/max(1,m.sum()),3),np.round(np.percentile(e,[25,50,75]),1) if k.sum() else '')
near=np.abs(A[:,3])<=100
def pars(ids):
    B=np.vstack([st[i]['a'] for i in ids]);n=np.abs(B[:,3])<=100;s=~np.isnan(B[:,2]);e=(B[:,2]-B[:,4])[n&s]
    med=np.median(e);sig=max(3,1.483*np.median(np.abs(e-med)));best=None
    for R in (40,60,80,100,130,170):
        for a in (.1,.2,.3,.4,.5,.7):
            p=np.clip(.016+a*np.exp(-B[:,3]**2/2/R**2),0,.98);l=np.log(np.where(s,p,1-p)).sum()
            if best is None or l>best[0]: best=(l,R,a)
    return med,sig,best[1],best[2]
def fit(a,p):
    lag,sig,R,share=p;x,y,t=a[:,0],a[:,1],a[:,2];s=~np.isnan(t);best=(-1e9,)
    cs=np.arange(-300,301,30);ts=np.arange(-24,25,3)
    for th in range(0,360,10):
        ux,uy=math.sin(math.radians(th)),math.cos(math.radians(th));al=x*ux+y*uy;ac=x*uy-y*ux # + right
        d=ac[None,:]-cs[:,None];w=share*np.exp(-d**2/2/R**2);l0=np.log(1-np.clip(w+.016,0,.98))[:,~s].sum(1)
        for v in (8,12,16,20,25,30,37,45,55,70):
            e=t[s][None,:]-(ts[:,None]+al[s][None,:]/v+lag);N=np.exp(-e**2/2/sig**2)/sig/2.507
            L=np.log(.016/73+w[:,None,s]*N[None]).sum(2)+l0[:,None];k=np.unravel_index(L.argmax(),L.shape)
            if L[k]>best[0]: best=(L[k],th,v,cs[k[0]],ts[k[1]])
    n=s.sum();l00=np.log(.016/73)*n+np.log(1-.016)*(~s).sum()
    return best+(best[0]-l00,)
print('all practice: lag, spread, width, share',[round(float(q),2) for q in pars(list(st))])
print('Part 2: name, silent, true heading/speed, found heading/speed, mean miss of path km (24 h around landfall), gain in log likelihood')
for i,z in st.items():
    n=int((~np.isnan(z['a'][:,2])).sum())
    if n<6: continue
    p=pars([j for j in st if j!=i]);b=fit(z['a'],p);_,th,v,c,t=b[:5];u=(math.sin(math.radians(th)),math.cos(math.radians(th)))
    m=np.abs(z['g'])<=12;al=(z['g'][m]-t)*v;px=c*u[1]+al*u[0];py=-c*u[0]+al*u[1]
    miss=np.hypot(px-z['X'][m],py-z['Y'][m]).mean()
    print(z['name'],i[4:],n,round(z['head']),round(z['v']),'|',th,v,'|',round(miss),'|',round(b[5],1))
