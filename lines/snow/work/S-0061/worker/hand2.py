"""Second look, practice only: large changes of the hand in rain; does the temperature digit pattern move at the same border?
And back. Control: temperature of other stations at the same border."""
import sys,os,numpy as np,pickle
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import hand as H
M=sys.argv[1];N=int(sys.argv[2]);c=f'{M}/prof{N}.pkl'
if os.path.exists(c): D=pickle.load(open(c,'rb'))
else: D=[H.load(f)[:2] for f in H.fs];pickle.dump(D,open(c,'wb'))
GP=np.array([H.prof(p,100) for p,t in D]);GT=np.array([H.prof(t,1500) for p,t in D]);n=len(D)
def rk(G):
    o=np.full(G.shape,np.nan)
    for i,g in enumerate(G):
        m=~np.isnan(g)
        if m.sum()>=20: o[i,m]=g[m].argsort().argsort()/(m.sum()-1)
    return o
RP,RT=rk(GP),rk(GT)
def test(G,Rk,cut,nm):
    a=[];b=[]
    for i,g in enumerate(G):
        if np.all(np.isnan(g)): continue
        y=int(np.nanargmax(g))
        if g[y]<cut: continue
        w=slice(max(0,y-1),y+2)
        f=lambda r:np.nan if np.all(np.isnan(r[w])) else np.nanmax(r[w])
        a.append(f(Rk[i]));b+=[f(Rk[j]) for j in range(n) if j!=i]
    a=np.array(a);b=np.array(b);a=a[~np.isnan(a)];b=b[~np.isnan(b)]
    if len(a): print(nm,'G over',cut,': stations',len(a),'| other record in its top tenth (+-1 year)',round((a>=.9).mean(),2),'| at other stations',round((b>=.9).mean(),2))
for cut in (10,20,30,50): test(GP,RT,cut,'rain border')
for cut in (20,40,80,150): test(GT,RP,cut,'temperature border')
# simple trait: share of last digit 0 or 5, change over the border
def sh(C,W=4):
    o=np.full(H.NY,np.nan)
    for y in range(W,H.NY-W+1):
        a=C[y-W:y].sum(0);b=C[y:y+W].sum(0)
        if min(a.sum(),b.sum())>=100: o[y]=(b[0]+b[5])/b.sum()-(a[0]+a[5])/a.sum()
    return o
SP=np.array([sh(p) for p,t in D]);ST=np.array([sh(t) for p,t in D])
m=~np.isnan(SP)&~np.isnan(ST);print('change of the share of 0 and 5: correlation same station',round(np.corrcoef(SP[m],ST[m])[0,1],3))
print('spread of the change: rain',round(np.nanstd(SP),3),'temperature',round(np.nanstd(ST),3),'| level: middle share rain',round(np.median([(p.sum(0)[0]+p.sum(0)[5])/p.sum() for p,t in D if p.sum()]),3),'temperature',round(np.median([(t.sum(0)[0]+t.sum(0)[5])/t.sum() for p,t in D if t.sum()]),3))
big=m&(np.abs(SP)>.12);print('rain change over 0.12: borders',big.sum(),'stations',len(set(np.where(big)[0])),'same sign in temperature',round((np.sign(SP[big])==np.sign(ST[big])).mean(),2) if big.sum() else '')
