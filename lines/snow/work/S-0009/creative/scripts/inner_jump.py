# Why does q* jump between meshes for "two plates"? Four contacts: law holds at q exactly if the largest pairing weight exp(pi q S/2) <= sum of the two others.
from anglelab import Sheet,table,np
from inner_round import qst
from scipy.optimize import brentq
two=np.full((16,16),7.);two[7:9]=0;P=[(4,4),(12,12),(0,8),(16,8)]
def direct(d):
    S=np.sort([d[0,1]+d[2,3],d[0,2]+d[1,3],d[0,3]+d[1,2]])*np.pi/2;f=lambda q:np.exp(-q*(S[2]-S[1]))+np.exp(-q*(S[2]-S[0]))-1
    return S/np.pi*2,(brentq(f,1e-9,1e9)if S[2]-S[1]>1e-15 else np.inf)
for n in(32,64,128):
    T=Sheet(n);d=table(T,np.exp(np.kron(two,np.ones((n//16,n//16)))),[int(T.I[y*n//16,x*n//16])for x,y in P]);s,v=direct(d)
    print(n,"pairing sums",s,"largest minus second %.2e"%(s[2]-s[1]),"direct v %.6g, eigenvalue method %.4f"%(v,qst(d)))
    for q in(1,5,7,7.02,10,30):
        L=np.exp(np.pi*q*d);np.fill_diagonal(L,0);r=1/np.sqrt(L.sum(1));print("    q=%g second eigenvalue %+.2e"%(q,np.linalg.eigvalsh(L*np.outer(r,r))[-2]),end="")
    print()
