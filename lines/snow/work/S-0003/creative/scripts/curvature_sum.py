# Symmetric sum a+b := twice the midpoint, seen from a base point, in a plane of curvature -t^2.
# t=0: vectors. t -> infinity: should become the zip's rule (different directions cancel, larger keeps the rest).
# Note: the last printed gap line of the zip is for the sizes used here. Repeated sums: see nested_limit.py.
from mpmath import mp,mpf,cosh,sinh,acosh,cos,sin,pi,sqrt,atan2,log
import random
mp.dps=700
def pt(a,t): r,th=a; return (cosh(t*r),sinh(t*r)*cos(th),sinh(t*r)*sin(th))
def add(a,b,t):
    if t==0:
        x=a[0]*cos(a[1])+b[0]*cos(b[1]);y=a[0]*sin(a[1])+b[0]*sin(b[1]);return (sqrt(x*x+y*y),atan2(y,x))
    X,Y=pt(a,t),pt(b,t);S=[p+q for p,q in zip(X,Y)];M=sqrt(S[0]**2-S[1]**2-S[2]**2)
    return (2*acosh(max(mpf(1),S[0]/M))/t,atan2(S[2],S[1]))
def dist(a,b,t):
    if t==0: return sqrt((a[0]*cos(a[1])-b[0]*cos(b[1]))**2+(a[0]*sin(a[1])-b[0]*sin(b[1]))**2)
    X,Y=pt(a,t),pt(b,t);return acosh(max(mpf(1),X[0]*Y[0]-X[1]*Y[1]-X[2]*Y[2]))/t
A=(mpf(1),mpf(0));B=(mpf(1)*6/10,2*pi/3);C=(mpf(8)/10,4*pi/3)
print("sizes 1, 0.6, 0.8 in three directions 120 degrees apart. zip: |a+b| = 0.4, turn 0")
for t in (0,mpf(1)/10,mpf(3)/10,1,3,10,30,100,300):
    s=add(A,B,t);L=add(s,C,t);Rr=add(A,add(B,C,t),t);S=A[0]+B[0]+C[0]
    print("t",mp.nstr(mpf(t),3),"|a+b|",mp.nstr(s[0],5),"direction (deg)",mp.nstr(s[1]*180/pi,4),"grouping gap/total",mp.nstr(dist(L,Rr,t)/S,4),"gap/(total t^2)",mp.nstr(dist(L,Rr,t)/S/t**2,4) if t else "")
print("zip value of the gap: (a+b)+c = 0.4 on ray c; a+(b+c) = 0.8 on ray a; distance 1.2, over total 2.4 = 0.5")
print("two equal masses, angle th: rapidity of the common rest frame against (r-s)/2 - ln sin(th/2)")
for th in (pi,2*pi/3,pi/2):
    s=add((mpf(12),mpf(0)),(mpf(8),th),1)[0]/2;print(mp.nstr(th*180/pi,4),mp.nstr(s,6),mp.nstr(2-log(sin(th/2)),6))
print("proton-lead beams, half the rest of the rapidities: 0.5 ln(208/82) =",mp.nstr(log(mpf(208)/82)/2,5))
