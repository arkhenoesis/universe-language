"""write the few important models to models.npz (a,c,A,C,B,on), test the formula sqrt(9e^2+9o^2+6eo) for the patterns"""
import pickle,glob; from lab import *; from check import check
out={}; top={}
for f in ('pattern.pkl','pattern2.pkl'):
    for nm,(kw,js,b,_) in pickle.load(open(f,'rb')).items():
        on=tuple(kw['on']); key=(sum(h<3 for h in on),sum(h>2 for h in on)); n=top.get(key,(0,)*4)
        if b[1]>n[0]+1e-9: top[key]=(b[1],kw,b[3],nm)
for (e,o),(F,kw,v,nm) in sorted(top.items(),reverse=True):
    print(f"even {e} odd {o}: best F={F:.8f}  sqrt(9e^2+9o^2+6eo)={(9*e*e+9*o*o+6*e*o)**.5:.8f}  line minus F={C0+KS*(e+o)/6-F:.6f}  first found in {nm}"); out[f'pattern_{e}even_{o}odd']=(kw,v)
d=pickle.load(open('pairedge.pkl','rb')); out['pair_touching_2x4']=(d['pair s~1.5 2x4 balanced'][0],d['pair s~1.5 2x4 balanced'][2][3])
b=pickle.load(open('cont.pkl','rb'))
for i,m in b.items(): out[f'edge_P{m[2]:.3f}']=(dict(dp=m[4][0],dq=m[4][1]),m[3])
Z={}
for nm,(kw,v) in out.items():
    p=Prob(**kw); a,c,A,C,X,B,_,_=p.fg(v,False)[2]
    for k,x in zip(('a','c','A','C','B','on'),(a,c,A,C,B,np.array(p.on))): Z[nm+'/'+k]=x
np.savez_compressed('models.npz',**Z); z=np.load('models.npz'); w=0
for nm in out: g=[z[nm+'/'+k] for k in ('a','c','A','C','B','on')]; r=check(*g); w=max(w,r[2],r[3],r[4])
print(len(out),'models read back; worst violation %.0e'%w)
