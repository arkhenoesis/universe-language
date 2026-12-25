# Even round sheet, exact: G(z,w) = -(ln|z-w| + ln|1 - z conj(w)|)/(2 pi). Contacts pushed inside by random amounts. Does q* fall below 1?
from anglelab import *
rng=np.random.default_rng(5)
def run(m,inside,N=4000,deep=(.02,.6)):
    rd,D=plan(m);q4=list(itertools.combinations(range(m),4));lv=[];qf=[];neg=0
    for _ in range(N):
        t=np.sort(rng.uniform(0,2*np.pi,m))
        if np.diff(np.r_[t,t[0]+2*np.pi]).min()<.15:continue
        r=np.ones(m);k=rng.choice(m,inside,replace=False);r[k]=1-rng.uniform(*deep,inside);z=r*np.exp(1j*t)
        A=abs(z[:,None]-z[None]);np.fill_diagonal(A,1);d=(np.log(A)+np.log(abs(1-z[:,None]*z[None].conj())+np.eye(m)))/np.pi;np.fill_diagonal(d,0)   # up to own parts
        x=readings(d,rd)
        if x.min()<=0:neg+=1;continue
        lv.append(qstar(x,D,q4)[0].min());qf.append(qstar(x,D,[range(m)])[0][0])
    lv,qf=np.array(lv),np.array(qf);print("%d contacts, %d inside (depth %.2f-%.2f of the radius): %d cases, %d with a negative reading | least v < 0.999: %d, lowest %.3f | q* < 0.999: %d, lowest %.3f"%(m,inside,*deep,len(lv),neg,(lv<.999).sum(),lv.min(),(qf<.999).sum(),qf.min()),flush=True)
for m,i in((5,1),(5,2),(5,5),(8,1),(8,2),(8,8)):run(m,i,1200)
run(8,8,1200,(.02,.1))
