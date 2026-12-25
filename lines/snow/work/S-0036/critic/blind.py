"""Is there a trade between the learned law, the hidden path and b? Near the truth, everything free at once: 27 numbers for the pushes of the nine,
6 for trap, brake and sideways push, 3 for the push of the unseen thing, and its place at EVERY moment (two free numbers per moment; no law is asked of it).
The part of each law change that a moved hidden path can hide is taken out. What is left tells how well the film fixes the law; the rest goes into b.
Leftover size 15 mm/s^2 (as in find), one independent look per 0.05 s."""
from tools36 import *
rng=np.random.default_rng(3603); FT=k.T; S=15.
films={n:film(3,rng,b=b)[0] for n,b in (('body',1.),('glider',0.))}
print('kind | film s | weakest directions of the law (1 = as well seen as a free column) | b at the truth | spread of b from not knowing the law | path shift mm')
for n,X in films.items():
    for T in (500,1000,2000,4000,8000):
        k.T=T; out=[]
        for j in range(3):
            Y=X[:T,j]; P=Y[:,:-1]; h=Y[:,-1]; V=k.d(P,1); t=np.arange(T); off=~np.eye(9,dtype=bool)
            F=[g*off[None,:,:,None] for g in basis(P[:,:,None]-P[:,None])]; C=[f[:,:,i] for i in range(9) for f in F]
            for a in (0,1):
                for c in (0,1): z=np.zeros_like(P); z[...,c]=P[...,a]; C.append(z)
            C+=[V,np.stack([V[...,1],-V[...,0]],-1)]; hb=basis(P-h[:,None]); M=np.stack([cut(c).reshape(T,-1) for c in C+hb],-1)
            f0=cut(true(P-h[:,None])).reshape(T,-1); J=np.stack([(cut(true(P-(h+np.eye(2)[a]*1e-5)[:,None])).reshape(T,-1)-f0)/1e-5 for a in (0,1)],-1)
            G=np.linalg.solve(np.einsum('tka,tkb->tab',J,J)+1e-3*np.eye(2),np.einsum('tka,tkm->tam',J,M)); Q=M-np.einsum('tka,tam->tkm',J,G)
            w=np.sqrt((M**2).mean((0,1))); q=(Q/w)[10:-10:10]; N=np.einsum('tkm,tkn->mn',q,q); e,U=np.linalg.eigh(N/q.shape[0]/q.shape[1])
            pc=np.linalg.lstsq(np.stack([g.reshape(-1) for g in basis(P[::20]-h[::20,None])],-1),true(P[::20]-h[::20,None]).reshape(-1),rcond=None)[0]   # the true push in the three building pieces
            def b_of(d): k.push=lambda x:sum(a*g for a,g in zip(pc+d[-3:],basis(x))); r=k.judge(Y,h-np.einsum('tam,m->ta',G,d),P)[1]; k.push=true; return r
            b0=b_of(np.zeros(36)); r=[]; sh=[]
            for _ in range(12): d=(U@(rng.normal(size=36)*S/np.sqrt(np.maximum(e,1e-9)*q.shape[0]*q.shape[1])))/w; r.append(b_of(d)); sh.append(np.median(np.hypot(*np.einsum('tam,m->ta',G,d).T)))
            out.append((e[0],e[1],e[2],b0,np.std(r),np.median(sh)))
        o=np.median(out,0); print('%-6s | %4.1f | %.1e %.1e %.1e | %+.2f | %.3f | %.3f'%(n,T*k.DT,*o),flush=True)
