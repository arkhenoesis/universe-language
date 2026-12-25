"""Critic 2, S-0003. Is record point 3 true as worded? Rule: n directions in a plane, add as arrows, turn to the nearest direction
(keep the projection). Equal kinds add, 0 neutral, opposites for even n. Distance = ordinary distance in the plane.
K = largest |(x+y) - x| / |y|; failure = largest distance of the two groupings / total size. Point 3 claims failure >= 2/(2+2K+K^2)."""
import numpy as np
rng=np.random.default_rng(3)
def rnd(z,n):
    k=np.round(np.angle(z)*n/(2*np.pi)); u=np.exp(2j*np.pi*k/n); return u*np.maximum((z*u.conj()).real,0)
for n in (8,16,32,64,128,256,512):
    K=D=0
    for rep in range(40):
        m=100000; k=rng.integers(n,size=(3,m)); s=rng.exponential(size=(3,m))**rng.choice([1,2,4],size=(3,m))
        if rep%2: k[1:]=k[0]+rng.integers(-3,4,size=(2,m))
        if rep%4==3: j=n//4; k[1]=k[0]+j+rng.integers(-2,3,size=m); k[2]=k[0]-j+rng.integers(-2,3,size=m)
        x,y,z=s*np.exp(2j*np.pi*k/n)
        g=s[1]>1e-4*s[0]; K=max(K,(abs(rnd(x+y,n)-x)[g]/s[1][g]).max())   # tinier y only shows rounding of the computer
        D=max(D,(abs(rnd(rnd(x+y,n)+z,n)-rnd(x+rnd(y+z,n),n))/s.sum(0)).max())
    print('n=%4d  K = %.3f (proved: at most 2)  worst failure found %.4f, proved at most 4pi/n = %.4f;  point 3 with K=2 would need %.3f'%(n,K,D,4*np.pi/n,.2))
# the equal-kind loophole of point 5: (k,r)+(k,s) = (k,max(r,s)), different kinds pleccative
bad=0
for r in range(1,40):
    for s in range(1,40):
        t=max(r,s); bad+= abs(t-r)>s or abs(t-s)>r
print('rule "equal kinds: the larger stays", different kinds pleccative: moves by more than the own size in',bad,'cases')
