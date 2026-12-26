"""After the result. Is something outside every invented world, and is it a fault of the program?
1. The measured numbers beside the 276 invented cases with bridging. 2. Everything once more by other code: own reading by fixed columns,
own finder A from the words of the plan, own partial rank links by the inverse matrix. 3. Does the supply line up with AL?
4. A LOOK, no test: the same number with the depth of AL at the onset held fixed.
python3 strange.py RESULT.npz FOLDER_OF_WORLD_PARTS"""
import os,sys,glob,gzip; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, run as U, worlds_again as G
from scipy.stats import rankdata
W=U.W; O=U.O; r=np.load(sys.argv[1]); o=np.concatenate([np.load(f) for f in sorted(glob.glob(os.path.join(sys.argv[2],'part*.npy')))])
nam={1:'cut 1 h before',2:'cut 1 h after',3:'cut 2 h before',4:'cut 2 h after',5:'BACK after the last event',7:'BACK before it',11:'AHEAD inside',13:'AHEAD beyond',17:'link with power',18:'link with wait'}
print('1. number | measured | invented 80 nT: lowest, middle, highest, place of the measured (share below) | matched: the same')
for f,F in enumerate('AB'):
    real=r['all_'+F][-19:]
    for j,t in nam.items():
        s=f'{F} {t:26s} {real[j]:+.3f}'
        for g in (0,1): x=o[:,2+20*(2*g+f)+1+j]; s+=f' | {x.min():+.3f} {np.median(x):+.3f} {x.max():+.3f} {np.mean(x<real[j]):.2f}'
        print(s)
    for g,t in enumerate(('80 nT','matched')):
        x=o[:,3+20*(2*g+f):][:,:19]; m=(x[:,1]<real[1]+.02)&(x[:,3]<real[3]+.02); print(f'   {t}: invented cases with both "before" numbers as low:',sorted({(G.K[int(k)]) for k in o[m,0]}),int(m.sum()))
# 2
def raw(y):
    Q=[];b=[]
    for l in gzip.open(O.path(y),'rt'):
        p=4+4+3+3+3+3+4+4+4+7+7+6+7; B=float(l[p:p+8]); By=float(l[p+32:p+40]); Bz=float(l[p+40:p+48]); V=float(l[p+64:p+72]); a=p+8*8+4*8+7+9+6+7+7+6+48; AL=int(l[a+6:a+12])
        bad=B>9999 or By>9999 or Bz>9999 or V>99999; h=np.hypot(By,Bz); Q.append(np.nan if bad else V*B*B*(0 if h==0 else ((1-Bz/h)/2)**2)); b.append(-AL)
    return Q,b
Q2=[];b2=[]
for y in range(1998,2021):
    n=len(O.slot(O.read([l for l in gzip.open(O.path(y),'rt')]))) if y in (2002,2009) else 0
    q,x=([np.nan]*n,[0]*n) if n else raw(y); Q2+=q; b2+=x
Q2=np.array(Q2); b2=np.array(b2,float)
G2=np.isnan(Q2)
for i in range(1,len(Q2)-1):
    if G2[i] and not G2[i-1] and not G2[i+1]: Q2[i]=(Q2[i-1]+Q2[i+1])/2
on=[];last=-99
for i in range(len(b2)-24):
    if b2[i+3]-b2[i]>80 and i-last>=12 and np.mean(b2[i+3:i+9])-b2[i]>=64: on.append(i); last=i
size=[max(b2[i:i+18])-b2[i] for i in on]
def link(cols):
    P=np.linalg.inv(np.corrcoef([rankdata(c) for c in cols])); return -P[0,1]/np.sqrt(P[0,0]*P[1,1])
tot=0; txt=[]
for c in (12,24):
    T=[]
    for k in range(1,len(on)-1):
        a,m,z=on[k-1:k+2]
        if not(15+c<m-a<144 and 15+c<z-m<144) or np.isnan(Q2[a:z]).any(): continue
        T.append((size[k],Q2[a+c:m-12].sum(),Q2[m+c:z-12].sum(),Q2[m-12:m].sum(),Q2[m:m+c].sum()))
    T=np.array(T).T; be=link(T[[0,1,2,3,4]]); af=link(T[[0,2,1,3,4]]); tot+=af-be; txt.append(f'{len(T[0])} pairs before {be:+.3f} after {af:+.3f}')
print('2. other code, finder A:',len(on),'events;',*txt,f'; sum {tot:+.3f}')
# 3 and 4
Q,b,bad,gq,gb,yr=O.span(1998,2020,U.TEST); ok=bad==0
print('3. rank link of the supply with the depth of AL so many minutes later:',*[f'{5*L}: {np.corrcoef(rankdata(Q[:len(Q)-60][(k:=ok[:len(Q)-60]&ok[L:len(Q)-60+L])]),rankdata(b[L:len(Q)-60+L][k]))[0,1]:+.2f}' for L in (0,3,6,9,12,18,24,36,60)])
c=np.r_[0,np.cumsum(Q)]; R=U.R
for F in 'AB':
    ev=U.FIND[F](b); s=np.array([e[1] for e in ev])[1:-1]; t0=0;t1=0;tx=[]
    for W2 in (12,24):
        a,m,z,_,k=U.triples(bad,ev,W2); a,m,z,x=a[k],m[k],z[k],R(s[k]); C=[R(c[m]-c[m-12]),R(c[m+W2]-c[m])]; Bf,Af=R(c[m-12]-c[a+W2]),R(c[z-12]-c[m+W2]); lv=R(b[m])
        f=[U.w.pr(x,Bf,C+[Af]+e) for e in ([],[lv])]+[U.w.pr(x,Af,C+[Bf]+e) for e in ([],[lv])]; t0+=f[2]-f[0]; t1+=f[3]-f[1]
        g=lambda u,v:np.corrcoef(u,v)[0,1]; tx.append(f'cut {W2//12} h: plain links of size with supply before {g(x,Bf):+.2f}, last hour {g(x,C[0]):+.2f}, first hours after {g(x,C[1]):+.2f}, supply after {g(x,Af):+.2f}, depth at onset {g(x,lv):+.2f}; with depth held: before {f[1]:+.3f} after {f[3]:+.3f}')
    print(f'4. finder {F}:',*tx,f'sum {t0:+.3f}, with depth at onset held {t1:+.3f}',sep='\n     ')
