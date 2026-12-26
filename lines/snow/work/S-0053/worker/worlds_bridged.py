"""The critic's INVENTED worlds, 21 years, true pattern of gaps of the practice years, single missing steps bridged (plan_change.md).
Each case is named twice: at 80 nT, and with a step that gives as many events as the Earth (1188 and 1122 a year). Fresh numbers (seeds from 9100).
python3 worlds_bridged.py run DIR   (saves parts, goes on where it stopped)   |   python3 worlds_bridged.py show DIR"""
import os,sys,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, worlds_again as G, worlds_matched as M
from multiprocessing import Pool
from scipy.stats import beta
W=G.W; O=G.U.O; K=G.K; EACH=dict(K=60,F=15,C=15,M=5,N=4,S=4,L=12); MASK=None
def one(a):
    i,seed=a; d=W.make(K[i],seed,G.Y); n=len(d['b']); m=np.resize(MASK,n)>0; Q=O.bridge(np.where(m,np.nan,d['Q'])); bad=np.isnan(Q).astype(float); Q=np.where(bad>0,0,Q); out=[i,seed]
    for matched in (0,1):
        for rule,goal in zip((W.ruleA,W.ruleB),M.GOAL):
            ev=M.fit(rule,d['b'],goal) if matched else rule(d['b'],80); out+=[len(ev)/G.Y,*G.U.core(Q,bad,d['b'],ev)]
    return out
def share(k):
    n=len(k); s=int(k.sum()); lo=beta.ppf(.025,s,n-s+1) if s else 0; hi=beta.ppf(.975,s+1,n-s) if s<n else 1; return f'{100*s/n:3.0f} ({100*lo:2.0f} to {100*hi:3.0f})'
def show(folder):
    o=np.concatenate([np.load(f) for f in sorted(glob.glob(os.path.join(folder,'part*.npy')))])
    for g,t in enumerate(('80 nT','as many events as on the Earth')):
        y=np.column_stack([o[:,:2]]+[o[:,2+20*(2*g+f):22+20*(2*g+f)] for f in (0,0,1,1)])      # the layout of worlds_again.names
        print(f'\n{t}. Shares of 100 cases with 95 percent range. cases | events a year A, B | pairs a year, cut 2 h, A, B | median sum A, B | ceiling | floor | floor and BACK | ceiling and AHEAD | opposite names')
        for lab in [*'NMSLKCF',*K]:
            x=y[[K[int(i)]==lab or W.KINDS[K[int(i)]]==lab for i in y[:,0]]]
            if not len(x): continue
            P,S,ce,fl,bk,ah,op=G.names(x,0)
            print(f'{"ALL OF KIND "+lab if len(lab)==1 else lab:44s} {len(x):3d} | {np.median(P[0][:,0]):4.0f} {np.median(P[1][:,0]):4.0f} | {np.median(P[0][:,1])/G.Y:3.0f} {np.median(P[1][:,1])/G.Y:3.0f} | {np.median(S[0]):+.2f} {np.median(S[1]):+.2f} | {share(ce)} | {share(fl)} | {share(fl&bk)} | {share(ce&ah)} | {op.sum()}')
if __name__=='__main__':
    if sys.argv[1]=='show': show(sys.argv[2]); sys.exit()
    MASK=np.concatenate([np.isnan(q)|np.isnan(b) for q,b in map(O.year,G.U.PRACTICE)]).astype(float); os.makedirs(sys.argv[2],exist_ok=True)
    todo=[(i,9100+s) for s in range(60) for i,k in enumerate(K) if s<EACH[W.KINDS[k]]]; print(len(todo),'cases')
    with Pool(3) as p:
        for j in range(0,len(todo),24):
            f=os.path.join(sys.argv[2],f'part{j:03d}.npy')
            if os.path.exists(f): continue
            r=np.array(p.map(one,todo[j:j+24],chunksize=1)); np.save(f+'.tmp.npy',r); os.replace(f+'.tmp.npy',f); print(j+len(r),flush=True)
