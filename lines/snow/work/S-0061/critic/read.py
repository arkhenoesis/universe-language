"""Critic, S-0061. Own reader. PRACTICE stations only (the 811 files on disk). Counts per station and year, kept apart by source flag.
Use: python3 read.py MATERIAL"""
import sys,os,gzip,numpy as np
from multiprocessing import Pool
M=sys.argv[1];SRC='067HKX';NS=len(SRC)+1
def one(f):
    P=np.zeros((NS,61,10),np.int32)      # rain digits 0.10 to 1.99 inch
    A=np.zeros((61,),np.int32)           # rain days over 0
    S=np.zeros((NS,2,61,12));C=np.zeros((NS,2,61,12),np.int32)
    HR=np.zeros((2,61,25),np.int32)      # hour of reading, rain and maximum; 24 = none given
    with gzip.open(f,'rt') as g:
        for l in g:
            y=int(l[12:16])-1950
            if y<0 or y>60: continue
            e=l[21:25]
            if e not in('PRCP','TMAX','TMIN'): continue
            q=l.rstrip('\n').split(',')
            if q[5]: continue
            s=SRC.find(q[6]) if q[6] else -1
            if s<0: s=NS-1
            v=int(q[3])
            if e=='PRCP':
                if v>0: A[y]+=1
                u=int(v/2.54+.5)
                if 10<=u<=199: P[s,y,u%10]+=1
                HR[0,y,int(q[7][:2])%24 if q[7] else 24]+=1
            else:
                k=0 if e=='TMAX' else 1;m=int(l[16:18])-1
                S[s,k,y,m]+=v/10;C[s,k,y,m]+=1
                if k==0: HR[1,y,int(q[7][:2])%24 if q[7] else 24]+=1
    return P,A,S,C,HR
if __name__=='__main__':
    d=M+'/ghcn/';F=sorted(os.listdir(d));assert len(F)==811
    with Pool(4) as p: R=p.map(one,[d+f for f in F],chunksize=8)
    np.savez_compressed(M+'/critic/counts.npz',ids=np.array([f[:11] for f in F]),**{k:np.array([r[i] for r in R]) for i,k in enumerate(('P','A','S','C','HR'))})
    P=sum(r[0] for r in R);C=sum(r[3] for r in R)
    print('files',len(F));print('source flags',list(SRC)+['other'],'rain days by source',P.sum((1,2)).tolist(),'max+min days by source',C.sum((1,2,3)).tolist())
