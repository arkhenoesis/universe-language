"""Added after the result was seen. Two entries whose tracks run side by side: is the gap ALONG the flight much longer than the gap ACROSS it?
Pieces of a broken pebble lie in any direction: gap along = |cos|, across = |sin| of a random angle. One meteor timed by two clocks: across = error of place, along = error of clock x speed."""
import sys,glob,os,numpy as np
from second_look import *
L=[];X=[]
for p in sorted(glob.glob(os.path.join(sys.argv[1],'0*.csv'))):
    d,s=load(p); t=(d[:,0]-d[0,0])*86400; i,j=pairs(t,2.); D=track_distance(d,i,j); k=D<5; i,j,D=i[k],j[k],D[k]
    # time at the same height, not at the begin: speed from the track itself
    v=(d[i,3]+d[j,3])/2; cosz=np.clip((d[i,8]-d[i,11])/np.maximum(np.linalg.norm(xyz(d[i,6],d[i,7],d[i,8])-xyz(d[i,9],d[i,10],d[i,11]),axis=1),1e-6),.05,1)
    dt=(t[j]-t[i])+((d[j,8]-d[i,8])/(v*cosz)); L.append(np.abs(dt)*v); X.append(D)
L=np.concatenate(L); X=np.concatenate(X)
print("pairs below 5 km across:",len(L)); print("median gap along the flight %.1f km, across %.2f km"%(np.median(L),np.median(X)))
r=np.random.default_rng(1).normal(size=(10**6,3)); al=np.abs(r[:,0]); ac=np.hypot(r[:,1],r[:,2])
for q in (3,10,30): print("gap along more than %2d times the gap across: seen %.3f, pieces in random directions %.4f"%(q,np.mean(L>q*X),np.mean(al>q*ac)))
