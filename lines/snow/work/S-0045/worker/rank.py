# rank of the optimal moment matrix at level 3 (words A_u C_w, |u|=|w|<=3); a flat extension would give a true model
import numpy as np, cvxpy as cp
from level4 import *
def opt(b):
    idx,ops=build(b); m=cp.Variable(len(idx)); con=[cp.reshape(P@m,(n,n),order='F')>>0 for n,P in ops if n]
    pr=cp.Problem(cp.Maximize(m[idx[key(((0,),(0,)))]]+2*m[idx[key(((1,),(1,)))]]),con+[m[idx[((),())]]==1]+[m[i]+m[j]==0 for i,j in zero_rel(idx)])
    pr.solve(solver='CLARABEL'); M=np.zeros((len(b),)*2)
    for i,(u,w) in enumerate(b):
        for j,(u2,w2) in enumerate(b): M[i,j]=m.value[idx[key((red(rev(u)+u2),red(rev(w)+w2)))]]
    return pr.value,M,m.value,idx
v,M,m,idx=opt(basis(3)); b=basis(3); print(v)
print('level 3 eigenvalues',np.round(np.linalg.eigvalsh(M)[::-1][:40],5))
s=[i for i,x in enumerate(b) if len(x[0])<=2]; print('level 2 part',np.round(np.linalg.eigvalsh(M[np.ix_(s,s)])[::-1],5))
for k,i in sorted(idx.items(),key=lambda z:len(z[0][0])+len(z[0][1])):
    if len(k[0])+len(k[1])<=6: print(k,round(m[i],5))
