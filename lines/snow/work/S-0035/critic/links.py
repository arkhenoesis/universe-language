"""Critic: the links met on the ten drawn pages and the 17 core pages, numbers typed from the pages. Usage: python3 -I links.py"""
from math import *
def chi2sf(x,k): # even k
    return exp(-x/2)*sum((x/2)**i/factorial(i) for i in range(k//2))
print('TEN DRAWN')
v=.816497; f=lambda v:(1+3*v)/4
print('2bb69sah: post-swap fid',f(v),'(0.862) link fid',f(sqrt(v)),'(0.928); needs F=(1+3v)/4, not printed')
print('tw5zhaub: Planck/reduced = sqrt(8 pi)',sqrt(8*pi),'6.4/that',6.4/sqrt(8*pi),'(1.3)')
print('hf789bd9: 1.1+1.645*.4',1.1+1.645*.4,'(1.8); two-sided',1.1+1.96*.4, '; distance from zero',1.1/.4,'errors')
x=pi/4; print('vbre6y72: at 45 deg',sqrt(2*cos(x)/(1+cos(x))),sqrt(1-tan(x/2)**2),'(0.910); the angle is not printed')
print('CORE 17')
print('4zc8zrh9: chi2 sf(4.50,6)',chi2sf(4.5,6),'(0.61)')
print('td5uzca5: -ln(.539)/99',-log(.539)/99,'with 1.645 err',-log(.539-1.645*.005)/99,'1.96',-log(.539-1.96*.005)/99,'(0.0064)')
print('ahgnp3jg: sqrt(7.6605/6sqrt2)',sqrt(7.6605/(6*sqrt(2))),'(0.9502)')
print('5etcvs9c: 0 of 5 limit',1-.05**.2,'(45 percent)')
print('7r3kva29: ',.985**3/sqrt(2)/(pi/6),'(1.29)')
print('gm7mcakq: ',[round(2**((1-N)/N),4) for N in (2,3,4)])
print('bz62s7n6: (18+6)/2',12)
print('bw79ry4v: ',1.2-1.96*2.5,1.2+1.96*2.5,'(-3.7, 6.1); sum of weights',.674+.326)
print('rg3ge7rj: |x|^p, p=2.01, three equal parts',3**(.5-1/2.01)-1,'two',2**(.5-1/2.01)-1,'(0.3 percent)')
print('93qktk6e: exp((28.4-12.5)/2)',exp((28.4-12.5)/2),'widest rounding',exp((28.45-12.45)/2),'(7,700)')
print('s5ce7tdu: L from L^-3=7e-6',(7e-6)**(-1/3))
print('BESIDE THE POOL, found by scan.py')
from itertools import product
def comb(a,ea,b,eb): w,u=1/ea**2,1/eb**2; return (a*w+b*u)/(w+u),(w+u)**-.5
m,e=comb(384,139,358,55); h=(-.5,0,.5)
r=[comb(384+i,139+j,358+k,55+l)[0] for i,j,k,l in product(h,repeat=4)]
print('qq447zj3: weighted mean',round(m,1),'+-',round(e,1),'allowed',round(min(r),1),'to',round(max(r),1),'(365 +- 51); sigma against 786 +- 78: with 365',round((786-365)/hypot(78,51),2),'with that mean',round((786-m)/hypot(78,e),2),'(4.6)')
zz=[(786+i-365-j)/hypot(78+k,51+l) for i,j,k,l in product(h,repeat=4)]; print('  sigma with 365, all roundings',round(min(zz),2),'to',round(max(zz),2))
print('8c9gdyh6: 786 +- 78 against 358 +- 55',round((786-358)/hypot(78,55),2),'(4.5)')
