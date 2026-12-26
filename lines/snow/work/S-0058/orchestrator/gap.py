"""How odd is the gap between 1998-2009 and the 23 other summers, if all 35 have one true value?
Counts by summer from the lead's own second_look.py; 12 summers drawn at random, 40,000 times; and 12 in a row.  Use: gap.py FOLDER"""
import sys,os,re,numpy as np
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'second_look.py')).read()
src=src[:src.index('    print("stations that count')]          # reading and counting only
exec(compile(src,'second_look','exec'))
c=counts(A+OLD+B); L=lambda k:np.log(f(c[k].sum(0))); Y=np.array(A+OLD+B); old=np.isin(Y,OLD); gap=L(old)-L(~old); g=np.random.default_rng(1)
z=[]
for _ in range(40000):
    k=np.zeros(35,bool); k[g.choice(35,12,replace=False)]=True; z.append(L(k)-L(~k))
z=np.array(z); print("log gap %.3f; as large with 12 random summers %.4f, either way %.4f"%(gap,np.mean(z>=gap-1e-12),np.mean(np.abs(z)>=gap-1e-12)))
m=[]
for _ in range(4000):
    p=g.permutation(35); q=c[p]; best=max(np.log(f(q[i:i+12].sum(0)))-np.log(f(np.delete(q,np.s_[i:i+12],0).sum(0))) for i in range(24)); m.append(best)
print("best 12 in a row as large: %.4f"%np.mean(np.array(m)>=gap-1e-12))
