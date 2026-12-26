# counts only: in how many practice stands have at least eight trees two or more cores?
import sys,glob; sys.path.insert(0,sys.argv[2]); from rings import *
k=[]
for f in sorted(glob.glob(sys.argv[1]+"/practice/*.rwl")):
    if stand(f)[0] is None: continue
    t={}
    for c in load(f): t.setdefault(c[:-1],[]).append(c)
    k.append(sum(len(v)>1 for v in t.values()))
print("usable practice stands",len(k),"with eight or more trees of two cores",sum(x>=8 for x in k),"trees with two cores in all",sum(k))
