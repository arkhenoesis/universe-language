"""Critic's own count and sizes for the PRACTICE comets (nothing imported from the worker).
Prints no agreement of two visits: only absolute sizes, errors, and things inside one visit.
Usage: recount.py DATADIR"""
import sys,numpy as np
D=sys.argv[1]; z=dict(np.load(D+'/orbits.npz')); num=list(z['num'])
PR=[2,6,10,19,22,45,67,81,88,103]; EYE={ord(c) for c in 'SMBIEO'}; CAM={ord(c) for c in 'CZVk'}
rng=np.random.default_rng()          # seed not stored
def shell_side(o,y):
    return {k:np.median(y[o==k]) for k in set(o.tolist())}
def run(slope=0.,shift=0.,old=None):
    vis={}; one=tot=0; spread=[]; dd=[]
    for n in PR:
        a=np.load(f'{D}/obs/{n}.npz')['a']; i=num.index(n); a=a[(a[:,3]==0)&(a[:,4]==0)&np.isfinite(a[:,6])]
        P=[p for p in z['T'][i] if p==p]; t0=z['T0'][i]
        if t0>0 and all(abs(t0-p)>300 for p in P): P.append(t0)
        for p in P:
            for kind,S in (('eye',EYE),('cam',CAM)):
                b=a[np.isin(a[:,1],list(S))&(np.abs(a[:,0]-p-shift)<160)]
                if not len(b): continue
                d=b[:,0]-p-shift; r=np.interp(b[:,0]-shift,z['t'],z['r'][:,i]); e=np.interp(b[:,0],z['t'],z['d'][:,i])
                y=b[:,6]-5*np.log10(e)-slope*np.log10(r); s=(np.abs(d)//20).astype(int); T={}
                for k in range(8):
                    A,B=(s==k)&(d>0),(s==k)&(d<=0)
                    if A.sum()>=2 and B.sum()>=2:
                        T[k]=(shell_side(b[A,2],y[A]),shell_side(b[B,2],y[B])); dd.append(np.abs(d[A]).mean()-np.abs(d[B]).mean())
                if len(T)<2: continue
                val=np.array([np.median(list(u.values()))-np.median(list(w.values())) for u,w in T.values()])
                for u,w in T.values():
                    for x in (u,w):
                        tot+=1; one+=len(x)==1
                        if len(x)>=4: spread.append(1.4826*np.median(np.abs(np.array(list(x.values()))-np.median(list(x.values())))))
                ob=sorted({o for u,w in T.values() for o in (*u,*w)}); boots=[]
                for _ in range(60 if old is None else 0):
                    c=dict.fromkeys(ob,0)
                    for j in rng.integers(len(ob),size=len(ob)): c[ob[j]]+=1
                    q=[]
                    for u,w in T.values():
                        U=[v for o,v in u.items() for _ in range(c[o])]; W=[v for o,v in w.items() for _ in range(c[o])]
                        if U and W: q.append(np.median(U)-np.median(W))
                    if q: boots.append(np.mean(q))
                # formal error: observer scatter 0.5 in each side of each shell, observers independent
                form=np.sqrt(sum(1/len(u)+1/len(w) for u,w in T.values()))/len(T)
                vis.setdefault((n,round(p)),[]).append((val.mean(),(max(np.std(boots),.1) if old is None else old.get((n,round(p),kind),.3)),form,dict(zip(T,val)),kind))
    return vis,one/tot,np.array(spread),np.array(dd)
def join(l):
    w=np.array([x[1]**-2 for x in l]); return (w*np.array([x[0] for x in l])).sum()/w.sum(),w.sum()**-.5
if __name__=='__main__':
    v,one,sp,dd=run(); J=np.array([join(l) for l in v.values()])
    print('comets',len({k[0] for k in v}),'visits',len(v),'visits by comet',[sum(k[0]==n for k in v) for n in PR])
    print('middle size %.2f, root mean square %.2f, middle error %.2f'%(np.median(abs(J[:,0])),np.sqrt((J[:,0]**2).mean()),np.median(J[:,1])))
    print('share of shell sides with ONE observer: %.2f'%one,'; scatter between observers in one shell side, middle %.2f magnitudes'%np.median(sp))
    f=np.array([min(x[2] for x in l) for l in v.values()]); print('formal error with that scatter: middle %.2f, 90 percent below %.2f'%(np.median(f*np.median(sp)),np.quantile(f*np.median(sp),.9)))
    print('days: mean |day| after minus before inside a shell: root mean square %.1f, 90 percent of sizes below %.1f'%(np.sqrt((dd**2).mean()),np.quantile(abs(dd),.9)))
    print('size of the arrow by shell (days; number of visit-shells; root mean square; middle size)')
    al=[(k,x) for l in v.values() for q in l for k,x in q[3].items()]
    for k in range(8):
        x=np.array([b for a,b in al if a==k]); 
        if len(x): print('  %d-%d'%(20*k,20*k+20),len(x),'%.2f %.2f'%(np.sqrt((x**2).mean()),np.median(abs(x))))
    pr=[(q[3][a],q[3][b],b-a) for l in v.values() for q in l for a in q[3] for b in q[3] if b>a]; pr=np.array(pr)
    for g,w in ((1,'next shell'),(2,'two apart'),(3,'three or more apart')):
        k=pr[:,2]==g if g<3 else pr[:,2]>=3; x=pr[k]; print('  INSIDE one visit, shells',w,': n',k.sum(),' same-sign share %.2f, product over squares %.2f'%((x[:,0]*x[:,1]>0).mean(),2*(x[:,0]*x[:,1]).sum()/(x[:,:2]**2).sum()))
    old={(*k,x[4]):x[1] for k,l in v.items() for x in l}
    for nm,kw in (('distance slope 10 log r taken out inside shells',dict(slope=10.)),('passage +3 days',dict(shift=3.)),('passage -3 days',dict(shift=-3.)),('+3 days and slope out',dict(shift=3.,slope=10.)),('+1 day',dict(shift=1.))):
        u=run(old=old,**kw)[0]; k=[q for q in v if q in u]
        d=np.array([join(u[q])[0]-join(v[q])[0] for q in k]); s=np.array([join(u[q])[0] for q in u])
        print(nm,': visits',len(u),'| change of the arrow: middle size %.2f, 90 percent below %.2f, mean %.2f | new middle size %.2f rms %.2f'%(np.median(abs(d)),np.quantile(abs(d),.9),d.mean(),np.median(abs(s)),np.sqrt((s**2).mean())))
