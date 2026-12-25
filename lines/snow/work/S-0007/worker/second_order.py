# Second order in a small Hall part. rho_xx = 1, rho_xy = t*h(x), t small. Contacts at the corners of a rectangle
# (every quartet on every sheet is one of these, by a conformal map; rho_xx and rho_xy are kept by such maps).
# w_i = stream function with value 1 on side i, 0 on the others. R_a = -Z(w1,w3), R_b = -Z(w2,w4).
# 1/v = 1 + t^2 * c * N(h) + ..., c > 0, N(h) = -[ L <P(h J grad w1), P(h J grad w3)> + (1-L) <P(h J grad w2), P(h J grad w4)> ],
# P = projection on gradients of functions that vanish on the rim, L = exp(-pi R_a).
# Lower half of H at second order: N(h) >= 0 for all h. Upper half: N(h) <= max (h-c)^2 * W, W = integral of weight s2.
# Weight s2 = -[L grad w1.grad w3 + (1-L) grad w2.grad w4]  (>= 0 by S-0006). Stronger guess: N(h) <= integral s2 h^2.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl, scipy.linalg as la
def mesh(nx,ny,a):
    I=np.arange((nx+1)*(ny+1)).reshape(ny+1,nx+1);dx,dy=a/nx,1/ny;T=[]
    X=np.tile(np.arange(nx+1)*dx,(ny+1,1)).ravel();Y=np.repeat(np.arange(ny+1)*dy,nx+1)
    for j in range(ny):
        for i in range(nx):
            p,q,r,s=I[j,i],I[j,i+1],I[j+1,i+1],I[j+1,i]
            T+=[(p,q,r),(p,r,s)] if (i<nx/2)==(j<ny/2) else [(p,q,s),(q,r,s)]
    T=np.array(T);x,y=X[T],Y[T];A=((x[:,1]-x[:,0])*(y[:,2]-y[:,0])-(x[:,2]-x[:,0])*(y[:,1]-y[:,0]))/2
    gx=np.stack([y[:,1]-y[:,2],y[:,2]-y[:,0],y[:,0]-y[:,1]],1)/(2*A[:,None]);gy=np.stack([x[:,2]-x[:,1],x[:,0]-x[:,2],x[:,1]-x[:,0]],1)/(2*A[:,None])
    m=len(T);r=np.repeat(np.arange(m),3);Gx=sp.csr_matrix((gx.ravel(),(r,T.ravel())),(m,len(X)));Gy=sp.csr_matrix((gy.ravel(),(r,T.ravel())),(m,len(X)))
    return I,Gx,Gy,A
def setup(nx,ny,a):
    I,Gx,Gy,A=mesh(nx,ny,a);D=sp.diags(A);K=(Gx.T@D@Gx+Gy.T@D@Gy).tocsc();N=K.shape[0]
    side=[I[0,:],I[:,-1],I[-1,:],I[:,0]];rim=np.unique(np.concatenate(side));inn=np.setdiff1d(np.arange(N),rim);w=[]
    lu=sl.splu(K[inn][:,inn])
    for s in side:
        u=np.zeros(N);u[s]=1
        for c in(I[0,0],I[0,-1],I[-1,-1],I[-1,0]):u[c]=.5 if c in s else 0
        u[inn]=lu.solve(-(K[inn][:,rim]@u[rim]));w.append(u)
    return I,Gx,Gy,A,K,inn,lu,w
def forms(nx,ny,a):
    I,Gx,Gy,A,K,inn,lu,w=setup(nx,ny,a)
    Ra,Rb=-w[0]@(K@w[2]),-w[1]@(K@w[3]);L=np.exp(-np.pi*Ra);L=L/(L+np.exp(-np.pi*Rb))
    g=[(Gx@u,Gy@u) for u in w];Gi=(Gx[:,inn],Gy[:,inn])
    # b_i[node,triangle] = integral grad phi . (h J grad w_i)
    b=[(Gi[0].T@sp.diags(-A*gy)+Gi[1].T@sp.diags(A*gx)).toarray() for gx,gy in g]
    Sol=[lu.solve(x) for x in b];M=-(L*(b[0].T@Sol[2])+(1-L)*(b[1].T@Sol[3]));M=(M+M.T)/2
    s2=-(L*(g[0][0]*g[2][0]+g[0][1]*g[2][1])+(1-L)*(g[1][0]*g[3][0]+g[1][1]*g[3][1]))
    return M,s2,A,Ra,Rb,L
if __name__=="__main__":
    for a in(1,2,4):
        for n in(8,16,24):
            nx=int(n*a) if a<4 else int(n*a//2);ny=n;M,s2,A,Ra,Rb,L=forms(nx,ny,a);W=s2*A
            if W.min()>0:
                e=la.eigvalsh(M,np.diag(W));q="eigenvalues against weight: least %.5f, next %.5f, %.5f; largest %.5f"%(e[0],e[1],e[2],e[-1])
            else:e=la.eigvalsh(M/np.sqrt(np.outer(A,A)));q="weight has minus %.2e; plain eigenvalues least %.5f largest %.5f"%(s2.min(),e[0],e[-1])
            print("a=%g n=%d: exp sum %.5f L=%.4f; |M.1| %.1e; %s"%(a,n,np.exp(-np.pi*Ra)+np.exp(-np.pi*Rb),L,abs(M.sum(1)).max(),q),flush=True)
