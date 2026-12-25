import numpy as np, sys
# toy ground: soil column + surface balance; minutes of 5. Invented data only.
def run(R, Ta0, zi, h, regional, dt=300., n=30, spin=True):
    # R absorbed (sw net + lw down); returns Ts. regional: air answers to R of the place itself
    k,C=1.0,2.0e6; dz=0.01*1.15**np.arange(n); z=np.cumsum(dz)
    T=np.full(n,288.); out=np.empty(len(R)); air=np.empty(len(R)); da=0.
    A=np.zeros((n,n)); g=k/(0.5*(dz[1:]+dz[:-1]))
    for i in range(n):
        A[i,i]=C*dz[i]/dt
        if i>0: A[i,i]+=g[i-1]; A[i,i-1]-=g[i-1]
        if i<n-1: A[i,i]+=g[i]; A[i,i+1]-=g[i]
    G0=k/(0.5*dz[0]); inv=np.linalg.inv(A+np.diag([G0]+[0]*(n-1)))
    Ts=288.
    for t in range(len(R)):
        ta=Ta0[t]+da
        for _ in range(4):
            f=R[t]-5.67e-8*Ts**4-h[t]*(Ts-ta)-G0*(Ts-T[0])
            Ts+=f/(4*5.67e-8*Ts**3+h[t]+G0)
        rhs=C*dz/dt*T; rhs[0]+=G0*Ts; T=inv@rhs
        out[t]=Ts; air[t]=ta
        if regional is not None: da+=dt*h[t]*((Ts-ta)-(regional[t]-Ta0[t]))/(1200*zi)
    return out,air
def one(seed, cold=0., zi=600., windy=0.3):
    r=np.random.default_rng(seed); D=50; N=288; t=np.arange(D*N); hr=(t%N)/12.
    clear=np.maximum(0,950*np.sin(np.pi*(hr-6)/12))*((hr>6)&(hr<18))
    Ta=288+6*np.sin(2*np.pi*(hr-9)/24)+np.repeat(np.cumsum(r.normal(0,.0,D)),N)
    # clouds: blocks with length 10 min to 5 h
    c=np.zeros(D*N); L=np.zeros(D*N); i=0
    while i<D*N:
        m=int(np.exp(r.uniform(np.log(2),np.log(60))))
        if r.random()<.45: c[i:i+m]=r.uniform(.1,.75); L[i:i+m]=r.uniform(15,75)
        i+=m
    c[-N:]=0; L[-N:]=0       # eclipse day clear
    h=25*np.exp(windy*np.repeat(r.normal(0,1,D),N)); h[-N:]=25*np.exp(windy*r.normal())
    e=np.zeros(D*N); hE=hr[-N:]; e[-N:]=0.9*np.clip(1-abs(hE-13)/1.4,0,1)
    lw=300+4.5*(Ta-288); a=.8
    noise=np.zeros(D*N)
    for j in range(1,D*N): noise[j]=.98*noise[j-1]+r.normal(0,.08)
    TaC=Ta-cold*c+noise
    S=clear*(1-c)
    Tnone,_=run(a*S+lw+L,TaC,zi,h,None)
    # eclipse: air above the region cools too (difference run)
    S2=S*(1-e); 
    base=Tnone
    Tecl,air=run(a*S2+lw+L,TaC,zi,h,np.where(np.arange(D*N)>=(D-1)*N,base,1e9*0+base)) 
    dair=air-TaC
    lw2=lw+L+4.5*dair
    Tecl,_=run(a*S2+lw2,TaC+dair,zi,h,None)
    # learn: Ts deviation from time-of-day mean on lagged input deviations (days 5..D-2)
    lags=[0,1,2,4,7,12,20,32]
    def feat(X):
        cs=np.concatenate([[0],np.cumsum(X)]); f=[]
        for u,v in zip(lags[:-1],lags[1:]):
            ii=np.arange(len(X)); f.append((cs[np.maximum(ii+1-u,0)]-cs[np.maximum(ii+1-v,0)])/(v-u))
        return np.array(f).T
    def fore(x,x2):
        tr=slice(5*N,(D-1)*N); F=feat(x); F2=feat(x2)
        sel=np.zeros(D*N,bool); sel[tr]=True; sel&=(hr>9)&(hr<16.5)
        tod=(t%N); 
        def dm(Y):
            Y=Y.copy().astype(float)
            for q in np.unique(tod[sel]): 
                w=sel&(tod==q); Y[w]-=Y[w].mean(0)
            return Y[sel]
        b=np.linalg.lstsq(dm(F),dm(Tnone+r.normal(0,.2,D*N)),rcond=None)[0]
        return ((F2-F)@b)[-N:]
    true=(Tecl-Tnone)[-N:]; w=(hE>12.6)&(hE<14)
    p1=fore(S,S2); p2=fore(a*S+lw+L,a*S2+lw2)
    return true.min(), dair[-N:].min(), true[w].mean()/p1[w].mean(), true[w].mean()/p2[w].mean()
for name,kw in dict(no_region=dict(zi=1e9),region=dict(zi=600.),region_thin=dict(zi=250.),region_300_calm=dict(zi=300.,windy=0.),none_calm=dict(zi=1e9,windy=0.),cold_clouds=dict(zi=1e9,cold=6.)).items():
    a=np.array([one(s,**kw) for s in range(12)])
    print(name,'n',len(a),'drop %.1f air %.1f | ratio sun only %.2f +- %.2f | sun+sky %.2f +- %.2f'%(a[:,0].mean(),a[:,1].mean(),a[:,2].mean(),a[:,2].std(),a[:,3].mean(),a[:,3].std()))
