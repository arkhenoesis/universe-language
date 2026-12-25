"""1. What does b measure? Unseen grains of other charge and mass; law of the nine known up to 5 percent, as in kill_step.py.
2. The exact blindness: the path of a true body is played back as a hill that nobody can push.
3. A glider that reaches as far as a body."""
from tools36 import *
rng=np.random.default_rng(int(args[0]) if args else 3601); B=4
def run(name,**a):
    X,_=film(B,rng,**a); r=[]
    for j in range(B):
        P=X[:,j,:-1]+rng.normal(0,.003,X[:,j,:-1].shape); h=k.find(P,rng); l,b=k.judge(X[:,j],h,P); l2,b2=k.judge(X[:,j],X[:,j,-1],P); r.append((np.median(np.hypot(*(h-X[:,j,-1]).T)),b,b2,np.sqrt((X[:,j,-1]**2).sum(-1).mean())))
    r=np.array(r); print('%-44s| reach %.2f mm | path off %.2f mm | b, found path %+.2f (%+.2f to %+.2f) | b, true path %+.2f'%(name,r[:,3].mean(),np.median(r[:,0]),np.median(r[:,1]),r[:,1].min(),r[:,1].max(),np.median(r[:,2])),flush=True)
run('like a seen grain (charge 1, mass 1)')
run('charge 1, mass 4',b=.25)
run('charge 1, mass 10',b=.1)
run('charge 2, mass 2',s=2,b=1)
run('radius x0.7 (charge .7, mass .34)',s=.7,b=.7/.343)
run('radius x1.5 (charge 1.5, mass 3.4)',s=1.5,b=1.5/3.375)
run('radius x2 (charge 2, mass 8)',s=2,b=.25)
run('glider',b=0.)
run('glider, charge 2',s=2,b=0.)
run('glider in a weaker trap (0.37)',b=0.,w=.37)
A,p=film(2,np.random.default_rng(5),T=2000); C,_=film(2,np.random.default_rng(5),b=0.,replay=p,T=2000)
print('playback of a body as a hill: largest difference of the nine seen paths %.1e mm'%np.abs(A[:,:,:-1]-C[:,:,:-1]).max())
