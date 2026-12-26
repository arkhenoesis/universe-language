"""Critic: 3. what changes with the digits; 6. numbers for users. Practice only."""
import sys,numpy as np
from lib import *
M=sys.argv[1];Z=np.load(M+'/critic/counts.npz');ids=Z['ids'];xy=places(M,ids);n=len(ids);rng=np.random.default_rng(4);T=np.arange(NY)
P=Z['P'].sum(1);A=yearly(Z['S'].sum(1),Z['C'].sum(1));nb,_=near(xy);J=jump(A,nb);aj=np.abs(J);V=np.nanmean(aj,1);X=np.nanmax(aj,1);G=border(P);i,y=pick(G,25)
def line(nm,i,y,U=V):
    if len(i)<8: print(f'  {nm}: n {len(i)} too few');return
    v,o,ii,_=pairs(U,i,y);b,u=draw(v,o,cells(xy[ii],5),rng);x=X[i,y];x=x[~np.isnan(x)]
    print(f'  {nm}: marks {len(i)}, used {len(v)}, K {v.mean()/o.mean():.2f} ({np.percentile(b,2.5):.2f} to {np.percentile(b,97.5):.2f}), over 1 C {100*np.mean(x>1):.0f}')
print('--- source flag, 1950 to 2010');s=Z['P'].sum((2,3));print(' rain days with flag 0:',round(s[:,0].sum()/s.sum(),4),'| stations with any border year of another flag over 10 percent:',int(((Z['P'].sum(3)[:,1:].sum(1)/np.maximum(P.sum(2),1))>.1).any(1).sum()))
P0=Z['P'][:,0];A0=yearly(Z['S'][:,0],Z['C'][:,0]);J0=np.nanmean(np.abs(jump(A0,nb)),1);G0=border(P0);a,b=pick(G0,25);line('only days of flag 0, all numbers',a,b,J0)
print('--- hour of reading');H=Z['HR'];g=H[...,:24].sum(-1)/np.maximum(H.sum(-1),1);print(' share of station years with the hour given for 90 percent of days: rain',round((g[:,0]>.9).mean(),2),'maximum',round((g[:,1]>.9).mean(),2),'| maximum by ten years',[round((g[:,1,k:k+10]>.9).mean(),2) for k in range(0,60,10)])
def hours(k):
    c=np.concatenate([np.zeros((n,1,25)),H[:,k].cumsum(1)],1);o=np.full((n,NY),np.nan)
    for t in range(4,58):
        p,q=c[:,t]-c[:,t-4],c[:,t+4]-c[:,t];ok=(p[:,:24].sum(1)>.7*p.sum(1))&(q[:,:24].sum(1)>.7*q.sum(1))&(p.sum(1)>0)&(q.sum(1)>0)
        d=np.abs(p[:,:24]/np.maximum(p[:,:24].sum(1),1)[:,None]-q[:,:24]/np.maximum(q[:,:24].sum(1),1)[:,None]).sum(1)/2;o[ok,t]=d[ok]
    return o
