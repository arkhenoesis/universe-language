"""Quick sizes for the candidates left after thinking. All data invented."""
import numpy as np
rng=np.random.default_rng(17)

print("== A. 200 m, wind straight across the home straight: the gauge says 0.0 ==")
# Keller-type runner with air drag; F and tau are the classic values, d = drag per kg
F,tau,d=12.2,0.892,0.0034
R=36.8; BEND=np.pi*R           # lane 1
def run(dist,bend,along,cross,dt=0.002):
    """wind: 'along' the home straight, 'cross' to it (plus = helps on the bend)"""
    x=v=t=0.0
    while x<dist:
        if x<bend:
            th=np.pi*(1-x/bend)      # heading: pi (away) -> 0 (home straight)
            w=along*np.cos(th)+cross*np.sin(th)
            c=along*np.sin(th)-cross*np.cos(th)
        else: w,c=along,cross
        rel=v-w
        v+=dt*(F-v/tau-d*rel*np.hypot(rel,c)); x+=v*dt; t+=dt
    return t
b100=run(100,0,0,0); print(f"check: 100 m, tail 2 m/s gains {b100-run(100,0,2,0):.3f} s (print: about 0.10)")
b200=run(200,BEND,0,0)
for V in (2,3,4,5):
    print(f"cross {V} m/s: helping bend {b200-run(200,BEND,0,V):+.3f} s, other side {b200-run(200,BEND,0,-V):+.3f} s, mean bend wind {2/np.pi*V:.1f} m/s")
print(f"for size: straight tail 2.0 (legal limit) in 200 m {b200-run(200,BEND,2,0):+.3f} s")
# power: personal means removed, race-to-race sd 0.20 s, station wind only loosely the track wind
slope=(run(200,BEND,0,-3)-run(200,BEND,0,3))/6
for keep in (0.5,0.3):
  for n in (300,1000,3000):
    hit=0
    for _ in range(400):
        st=rng.normal(0,2.5,n); tr=keep*st+rng.normal(0,1.0,n)
        y=-slope*tr+rng.normal(0,0.20,n)
        X=st-st.mean(); b=X@y/(X@X); r=y-y.mean()-b*X
        hit+= b/np.sqrt(r@r/(n-2)/(X@X))<-1.96
    print(f"power, track feels {keep:.0%} of station wind, n={n}: {hit/400:.2f}")

print("\n== B. Blinding index: zero in the placebo arm ==")
# u = share who really found out, p = share of the others who say 'drug'
for u,p in((0,.5),(.2,.5),(.2,.625),(.4,.833)):
    H=u+(1-u)*p; Fa=(1-u)*p
    print(f"found out {u:.0%}, guessers say drug {p:.0%}: index drug {2*H-1:+.2f}, placebo {1-2*Fa:+.2f}, half the sum {(H-Fa):.2f}")

print("\n== C. Network meta-analysis: bias in every placebo trial, consistency test ==")
T=5; pairs=[(0,j) for j in range(1,T)]+[(1,2),(2,3),(3,4),(1,4)]
k=6; se=.12
eff=np.array([0,.3,.3,.4,.2])
E=[p for p in pairs for _ in range(k)]
y0=np.array([eff[b]-eff[a] for a,b in E])+rng.normal(0,se,len(E))
B=np.zeros((len(E),T-1))
for i,(a,b) in enumerate(E):
    if a: B[i,a-1]-=1
    B[i,b-1]+=1
D=np.array([[p==q for q in pairs] for p in E],float)
def rss(X,y): return ((y-X@np.linalg.lstsq(X,y,rcond=None)[0])**2).sum()/se**2
for name,add in (("none",lambda a,b:0),("+0.3 in all placebo trials",lambda a,b:.3*(a==0)),
                 ("own bias for each drug",lambda a,b:[0,.5,-.2,.1,.4][b]-[0,.5,-.2,.1,.4][a]),
                 ("+0.3 in placebo trials of drug 1 only",lambda a,b:.3*((a,b)==(0,1)))):
    y=y0+np.array([add(a,b) for a,b in E])
    est=np.linalg.lstsq(B,y,rcond=None)[0]
    print(f"{name:40s} Q_inconsistency {rss(B,y)-rss(D,y):6.2f} (df {len(pairs)-T+1}), drugs vs placebo {np.round(est,2)}")

print("\n== D. Sex ratio at birth, families that balance ==")
for s in (.01,.05):
    diff=s*(1-.512)+s*.512   # after two girls up, after two boys down
    print(f"{s:.0%} of third births chosen: overall share of boys unchanged (512 per 1000), gap between family types {1000*diff:.0f} per 1000, births needed per group {int(2*.25*(2.8/diff)**2)}")

print("\n== E. Cricket toss: captains choose right half the time ==")
for right in (.5,.55):
    print(f"side of the better innings wins 58%, captains right {right:.0%}: toss winners win {right*.58+(1-right)*.42:.3f}")
