"""Practice stations only. Does the last digit of the RAIN record know when the TEMPERATURE record of the same station jumps?
Jump: station minus the mean of its 6 nearest practice stations, 4 years after minus 4 years before each border."""
import sys,os,io,gzip,math,pickle,contextlib,numpy as np
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
M=sys.argv[1];N=int(sys.argv[2])
import hand as H
def load(f):
    P=np.zeros((61,10));S=np.zeros((2,61,12));C=np.zeros((2,61,12))
    for l in gzip.open(f,'rt'):
        p=l.split(',',6);e=p[2]
        if e not in('TMAX','TMIN','PRCP') or p[5]: continue
        y=int(p[1][:4])-1950
        if not 0<=y<61: continue
        v=int(p[3])
        if e=='PRCP':
            u=round(v/2.54)
            if 10<=u<200: P[y,u%10]+=1
        else: k=e=='TMIN';m=int(p[1][4:6])-1;S[k*1,y,m]+=v/10;C[k*1,y,m]+=1
    with np.errstate(all='ignore'):
        mm=np.where(C>=20,S/C,np.nan);import warnings;warnings.simplefilter('ignore')
        a=mm-np.nanmean(mm,axis=1,keepdims=True);g=(~np.isnan(a)).sum(2);A=np.where(g>=9,np.nanmean(a,axis=2),np.nan)
    return P,A
if __name__=='__main__':
    c=f'{M}/jump{N}.pkl'
    if os.path.exists(c): D=pickle.load(open(c,'rb'))
    else:
        with Pool(4) as p: D=p.map(load,H.fs,chunksize=8)
        pickle.dump(D,open(c,'wb'))
    print('files',len(D))