D=np.fmax(hours(0),hours(1)) # share of days that moved to another hour
h=D[i,y];print(' share of borders where over 30 percent of days moved: at the marks',round(np.mean(h[~np.isnan(h)]>.3),3),'all borders',round(np.mean(D[~np.isnan(D)]>.3),3))
line('hour moved (over .3)',i[h>.3],y[h>.3]);line('hour the same (under .1)',i[h<.1],y[h<.1]);line('hour not known',i[np.isnan(h)],y[np.isnan(h)])
VS=np.where(D<.1,V,np.nan);line('hour the same, comparison years also the same',i,y,VS)
print('--- kind of digit change')
c=np.concatenate([np.zeros((n,1,10)),P.cumsum(1)],1);p=c[i,y]-c[i,y-4];q=c[i,y+4]-c[i,y];p=p/p.sum(1)[:,None];q=q/q.sum(1)[:,None]
z=np.maximum(p[:,0],q[:,0]);line('last digit 0 on over half the days before or after (tenths)',i[z>.5],y[z>.5]);line('never over 0.3',i[z<=.3],y[z<=.3]);line('between',i[(z>.3)&(z<=.5)],y[(z>.3)&(z<=.5)])
r=q[:,0]+q[:,5]-p[:,0]-p[:,5];line('0 and 5 more often after (over +.08)',i[r>.08],y[r>.08]);line('0 and 5 less often after',i[r<-.08],y[r<-.08]);line('0 and 5 about the same',i[abs(r)<=.08],y[abs(r)<=.08])
print('--- years');yr=y+1950
for e0,e1 in ((1950,1983),(1984,1989),(1990,2010)): k=(yr>=e0)&(yr<=e1);line(f'{e0} to {e1}',i[k],y[k])
k=(yr<1984)|(yr>1989);line('all without 1984 to 1989',i[k],y[k])
VN=V.copy();VN[:,31:44]=np.nan;line('windows that touch 1984 to 1989 taken out, marks and comparison (borders 1981 to 1993)',i,y,VN)
print('  borders by year, share of all marks in 1984 to 1989',round(np.mean(~k),3),'expected if even',round(6/54,3))
print('--- both: hour same, digit 0 never over half, not 1984 to 1989');m=k&(z<=.5)&(h<.1);line('strict',i[m],y[m],VS)
m=k&(z<=.5);line('no tenths, not 1984 to 1989, any hour',i[m],y[m])
print('--- gaps: temperature or rain days fall near the mark');nd=P.sum(2);w=np.array([nd[a,max(0,t-4):t+4].min()/max(1,np.median(nd[a][nd[a]>0])) for a,t in zip(i,y)])
line('a year in the window with under half the usual rain days',i[w<.5],y[w<.5]);line('all 8 years full',i[w>=.5],y[w>=.5])
print('=== 6. users')
use=~np.isnan(X)
def share(c,g=6):
    v=X[i,y];ok=~np.isnan(v);o=[np.mean(X[a][use[a]&(abs(T-t)>=g)]>c) for a,t in zip(i[ok],y[ok]) if (use[a]&(abs(T-t)>=g)).sum()>=5];return np.mean(v[ok]>c),np.mean(o),ok.sum()
for c in (.5,1,1.5): a,b,m=share(c);print(f'  jump over {c} C (max or min): marked {100*a:.1f} of 100, other years of the same stations {100*b:.1f}; n {m}')
print(' recall: jumps are peaks (largest within 4 years) over c; share with a mark within 1 year; same with marks moved between stations')
mk=np.zeros((n,NY),bool);mk[i,y]=True
def rec(c,mk):
    pk=[(a,t) for a in range(n) for t in T if use[a,t] and X[a,t]>c and X[a,t]>=np.nanmax(X[a,max(0,t-4):t+5])]
    return np.mean([mk[a,max(0,t-1):t+2].any() for a,t in pk]),len(pk)
for c in (.5,1,1.5):
    r,m=rec(c,mk);s=[]
    for _ in range(20): q=np.zeros_like(mk);q[i,rng.permutation(y)]=True;s.append(rec(c,q)[0])
    print(f'  over {c}: jumps {m}, marked {100*r:.1f} percent, by chance {100*np.mean(s):.1f}')
print(' does the mark add to neighbours alone? Judge: years 5 to 10 before against 5 to 10 after (not the years that make the jump)')
d=A-np.nanmean(A[nb],axis=1);L=np.full(J.shape,np.nan)
for t in range(10,NY-9):
    b,a=d[:,:,t-10:t-4],d[:,:,t+4:t+10];ok=((~np.isnan(a)).sum(2)>=4)&((~np.isnan(b)).sum(2)>=4);L[:,:,t]=np.where(ok,np.nanmean(a,2)-np.nanmean(b,2),np.nan)
mk3=np.zeros_like(mk)
for a,t in zip(i,y): mk3[a,max(0,t-1):t+2]=True
B=np.broadcast_to(mk3[:,None],J.shape);ok=~np.isnan(J)&~np.isnan(L)
for lo,hi in ((0,.25),(.25,.5),(.5,1),(1,9)):
    e=ok&(aj>=lo)&(aj<hi);o=[]
    for m in (B,~B): s=np.sign(J[e&m])*L[e&m];o.append(f'{np.mean(s):.2f} C stays, share still over 0.5: {np.mean(s>.5):.2f} (n {len(s)})')
    print(f'  jump {lo} to {hi}: marked {o[0]} | not marked {o[1]}')
v=L[i,:,y];o=[];w=[]
for a,t,x in zip(i,y,v):
    for k in (0,1):
        g=np.abs(L[a,k][(abs(T-t)>=6)&~np.isnan(L[a,k])])
        if not np.isnan(x[k]) and len(g)>=5: w.append(abs(x[k]));o.append(g.mean())
print('  lasting change alone (years 5 to 10): K',round(np.mean(w)/np.mean(o),2),'n',len(w)//2)
