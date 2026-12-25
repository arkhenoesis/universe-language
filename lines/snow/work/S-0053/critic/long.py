"""Same rule, 23 years as in the real test, finder A stricter (step 100 nT). INVENTED data. Also pooled counts of the main test."""
import sys, numpy as np, worlds as W, second as Z
from multiprocessing import Pool
KS=['memory 2 h, luck','memory 4 h, luck','memory 4 h, wind jumps','memory 4 h, tired after an event','share 0.5','both ends loose','clock: big event, long rest','ceiling, printed model','floor, luck','floor, weak measure']
A0=W.ruleA
def one(a):
    W.ruleA=lambda b:A0(b,100); return Z.one((a[0],a[1],23))
if __name__=='__main__':
    with Pool(4) as p: np.save(sys.argv[1],np.array(p.map(one,[(k,s) for s in range(7000,7012) for k in KS],chunksize=1)))
