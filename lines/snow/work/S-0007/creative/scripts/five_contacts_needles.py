# Same question as five_contacts.py, but a tiny spot may also be a metal NEEDLE: strong contrast, thin, with a direction phi.
# Then the change of d_ij is -|e.(E_i-E_j)|^2 , e = direction. Round weak spots are the mean over phi. Needles make a larger cone. Is it all of "every v>=1"?
import numpy as np, itertools
from scipy.optimize import nnls
r=np.random.default_rng(20261225)
def w(x,z,ph):
    e=np.exp(1j*ph);E=[z.imag/(z-t) for t in x];ch=lambda i,j:-np.real((E[i]-E[j])*e)**2;out=[]
    for k in range(5):
        a,b,c,d=[i for i in range(5) if i!=k];l=lambda i,j:np.log(abs(x[i]-x[j]))
        s2,s1,s3=l(a,c)+l(b,d),l(a,b)+l(c,d),l(b,c)+l(a,d);g=[np.exp(s) for s in(s2,s1,s3)]
        out.append(-(g[0]*(ch(a,c)+ch(b,d))-g[1]*(ch(a,b)+ch(c,d))-g[2]*(ch(b,c)+ch(a,d)))/(s2*g[0]-s1*g[1]-s3*g[2]))
    return np.array(out)
nr=lambda W:W/np.linalg.norm(W,axis=0)
for name,x in(("regular",np.tan(np.pi*(np.arange(5)-2)/5)),("random",np.array([-2.1,.28,.8,1.33,5.78])),("random 2",np.sort(np.tan(r.uniform(-1.4,1.4,5))))):
    N=60000;c=r.choice(x,N);z=c+np.exp(r.normal(0,2,N))*np.exp(1j*r.uniform(0,np.pi,N));W=w(x,z,r.uniform(0,np.pi,N));low=(W/np.linalg.norm(W,axis=0)).min()
    W=nr(W);B=np.linalg.svd(W[:,:3000],full_matrices=False);sv=B[1]/B[1][0];B=B[0][:,:3];print(name,"singular values",sv.round(4),"least component %.4f"%low)
    for i,j in itertools.combinations(range(5),2):
        for sg in(1,-1):
            v=B@(sg*np.cross(B[i],B[j]));v/=np.linalg.norm(v)
            if v.min()>-1e-9:
                pick=np.argsort(-(v@W))[:4000];d=nnls(W[:,pick],v)[1]
                print("   corner",v.round(3),"distance %.4f"%d)
