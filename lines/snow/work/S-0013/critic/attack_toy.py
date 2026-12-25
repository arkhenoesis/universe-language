# Critic's test: the worker's toy, with effects it left out. Invented weather only.
import numpy as np, sys
SB=5.67e-8
def run(R,Ta,h,stab,dt=300.,n=30):
    k,C=1.0,2.0e6; dz=0.01*1.15**np.arange(n); T=np.full(n,288.); out=np.empty(len(R))
    A=np.zeros((n,n)); g=k/(0.5*(dz[1:]+dz[:-1]))
    for i in range(n):
        A[i,i]=C*dz[i]/dt
        if i>0: A[i,i]+=g[i-1]; A[i,i-1]-=g[i-1]
        if i<n-1: A[i,i]+=g[i]; A[i,i+1]-=g[i]
    G0=k/(0.5*dz[0]); inv=np.linalg.inv(A+np.diag([G0]+[0]*(n-1))); Ts=288.
    for t in range(len(R)):
        # stab: the air carries heat away better when the ground is warmer than the air
        ht=h[t]*(1-stab+stab*1.3*(min(max(Ts-Ta[t],0.),20.)/10)**(1/3)) if stab else h[t]
        for _ in range(4):
            Ts+=(R[t]-SB*Ts**4-ht*(Ts-Ta[t])-G0*(Ts-T[0]))/(4*SB*Ts**3+ht+G0)
        rhs=C*dz/dt*T; rhs[0]+=G0*Ts; T=inv@rhs; out[t]=Ts
    return out
def one(seed,cold=0.,windy=.3,days=0.,stab=0.,wet=0.,depth=.9):
    r=np.random.default_rng(seed); D=50;N=288;t=np.arange(D*N);hr=(t%N)/12.
    clear=np.maximum(0,950*np.sin(np.pi*(hr-6)/12))*((hr>6)&(hr<18))
    a_=np.zeros(D)                       # air mass of the day: warm or cold spells, sd = days
    for d in range(1,D): a_[d]=.7*a_[d-1]+r.normal(0,days*np.sqrt(1-.49)) if days else 0.
    Ta=288+6*np.sin(2*np.pi*(hr-9)/24)+np.interp(t,np.arange(D)*N+N/2,a_)
    c=np.zeros(D*N);L=np.zeros(D*N);i=0
    while i<D*N:
        m=int(np.exp(r.uniform(np.log(2),np.log(60))))
        if r.random()<.45: c[i:i+m]=r.uniform(.1,.75); L[i:i+m]=r.uniform(15,75)
        i+=m
    c[-N:]=0;L[-N:]=0
    h=25*np.exp(windy*np.repeat(r.normal(0,1,D),N)); h[-N:]=25*np.exp(windy*r.normal())
    day=(hr>8)&(hr<17); cm=np.array([c[d*N:(d+1)*N][day[:N]].mean() for d in range(D)])
    h=h*(1+wet*np.repeat(cm/cm[:-1].mean(),N))      # cloudy days are wetter and windier
    e=np.zeros(D*N);hE=hr[-N:];e[-N:]=depth*np.clip(1-abs(hE-13)/1.4,0,1)
    lw=300+4.5*(Ta-288);a=.8;noise=np.zeros(D*N)
    for j in range(1,D*N): noise[j]=.98*noise[j-1]+r.normal(0,.08)
    TaC=Ta-cold*c+noise; S=clear*(1-c);S2=S*(1-e)
    T0=run(a*S+lw+L,TaC,h,stab); T1=run(a*S2+lw+L,TaC,h,stab)
    lags=[0,1,2,4,7,12,20,32]
    def feat(X):
        cs=np.concatenate([[0],np.cumsum(X)]);ii=np.arange(len(X))
        return np.array([(cs[np.maximum(ii+1-u,0)]-cs[np.maximum(ii+1-v,0)])/(v-u) for u,v in zip(lags[:-1],lags[1:])]).T
    sel=np.zeros(D*N,bool);sel[5*N:(D-1)*N]=True;sel&=(hr>9)&(hr<16.5);tod=t%N
    def dm(Y):
        Y=Y.copy().astype(float)
        for q in np.unique(tod[sel]):
            w=sel&(tod==q);Y[w]-=Y[w].mean(0)
        return Y[sel]
    y=dm(T0+r.normal(0,.2,D*N))
    def fore(x,x2):
        F=feat(x);b=np.linalg.lstsq(dm(F),y,rcond=None)[0];return((feat(x2)-F)@b)[-N:]
    true=(T1-T0)[-N:];w=(hE>12.6)&(hE<14)
    p1=fore(S,S2)[w].mean();p2=fore(a*S+lw+L,a*S2+lw+L)[w].mean();tr=true[w].mean()
    return true.min(),tr/p1,tr/p2,p2/p1
if __name__=='__main__':
    print('world | drop | sunlight rule | sum rule | runs won by sum rule | foretold gap (sum/sunlight - 1)')
    for name,kw in dict(as_worker={},air_mass_2K=dict(days=2.),air_mass_4K=dict(days=4.),stability=dict(stab=.6),
        wet_cloudy_days=dict(wet=.3),cold_clouds_3=dict(cold=3.),air4_stab_wet=dict(days=4.,stab=.6,wet=.3)).items():
        a=np.array([one(s,**kw) for s in range(12)]);won=(abs(a[:,2]-1)<abs(a[:,1]-1)).sum()
        print('%-16s %6.1f | %.2f +- %.2f | %.2f +- %.2f | %2d of 12 | %.2f'%(name,a[:,0].mean(),a[:,1].mean(),a[:,1].std(),a[:,2].mean(),a[:,2].std(),won,(a[:,3]-1).mean()),flush=True)
