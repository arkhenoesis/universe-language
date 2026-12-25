import sys; from sdp import *
n=int(sys.argv[1]); ex=sys.argv[2] if len(sys.argv)>2 else ''
W=words(n); m=[(v,v) for v in W]
if 'r' in ex: m+=[(v,v[::-1]) for v in words(int(ex[1])) if v!=v[::-1]]
if 's' in ex: 
    k=int(ex[-1]); m+= [(v,w) for v in words(k) for w in words(k) if len(v)+len(w)<=k]
m=list(dict.fromkeys(m)); print(n,ex,len(m)); solve(m,m,tol=1e-8)
