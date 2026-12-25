import itertools,math
from fractions import Fraction
def rank(M):
  M=[list(map(Fraction,r)) for r in M];r=0
  for c in range(len(M[0])):
    p=next((i for i in range(r,len(M)) if M[i][c]),None)
    if p is None: continue
    M[r],M[p]=M[p],M[r]
    for i in range(r+1,len(M)):
      f=M[i][c]/M[r][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
    r+=1
  return r
def det(M):
  if not M: return 1
  return sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(len(M)) if M[0][j])
cnt=bad=0
for n in (2,3,4,5):
  E=list(itertools.combinations(range(n),2))
  for mask in range(1,2**len(E)):
    ed=[e for k,e in enumerate(E) if mask>>k&1]
    col={0:0};st=[0];bip=True
    while st:
      x=st.pop()
      for a,b in ed:
        for p,q in((a,b),(b,a)):
          if p==x:
            if q not in col: col[q]=1-col[x];st.append(q)
            elif col[q]==col[x]: bip=False
    if len(col)<n: continue
    M=[[int(v in e) for v in range(n)] for e in ed]; cnt+=1
    k=rank(M)
    if bip: ok=k==n-1
    else:
      g=0
      for c in itertools.combinations(M,n):
        g=math.gcd(g,abs(det([list(r) for r in c])))
        if g==1: break
      ok=k==n and g==2
    bad+=not ok
print("connected graphs",cnt,"bad",bad)
