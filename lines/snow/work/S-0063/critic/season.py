"""What does the SEASON alone do? For each visit of the test comets: the arrow (after minus before, same shells) of
 five things that have nothing to do with the comet's habit. Reads days, method and observer number only; the files of 8P, 21P, 41P
 are not opened (their shells are taken from the worker's printed counts, ten evenly spread days a side).
 Usage: season.py DATADIR  -> DATADIR/critic/season.npz"""
import sys,numpy as np
D=sys.argv[1]; z=dict(np.load(D+'/critic/pos.npz')); num=list(z['num']); W=np.pi/180
TEST=[4,8,11,21,24,37,41,49,62,63,68,71,118,123,144,217]
SHUT={8:[(1980.9,4),(2008.1,5)],21:[(1972.6,4),(1985.7,5),(1998.9,7),(2005.5,2),(2018.7,8)],41:[(2001.0,2),(2006.4,3),(2017.3,6)]}
EYE=[ord(c) for c in 'SMBIEO']; CAM=[ord(c) for c in 'CZVk']
ec=23.4393*W; ROT=np.array([[1,0,0],[0,np.cos(ec),-np.sin(ec)],[0,np.sin(ec),np.cos(ec)]])
H=np.linspace(0,2*np.pi,73)[:-1]
def best(lat,X,E):
    "greatest height of the comet (degrees) while the Sun is 12 degrees or more below the horizon"
    def hgt(v):
        v=v@ROT.T; ra=np.arctan2(v[:,1],v[:,0]); de=np.arcsin(v[:,2]/np.linalg.norm(v,axis=1))
        return np.arcsin(np.clip(np.sin(lat)*np.sin(de)[:,None]+np.cos(lat)*np.cos(de)[:,None]*np.cos(H[None]-ra[:,None]),-1,1))
    return np.where(hgt(-E)<-12*W,hgt(X-E)/W,-90).max(1)
def things(i,t):
    X=np.stack([np.interp(t,z['t'],z['X'][:,i,k]) for k in range(3)],1); E=np.stack([np.interp(t,z['t'],z['E'][:,k]) for k in range(3)],1)
    d=np.linalg.norm(X-E,axis=1); r=np.linalg.norm(X,axis=1); R=np.linalg.norm(E,axis=1)
    ph=np.arccos(np.clip((r*r+d*d-R*R)/(2*r*d),-1,1))/W; el=np.arccos(np.clip((R*R+d*d-r*r)/(2*R*d),-1,1))/W
    n,s=best(45*W,X,E),best(-30*W,X,E)
    wn=.85*np.clip((n-5)/20,0,1)+1e-6; ws=.15*np.clip((s-5)/20,0,1)+1e-6; h=(wn*np.maximum(n,5)+ws*np.maximum(s,5))/(wn+ws)
    return np.stack([ph/30,-5*np.log10(d),np.clip((40-h)/30,0,1),np.clip((60-el)/30,0,1),ws/(wn+ws)],1)
NAMES=['angle at the comet, per 30 degrees','Earth distance rule, share of 5 log10','low in the sky, 10 against 40 degrees','close to the Sun, 30 against 60 degrees','south against north observers']
def visits(L=TEST):
    out=[]
    for n in L:
        i=num.index(n); P=[p for p in z['T'][i] if p==p]
        if z['T0'][i]>0 and all(abs(z['T0'][i]-p)>300 for p in P): P.append(z['T0'][i])
        if n in SHUT:
            for y,k in SHUT[n]:
                p=min(P,key=lambda q:abs((q-2451545)/365.25+2000-y)); g=np.arange(k)[:,None]*20+np.linspace(1,19,10)[None]
                out.append((n,p,{s:(things(i,p+g[s]).mean(0)-things(i,p-g[s]).mean(0)) for s in range(k)},'?'))
            continue
        a=np.load(f'{D}/obs/{n}.npz')['a']; a=a[(a[:,3]==0)&(a[:,4]==0)][:,:3]
        for p in sorted(P):
            for kind,S in (('eye',EYE),('cam',CAM)):
                b=a[np.isin(a[:,1],S)&(abs(a[:,0]-p)<160)]
                if len(b)<8: continue
                d=b[:,0]-p; s=(abs(d)//20).astype(int); V={}; T=things(i,b[:,0])
                for k in range(8):
                    q=[(s==k)&(d>0),(s==k)&(d<=0)]
                    if min(x.sum() for x in q)>=2:
                        m=[np.median([np.median(T[x&(b[:,2]==o)],0) for o in set(b[x,2])],0) for x in q]; V[k]=m[0]-m[1]
                if len(V)>=2: out.append((n,p,V,kind))
    return out
def a50(V):
    "one number for a visit: the arrow at day 50, line through zero over the shells"
    t=np.array([20*k+10. for k in V]); a=np.array(list(V.values())); return 50*(t@a)/(t@t)
if __name__=='__main__':
    v=visits(); print('test visits by method',len(v),{k:sum(x[3]==k for x in v) for k in ('eye','cam','?')})
    B={}
    for n,p,V,k in v:
        q=(n,round(p))
        if q not in B or len(V)>len(B[q][0]): B[q]=(V,k)     # method with more shells
    C=np.array([q[0] for q in B]); X=np.array([a50(V) for V,k in B.values()]); M=np.zeros((len(C),8),bool)
    for j,(V,k) in enumerate(B.values()): M[j,list(V)]=True
    print('comets',len(set(C)),'visits',len(C)); np.savez(D+'/critic/season.npz',C=C,X=X,M=M,names=NAMES)
    IP={21,41,49,62,71}
    for need in (1,2):
        ok={c for c in set(C) for i in np.nonzero(C==c)[0] for j in np.nonzero(C==c)[0] if i<j and (M[i]&M[j]).sum()>=need}; print('comets with a pair of visits sharing',need,'or more shells:',len(ok),'; of the 11 without print',len(ok-IP))
