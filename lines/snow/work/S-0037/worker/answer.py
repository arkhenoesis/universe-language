"""S-0037: measure the answer b of the hidden thing. The finder of path and law is a COPY of the founding line's program (dust.py, hidden.py),
kept outside the repository; CODE = its folder. The law is LEARNED from the film with the hidden thing in it. The finder is told nothing about
whether the hidden thing is pushed (life=False).
b: the hidden thing's own speeding up, minus the shaking common to all, is compared with what a middle seen grain would feel at that place. 1 = gives way like a middle grain, 0 = not at all.
b is measured on found paths and, to see the best possible, on the true path."""
import os,sys
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1'); sys.dont_write_bytecode=True
import numpy as np
def tools(code): sys.path.insert(0,code); import hidden; return hidden
def table(H,X):
    Y=[]
    for tau in(8,16): H.window(tau); Y.append(H.conv(X[:,:,:2],H.dust.w2,1)[::H.ST])
    return H.Table(X,Y[1],Y[0])
def law_at(H,T,h):
    """law of the seen ones and push of the hidden one, learned with this path in the film; leftover of the seen ones, mm/s^2"""
    Hc=H.hcols(T.P,h,T.N); E=[np.concatenate([D,Hc[:,i]],2) for i,D in enumerate(T.D)]; tr=np.arange(T.N); c=H.fit(E,T.Y,T.V,tr); r=H.cm(T.Y-H.pred(E,c),T.V); return c,H.pred(E,c),np.sqrt((r**2).sum()/(2*T.V.sum()))
def answer(H,T,h):
    n=T.Y.shape[1]; c,Q,left=law_at(H,T,h); on=H.own_law(c[:,:-3],n)['on']; N=T.N; P=T.P[:len(h)]; cen=P.mean(1); q1,q2=H.quads(); w=lambda a,q:sum(qk*a[k:k+(N-1)*2+1:2] for k,qk in enumerate(q))
    u=H.cm_u(T.Y-Q,T.V); y=w(h,q2)-u; F=-H.wsum(H.push(P,h,on)[0].sum(1),N); g=h-cen; G=H.wsum(g,N); C=[F]
    for a in range(2):
        for b in range(2): z=np.zeros_like(G); z[:,b]=G[:,a]; C.append(z)
    for b in range(2): z=np.zeros_like(G); z[:,b]=1; C.append(z)
    C.append(w(g,q1)); near=np.hypot(*np.moveaxis(P-h[:,None],-1,0)).min(1); near=np.min([near[k:k+(N-1)*2+1:2] for k in range(len(q2))],0); ok=near>.35; ok[:5]=ok[-5:]=False
    A=np.stack(C,-1)[ok].reshape(-1,len(C)); yy=y[ok].reshape(-1); s=np.sqrt((A**2).mean(0)); p=np.linalg.lstsq(A/s,yy,rcond=None)[0]/s; r=yy-A@p; e=np.abs(r)<4*1.48*np.median(np.abs(r)); p=np.linalg.lstsq(A[e]/s,yy[e],rcond=None)[0]/s
    far=np.hypot(*(P-cen[:,None]).transpose(2,0,1)).max(); out=(np.hypot(*g.T)>far).mean(); return p[0],left,out
