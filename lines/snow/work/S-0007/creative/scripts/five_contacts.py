# Five contacts on the rim of an even sheet (upper half plane), one weak better spot at z anywhere. w_Q(z) = first change of ln v for each
# of the 5 quartets. All real weakly better sheets (sigma >= 1) give mixtures of these w. Are they ALL tables with every v >= 1?
import numpy as np, itertools
from scipy.optimize import linprog
r=np.random.default_rng(20261225)
def w(x,z):
    out=[];ch=lambda i,j:-((x[i]-x[j])**2)/(abs(z-x[i])**2*abs(z-x[j])**2)*z.imag**2
    for k in range(5):
        a,b,c,d=[i for i in range(5) if i!=k];l=lambda i,j:np.log(abs(x[i]-x[j]))
        s2,s1,s3=l(a,c)+l(b,d),l(a,b)+l(c,d),l(b,c)+l(a,d);e=[np.exp(s) for s in(s2,s1,s3)]
        out.append(-(e[0]*(ch(a,c)+ch(b,d))-e[1]*(ch(a,b)+ch(c,d))-e[2]*(ch(b,c)+ch(a,d)))/(s2*e[0]-s1*e[1]-s3*e[2]))
    return np.array(out)
def study(x):
    t=r.uniform(0,np.pi,40000);R=np.exp(r.normal(0,2,40000));c=r.choice(x,40000);z=c+R*np.exp(1j*t);W=w(x,z).T;n=np.linalg.norm(W,axis=1);W=W[n>1e-14*n.max()];W/=np.linalg.norm(W,axis=1)[:,None]
    s=np.linalg.svd(W,full_matrices=False);B=s[2][:3].T;rays=[]
    for i,j in itertools.combinations(range(5),2):
        y=np.cross(B[i],B[j])
        for sg in(1,-1):
            v=B@(sg*y)
            if v.min()>-1e-9*abs(v).max() and abs(v).max()>1e-12:rays.append(v/np.linalg.norm(v))
    # least angle between each extreme ray and the cone of real sheets (non-negative least squares)
    from scipy.optimize import nnls
    H=W[:6000].T
    return s[1][:5]/s[1][0],W.min(),[(np.round(v,3),nnls(H,v)[1]) for v in rays]
if __name__=="__main__":
    for name,x in(("regular",np.tan(np.pi*(np.arange(5)-2)/5)),("random",np.sort(np.tan(r.uniform(-1.4,1.4,5))))):
        sv,least,rays=study(x);print(name,"contacts",x.round(2),"| singular values",sv.round(5),"| least w %.1e"%least)
        for v,d in rays:print("   corner of 'all v>=1':",v,"distance from the real sheets %.3f"%d)
