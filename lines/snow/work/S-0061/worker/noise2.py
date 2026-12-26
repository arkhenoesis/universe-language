"""Practice only. Noise of the measure: the rain years of ANOTHER station are used for each station (1000 shuffles).
And: how often is there a jump over 1 degree C at a large rain change, against ordinary borders of the same stations?"""
import sys,os,io,contextlib,runpy,numpy as np
here=os.path.dirname(os.path.abspath(__file__));M,N=sys.argv[1:3]
with contextlib.redirect_stdout(io.StringIO()): F=runpy.run_path(here+'/jump2.py')
aj,G,n,xy=F['aj'],F['G'],F['n'],F['xy'];rng=np.random.default_rng(7);v=np.nanmean(aj[:,:2],axis=1);mx=np.nanmax(aj[:,:2],axis=1)
def ratio(E,V=v):
    a=[];b=[]
    for i,y in E:
        if np.isnan(V[i,y]): continue
        f=[t for t in range(61) if abs(t-y)>=6 and not np.isnan(V[i,t])]
        if len(f)>=5: a.append(V[i,y]);b.append(V[i,f].mean())
    return np.mean(a)/np.mean(b),len(a),np.array(a),np.array(b)
for cut in (25,40):
    E=[(i,int(np.nanargmax(g))) for i,g in enumerate(G) if not np.all(np.isnan(g)) and np.nanmax(g)>=cut]
    r,k,a,b=ratio(E);ys=np.array([y for _,y in E]);S=[]
    for _ in range(1000): S.append(ratio([(i,y) for (i,_),y in zip(E,rng.permutation(ys))])[0])
    cell=np.array([hash((int(xy[i][0]//5),int(xy[i][1]//5))) for i,y in E if not np.isnan(v[i,y])][:len(a)])
    print('rain change >=',cut,'n',k,'ratio',round(r,2),'| shuffled: mean',round(np.mean(S),2),'sd',round(np.std(S),3),'highest of 1000',round(max(S),2))
    U=np.unique(cell);B=[]
    if len(cell)==len(a):
        for _ in range(1000):
            z=np.concatenate([np.where(cell==c)[0] for c in rng.choice(U,len(U))]);B.append(a[z].mean()/b[z].mean())
        print('   95 of 100, squares of 5 degrees drawn',np.round(np.percentile(B,[2.5,97.5]),2),'squares',len(U))
    h=[mx[i,y]>1 for i,y in E if not np.isnan(mx[i,y])];o=[mx[i,t]>1 for i,y in E for t in range(61) if abs(t-y)>=6 and not np.isnan(mx[i,t])]
    print('   max or min jumps over 1 C: at the rain border',round(np.mean(h),3),'elsewhere, same stations',round(np.mean(o),3))
    for e0,e1 in ((1950,1983),(1984,1989),(1990,2010)):
        q=ratio([(i,y) for i,y in E if e0<=1950+y<=e1]);print('   border years',e0,e1,'n',q[1],'ratio',round(q[0],2))
