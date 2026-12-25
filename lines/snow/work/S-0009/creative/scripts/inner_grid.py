# Two or more contacts inside a square sheet with sigma >= 1. (a) plates and channels by hand; (b) descent on q* over 8 x 8 blocks of ln sigma in [0,6],
# contacts free to move, two inside and two on the rim first; result repeated on finer meshes.
import time;from inner_round import qst;from anglelab import Sheet,table,np
rng=np.random.default_rng(8);S={n:Sheet(n)for n in(32,64,128)}
def q(h,P,n):                                         # h blocks of ln sigma, P contacts (x,y) in units of 1/16
    k=n//len(h);return qst(table(S[n],np.exp(np.kron(h,np.ones((k,k)))),[int(S[n].I[y*n//16,x*n//16])for x,y in P]))
print("(a) q* on meshes 32, 64, 128 (law K: >= 1)")
cross=np.full((16,16),7.);cross[7:9]=0;cross[:,7:9]=0
ring=np.zeros((16,16));ring[2:14,2:14]=7;ring[4:12,4:12]=0;isl=np.zeros((16,16));line=np.full((16,16),0.);line[7:9]=7;two=np.full((16,16),7.);two[7:9]=0
for a,b in((2,2),(2,10),(10,2),(10,10)):isl[a:a+4,b:b+4]=7
comb=np.zeros((16,16));comb[:,::2]=7
Pl=[(4,4),(12,4),(4,12),(12,12)]
C={"four plates":(cross,Pl),"plates, two on the rim":(cross,[(4,4),(12,12),(16,0),(0,16)]),"in the channels":(cross,[(8,2),(8,14),(2,8),(14,8),(8,8)]),"channel ends + two in":(cross,[(8,0),(8,16),(8,5),(8,11)]),
 "channel across":(cross,[(8,0),(0,8),(8,5),(11,8)]),"four islands":(isl,Pl),"islands and between":(isl,Pl+[(8,8),(8,4),(4,8)]),"inside/outside good ring":(ring,[(8,8),(6,8),(0,8),(16,8)]),"good line":(line,[(4,8),(12,8),(8,0),(8,16)]),
 "beside good line":(line,[(8,6),(8,10),(0,8),(16,8)]),"two plates":(two,[(4,4),(12,12),(0,8),(16,8)]),"stripes":(comb,[(5,8),(9,8),(8,0),(8,16)])}
for k,(h,P)in C.items():print("  %-26s"%k,["%.4f"%q(h,P,n)for n in(32,64,128)],flush=True)
print("(b) descents")
def place(rim):
    if rim:t=int(rng.integers(64));return[(t,0),(16,t-16),(48-t,16),(0,64-t)][t//16]
    return tuple(map(int,rng.integers(1,16,2)))
ok=lambda P:min(max(abs(a[0]-b[0]),abs(a[1]-b[1]))for i,a in enumerate(P)for b in P[:i])>=2 if len(P)>1 else True
t0=time.time();out=[]
while time.time()-t0<80:
    rim=[(1,1,0,0),(1,1,0,0),(1,0,0,0),(1,1,0,0,0)][rng.integers(4)];P=[place(r)for r in rim]
    if not ok(P):continue
    h=np.where(rng.random((8,8))<.5,0.,rng.uniform(0,6,(8,8)));b=b0=q(h,P,32)
    for _ in range(160):
        g=h.copy();Q=list(P)
        if rng.random()<.3:i=int(rng.integers(len(P)));Q[i]=place(rim[i])
        else:i=rng.random((8,8))<.12;g[i]=np.where(rng.random(i.sum())<.6,rng.choice([0.,6.],i.sum()),np.clip(g[i]+rng.normal(size=i.sum()),0,6))
        if not ok(Q):continue
        v=q(g,Q,32)
        if v<b:h,P,b=g,Q,v
    out.append((b,b0,rim,h,P))
out.sort(key=lambda x:x[0]);print("  %d descents; lowest five (start -> end; same sheet on 64 and 128):"%len(out))
for b,b0,r,h,P in out[:5]:print("   %.3f -> %.5f | %.5f %.5f | rim %d of %d"%(b0,b,q(h,P,64),q(h,P,128),sum(r),len(r)),P)
print("  lowest sheet, ln sigma:");print(out[0][3].round(0).astype(int))
