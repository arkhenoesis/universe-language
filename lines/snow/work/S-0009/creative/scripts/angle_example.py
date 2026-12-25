# The worked example of angles_page.md: critic 2's ring 0.3, 0.3, 30, 30, 0.3, readings -> angles -> largest m that closes, step by step as on the page.
import numpy as np
r=dict(zip(("12|34","23|45","34|51","45|12","51|23"),(0,)*5));x=np.array([.3,.3,30,30,.3]);T=x.sum();e={"12":x[0],"23":x[1],"34":x[2],"45":x[3],"51":x[4]}
for k in r:a,b=k.split("|");r[k]=e[a]*e[b]/T
print({k:round(float(v),5)for k,v in r.items()})
def angles(m):
    E=lambda R:np.exp(-np.pi*m*R);o=[]
    # quartet (1,2,i,j): A = current 12, voltage ij ; B = current 2i, voltage j1. Triangle with sides 1, E(A), E(B); wanted: angle opposite to E(B)
    for A,B in((r["12|34"],r["23|45"]+r["51|23"]),(r["12|34"]+r["45|12"],r["51|23"]),(r["45|12"],r["34|51"]+r["51|23"])):
        c=(1+E(A)**2-E(B)**2)/(2*E(A));o.append(np.degrees(np.arccos(c))if abs(c)<=1 else np.nan)
    return o                                     # angles 34, 35, 45
for m in(1,.96,.9506,.94,.9):a=angles(m);print("m=%.4f angles 34, 35, 45: %.2f %.2f %.2f ; largest minus the two others %+.2f ; sum %.2f"%(m,*a,2*max(a)-sum(a),sum(a)))
