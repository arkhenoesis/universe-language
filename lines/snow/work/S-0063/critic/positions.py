"""Places of 34 comets as seen from the Earth, from the worker's own orbit sum (functions of ../worker/orbits.py). No brightness.
Usage: positions.py DATADIR -> DATADIR/critic/pos.npz (time, comet, vector Sun-comet, vector Earth-comet, equator)"""
import sys,os
D=sys.argv[1]; src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../worker/orbits.py')).read()
W=[2,6,10,19,22,45,67,81,88,103,4,8,11,21,24,37,41,49,62,63,68,71,118,123,144,217,26,66,116,126,154,155,185,240]
src=src.replace("if l[4]!='P' or l[5:12].strip(): continue","if l[4]!='P' or l[5:12].strip() or int(l[:4]) not in W: continue")
src=src.replace("np.savez_compressed(sys.argv[2],num=num,","np.savez_compressed(sys.argv[2],X=X[::-1],E=Ea[::-1],num=num,")
sys.argv=['x',D+'/cobs/elem_P.txt',D+'/critic/pos.npz']; exec(src)
