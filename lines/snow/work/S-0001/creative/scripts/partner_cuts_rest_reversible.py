import numpy as np
r=np.random.default_rng(1)
def rand(d,k): 
  a=r.normal(size=(d,k))+1j*r.normal(size=(d,k)); return a
def imp(M): return 1-np.linalg.svd(M,compute_uv=False)[0]**2
# 1) 1-lmax(rho) >= Q(v), mixed 3 parts dims 2,2,3 with environment e
worst=9;viol=0;pos=0
for t in range(20000):
  e=r.integers(1,5); 
  psi=np.zeros((2,2,3,e),complex); psi[0,0,0,0]=1
  psi=psi+r.choice([.1,.3,1,3])*(r.normal(size=psi.shape)+1j*r.normal(size=psi.shape))*(r.random(psi.shape)<r.choice([.1,.3,1]))
  psi/=np.linalg.norm(psi)
  v=[imp(np.moveaxis(psi,i,0).reshape(psi.shape[i],-1)) for i in range(3)]
  g=imp(psi.reshape(-1,e)); q=max(0,2*max(v)-sum(v)); pos+=q>1e-9
  worst=min(worst,g-q); viol+=g<q-1e-10
print("bound: trials 20000, Q>0 in",pos,"violations",viol,"min margin",worst)
# 2) is v(A xor B)<=v(A)+v(B)? 4 cells
def F(x,d):
  n=d**4; p=(x[:n]+1j*x[n:]).reshape((d,)*4); p=p/np.linalg.norm(p)
  a=imp(p.reshape(d*d,-1)); b=imp(p.transpose(1,2,0,3).reshape(d*d,-1)); c=imp(p.transpose(0,2,1,3).reshape(d*d,-1))
  return c-a-b,(a,b,c)
import time
for d in (2,3):
  best=(-9,)
  t0=time.time()
  while time.time()-t0<22:
    n=d**4; x=r.normal(size=2*n)*r.choice([.05,.3,1]); x[0]+=r.choice([0,1]); f,i=F(x,d); s=.3*np.linalg.norm(x)/np.sqrt(2*n)
    for k in range(4000):
      y=x+s*r.normal(size=2*n)*(r.random(2*n)<.3); g,j=F(y,d)
      if g>f: x,f,i=y,g,j; s*=1.2
      else: s*=.97
      if s<1e-7: break
    if f>best[0]: best=(f,i)
  print("d",d,"best v(AxorB)-v(A)-v(B)",best)
# 3) rest-only world with fair random signs
for n in (2,3,4):
  l=np.zeros(4000,int);m=np.zeros(4000,int);out=[]
  for t in range(1,4001):
    s=r.integers(n,size=4000); same=(l==s)|(m==0)
    l=np.where(m==0,s,l); m=np.where(same,m+1,m-1)
    if t in(250,1000,4000): out.append((t,round(float(m.mean()),3)))
  print("signs",n,"mean rest",out)
# 4) reversible: dvi = -k vi(S-vi)+ (n-1)*eps ; excess survival
for n in (2,3):
  v=np.array([1.]+[.2]*(n-1)); o=[]
  for t in range(1,400001):
    v=v+.01*(-v*(v.sum()-v)+(n-1)*1e-3)
    if t in(1000,20000,400000): o.append((t*.01,v.round(4).tolist()))
  print("reversible",n,o)
