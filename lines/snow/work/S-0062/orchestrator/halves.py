"""Does each star keep its own arrow?  A look, after the word.  Built on the lead's second_look.py.   Use: halves.py DATA_FOLDER worker/stars.txt
A from the first half of a star's silences against A from the second half; and from the 1st, 3rd, 5th... against the 2nd, 4th...  Rank correlation over stars; chance by pairing the halves of different stars, 20,000 times."""
import sys,os,re,numpy as np
from multiprocessing import Pool
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'second_look.py')).read(); src=src[:src.index("if __name__")]
i=src.index("    h=A.size//2; return"); src=src[:i]+"    h=A.size//2; q=np.array([(quiet[j:j+2].mean()-quiet[i-2:i].mean()) for _,i,j in S]); return os.path.basename(f)[:-4],A.size,sig,inside,A[:h].mean(),A[h:].mean(),A[::2].mean(),A[1::2].mean(),q[:h].mean(),q[h:].mean()\n"
src=re.sub(r"if len\(S\)<8: return .*","if len(S)<8: return None",src); exec(compile(src,'second_look','exec'))
rk=lambda v:np.argsort(np.argsort(v)).astype(float); cor=lambda a,b:np.corrcoef(rk(a),rk(b))[0,1]
if __name__=='__main__':
    F=sorted(sys.argv[1]+'/'+f for f in os.listdir(sys.argv[1]) if f.endswith('.npz'))
    with Pool(4) as p: R=[r for r in p.map(star,F,chunksize=4) if r]
    theirs=set(re.findall(r'J\d{4}[+-]\d{2,4}',open(sys.argv[2]).read())); odd=('J1646-6831','J1741-0840'); g=np.random.default_rng(7)
    G={"truly silent, my window":[r for r in R if r[2]<.16 and abs(r[3])<.05],"the worker's silent stars":[r for r in R if r[0] in theirs],"all usable, my window":[r for r in R if r[2]<.16]}
    for n,L in G.items():
        for m,M in ((n,L),(n+", without the two",[r for r in L if r[0] not in odd])):
            o=[]
            for a,b in ((4,5),(6,7),(8,9)):
                x,y=(np.array([r[k] for r in M]) for k in (a,b)); c=cor(x,y); z=np.array([cor(x,g.permutation(y)) for _ in range(20000)]); o.append(f"{c:+.2f} (p {(1+(z>=c).sum())/20001:.4f})")
            print(f"{m:46s} stars {len(M):3d}  first/second half {o[0]}  every other silence {o[1]}  quiet part {o[2]}")
