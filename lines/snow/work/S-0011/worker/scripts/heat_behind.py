# Two hidden states, blind record: how much heat hides behind a small push misfit? u = (e^(c/2), e^(-c/2)), d = the same backwards, share 1/2.
from engine import *
T=np.linspace(.02,15,120)
def line(c,K,s):
    u=np.exp([c/2,-c/2]);d=u[::-1].copy();q=two(u,d,s*np.array([[K,1.],[1.,K]]));W=build(*q);p=rest(W);J=current(u,d,p)[0];m=p[2]+p[3];M=formula(*q,.5,T)/(m-m*m);t=1e-3
    jumps=2*u@p[:2];print("c %.3f drive %6g speed %5g | J %.4f heat per switch jump %.4f | largest misfit / variance %.2e | start: misfit/t^2 = %.5f, by hand -J sinh(c/2) = %.5f"%(c,K,s,J,heat(W,p)/jumps,np.abs(M).max(),formula(*q,.5,(t,))[0]/t**2,-J*np.sinh(c/2)))
for c in(1,.3,.1,.01,.001):line(c,20.,1.)
print("stronger drive");[line(.1,K,1.) for K in(1.5,5,100,1e4,1e6)]
print("faster hidden part");[line(1,20.,s) for s in(.1,1,10,100,1000)]
