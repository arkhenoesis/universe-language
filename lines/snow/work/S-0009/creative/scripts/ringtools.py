# Tools for round sheets of rings; used by right_condition.py and mean_resistivity.py
import numpy as np
from numpy.fft import rfft,irfft
J=600;kk=np.arange(1,J+1)
def P(r,s,nmax=60):
    q=np.full(J,s[0],float);rr=list(r)+[1.]
    for i in range(1,len(s)):
        x=np.exp(2*kk*np.log(rr[i-1]/rr[i]));m=(s[i]-q)/(s[i]+q);q=s[i]*(1-m*x)/(1+m*x)
    c=np.r_[0,-1/(kk*q)]*np.arange(J+1);al=np.zeros(J+1);al[0]=1
    for n in range(1,J+1):al[n]=c[1:n+1]@al[n-1::-1][:n]/n
    F=rfft(al,4*(J+1));return irfft(abs(F)**2,4*(J+1))[:nmax+1]
I=lambda n,t:t**(n-1)/(n-1)-2*t**n/n+t**(n+1)/(n+1)      # integral of t^(n-2)(1-t)^2
def M(r,f,n):t=np.r_[0,np.array(r)**2,1];return sum(f[i]*(I(n,t[i+1])-I(n,t[i]))for i in range(len(f)))
ns=np.arange(2,41);rng=np.random.default_rng(12)
