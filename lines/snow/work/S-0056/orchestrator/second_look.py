"""The lead's second look at S-0056, own program from the raw list, written from the words of the plan; no file of
the worker or the critic is imported. Longitude: the list's own Carrington column (the worker works it out from time
and distance). False pairs: old family of one minimum, new family of another, moved in time by the distance of the two
minima, the place on the visible disc kept.   Use: second_look.py FOLDER"""
import sys,glob,os,datetime as T,numpy as np
MIN=[(1878,12),(1890,3),(1902,1),(1913,7),(1923,8),(1933,9),(1944,2),(1954,4),(1964,10),(1976,3)]
day0=[T.date(y,m,15).toordinal() for y,m in MIN]; first={}; last={}
for f in sorted(glob.glob(sys.argv[1]+'/z/g*.txt')):
    if not 1875<=int(os.path.basename(f)[1:5])<=1979: continue
    for l in open(f,errors='replace'):
        try: d=T.date(int(l[:4]),int(l[4:6]),int(l[6:8])).toordinal(); t=d+float(l[8:12]); lon,lat,cmd=float(l[57:62]),float(l[63:68]),float(l[69:74])
        except ValueError: continue
        g=l[12:20].strip()
        if g in ('','0'): continue
        if g not in last or t-last[g]>15: first.setdefault(g,[]).append((t,lon,lat,cmd))
        last[g]=max(t,last.get(g,0))
A=np.array(sorted(x for v in first.values() for x in v)); W=360/27.2753
def fam(k,b=0):
    y=(A[:,0]-day0[k])/365.25; z=np.abs(y)<=1.5; new=np.abs(A[:,2])>15+b-5*y; return A[z&~new],A[z&new]
def count(o,n,shift=0,own=False,lag=136.4,near=25,same=None,box=False):
    """near pairs, all pairs; shift = days by which the new family is moved"""
    tn=n[:,0]+shift; dt=tn[None]-o[:,0][:,None]
    z=(np.abs(dt)<=lag)&(np.abs(np.abs(n[:,2])[None]-np.abs(o[:,2])[:,None])>=10)
    if same is not None: z&=((n[:,2][None]*o[:,2][:,None])>0)==same
    d=(n[:,1][None]-o[:,1][:,None]) if own else (n[:,3][None]-o[:,3][:,None]-W*dt)
    d=(d+180)%360-180; return (np.abs(d)<=near)[z].sum(),z.sum()
def run(name,b=0,use=range(10),draws=1000,**k):
    use=list(use); F=[fam(i,b) for i in range(10)]; r=np.random.default_rng(56)
    c=np.array([count(*F[i],own=True,**k) for i in use]); share=c[:,0].sum()/c[:,1].sum()
    M={(i,j):count(F[i][0],F[j][1],day0[i]-day0[j],**k) for i in use for j in use if i!=j}; s=[]
    while len(s)<draws:
        p=r.permutation(len(use))
        if (p==np.arange(len(use))).any(): continue
        q=np.array([M[use[a],use[e]] for a,e in enumerate(p)]); s.append(q[:,0].sum()/q[:,1].sum())
    s=np.array(s); print(f"{name:32s} pairs {c[:,1].sum():6d}  share {share:.4f}   no link {s.mean():.4f}+-{s.std():.4f}   chance {np.mean(s>=share):.3f}",flush=True); return c
c=run("ten minima, as in the plan"); print("   each:",' '.join(f"{MIN[i][0]}:{a}/{b}={a/max(b,1):.3f}" for i,(a,b) in enumerate(c)))
run("border 3 degrees lower",b=-3); run("border 3 degrees higher",b=3)
run("14 days, 20 degrees, same half",lag=14,near=20,same=True)
run("same half",same=True); run("opposite half",same=False)
run("without 1944, 1964, 1976",use=[0,1,2,3,4,5,7]); run("without 1944",use=[0,1,2,3,4,5,7,8,9])
