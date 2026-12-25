# Try to break: "inclusions that conduct worse lower the number L for EVERY quartet, better ones raise it".
import io,contextlib,re,numpy as np
src=open(__file__.replace("_try_to_break","")).read().split("one=np.ones")[0].replace("N=61","N=41")
exec(src);rng=np.random.default_rng(7)
for v in(1e-6,.2,5,1e6):
    lo,hi,wrong,worst=9,0,0,0.
    for _ in range(40):
        gx=np.ones((1,N,N-1));gy=np.ones((1,N-1,N));Y,X=np.mgrid[:N,:N].astype(float)
        for _ in range(rng.integers(1,5)):
            x0,y0=rng.uniform(9,31,2);a,b=rng.uniform(1.5,8,2);t=rng.uniform(0,np.pi)
            ins=lambda X,Y:(((X-x0)*np.cos(t)+(Y-y0)*np.sin(t))/a)**2+(((Y-y0)*np.cos(t)-(X-x0)*np.sin(t))/b)**2<1
            gx[0][ins(X[:,:-1]+.5,Y[:,:-1])]=v;gy[0][ins(X[:-1],Y[:-1]+.5)]=v
        q=number(solve(gx,gy));lo=min(lo,q[0]);hi=max(hi,q[-1])
        bad=q[-1]>1.002 if v<1 else q[0]<.998
        wrong+=bad;worst=max(worst,(q[-1]-1) if v<1 else (1-q[0]))
    print("inclusions with conductance %g: L from %.3f to %.3f ; sheets with a quartet on the wrong side: %d of 40, worst by %.3f"%(v,lo,hi,wrong,worst))
