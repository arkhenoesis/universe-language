# n directions on a circle; sum = vector sum rounded to the nearest of the n directions, length kept.
# Largest grouping gap over total size, found by search. Compare with the zip's rule (spider distance).
import numpy as np
r=np.random.default_rng(20261225)
def rnd(z,n):
    k=np.round(np.angle(z)*n/(2*np.pi));return np.abs(z)*np.exp(2j*np.pi*k/n)
def gap(a,b,c,n): 
    return abs(rnd(rnd(a+b,n)+c,n)-rnd(a+rnd(b+c,n),n))/(abs(a)+abs(b)+abs(c))
for n in (2,4,6,8,16,32,64,128,256):
    best=0;mean=0
    for rep in range(20):
        s=r.random((3,100000));k=r.integers(n,size=(3,100000));z=s*np.exp(2j*np.pi*k/n)
        g=gap(*z,n);mean+=g.mean()/20;best=max(best,g.max())
    print("kinds",n,"largest gap %.4f"%best,"times n %.2f"%(best*n),"mean times n %.3f"%(mean*n))
def add(l1,m1,l2,m2):
    same=l1==l2;return np.where(same|(m1>=m2),l1,l2),np.where(same,m1+m2,abs(m1-m2))
for n in (2,3,4,8,64):
    l=r.integers(n,size=(3,1000000));m=r.random((3,1000000))
    x=add(*add(l[0],m[0],l[1],m[1]),l[2],m[2]);y=add(l[0],m[0],*add(l[1],m[1],l[2],m[2]))
    g=np.where(x[0]==y[0],abs(x[1]-y[1]),x[1]+y[1])/m.sum(0)
    print("zip rule, kinds",n,"largest gap %.4f"%g.max(),"mean %.4f"%g.mean())
