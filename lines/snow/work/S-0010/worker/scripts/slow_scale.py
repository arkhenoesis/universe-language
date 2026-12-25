# Light trial, longer: does the balance also survive the slower time 1/mass? h after more rounds, same start as watch_long.py
import sys,time
from watch_long import run
mu,k,rounds=float(sys.argv[1]),float(sys.argv[2]),[int(v) for v in sys.argv[3].split(",")];t=time.time()
print("mass %.0e error %.0e rounds"%(mu,k),rounds,":"," ".join("%.1e"%v for v in run((1,1,1),mu,k,rounds)),"  (%.0f s)"%(time.time()-t))
