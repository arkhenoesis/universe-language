"""Rule for 'truly silent' with the noise taken out: z = energy inside + s*phi(t)/Phi(t), t = 0.2/s (what a truly silent pulse with bell noise s shows on average when only values under 0.2 are kept).
Worlds: weak pulses only (must fail) and true silences (must pass). Then the practice stars. usage: silent_rule.py OUTDIR"""
import sys,os,glob
sys.path.append(os.path.expanduser('~/.local/lib/python3.10/site-packages'))
import numpy as np
from scipy.stats import norm
from counts import sil
g=np.random.default_rng(6)
def z(e,s,r): t=.2/s; return np.concatenate([e[i:j] for i,j in r]).mean()+s*norm.pdf(t)/norm.cdf(t)
for s in(.05,.1,.13,.16,.2):
    for kind in(.6,.9,1.2,'true'):
        v=[]
        for _ in range(100):
            e=np.exp((.35 if kind=='true' else kind)*g.standard_normal(1030))
            if kind=='true':
                q=np.zeros(1030,bool);i=0
                while i<1030: a=int(g.exponential(12))+1;b=int(g.exponential(3))+1;q[i:i+a]=1;i+=a+b
                e=e*q
            e/=e.mean();e+=s*g.standard_normal(1030);r=sil(e)
            if len(r)>=8: v.append(z(e,s,r))
        print('noise',s,'width' if kind!='true' else '',kind,'| stars',len(v),'| passes within 0.05: %d'%sum(abs(x)<.05 for x in v),'| mean z %.3f'%(np.mean(v) if v else np.nan))
n=k=0
for f in sorted(glob.glob(sys.argv[1]+'/*.npz')):
    d=np.load(f);e=d['e'];s=float(d['s']);r=sil(e)
    if len(r)>=8 and s<.16: n+=1;x=z(e,s,r);k+=abs(x)<.05;print(os.path.basename(f)[:-4],'%.3f'%s,len(r),'%.3f'%x)
print('usable at noise<0.16:',n,' truly silent:',k)
