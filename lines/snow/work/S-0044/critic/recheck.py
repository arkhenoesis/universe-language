"""Second evaluation of the complex controls (B replaced by its conjugate, see run.py) and of every saved best real model."""
import pickle,sys; from lab import *; from check import check
for f in sys.argv[1:]:
    w=0;n=0
    for nm,(kw,js,b,_) in pickle.load(open(f,'rb')).items():
        p=Prob(**kw); F,P,(a,c,A,C,X,B,_,_)=p.fg(b[3],False); F2,P2,bad,im,nr=check(a,c,A,C,B.conj(),p.on); w=max(w,abs(F-F2),abs(P-P2),bad,nr,0 if kw.get('cx') else im); n+=1
        if kw.get('cx'): print(nm,'F',round(F2,9),'P',round(P2,9),'F-line',round(over(F2,P2),6),'viol %.0e imag %.1f'%(bad,im))
    print(f,n,'models, worst mismatch or violation %.1e'%w)
