"""How well does the view from the Earth alone repeat? Reads no brightness of any test comet.
G = 5 log10 of the Earth's distance, after minus before, same shells (magnitudes). If a miss of the distance rule
made the arrows, they would be g times G; then the share that comes back would be that of G. Usage: rival.py DATADIR"""
import sys
from noise import *
for name,keep in (('practice',lambda n:n in closed-{73,17,1}),('test',lambda n:n not in closed)):
    L=[];ids=[]
    for f in sorted(glob.glob(D+'/obs/*.npz')):
        n=int(os.path.basename(f)[:-4])
        if not keep(n): continue
        g={}
        for eye in (True,False):
            for v in visits(D,n,z,eye=eye):
                if len(v['good'])>=2: g.setdefault(round(v['T']),[]).append(geo(v))
        if len(g)>=2: L.append(np.array([np.mean(x) for x in g.values()])); ids.append(n)
    x=np.concatenate(L); print(name,'comets',len(L),'visits',len(x),': root mean square of G %.2f; share of G that comes back %.2f'%(np.sqrt((x**2).mean()),habit(L)))
