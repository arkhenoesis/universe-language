"""Loads the 23 test comets from COBS (CC BY-NC-SA 4.0), with brightness, one at a time, 5 seconds between requests. Same door as load.py.
Observer codes become chance numbers in memory; no code, name or raw line is written. Any refusal stops the program. Prints counts only.
The files go outside the repository. Usage: load_test.py DATADIR"""
import sys,time,random,os,urllib.request,urllib.parse,numpy as np
from datetime import date
D=sys.argv[1]; L=[4,8,24,37,63,66,68,116,118,123,126,144,154,155,185,217,21,26,41,49,62,71,240]
os.makedirs(D+'/obs_test',exist_ok=True); rnd=random.SystemRandom(); tot=0; first=True
for n in L:
    f=f'{D}/obs_test/{n}.npz'
    if os.path.exists(f): continue
    old=np.load(f'{D}/obs/{n}.npz')['a']
    if np.isfinite(old[:,6]).any(): np.savez_compressed(f,a=old); print(n,'was on disk with brightness, rows',len(old)); continue
    ids={}; rows=[]; bad=0; pg=1
    while True:
        if not first: time.sleep(5)
        first=False; u='https://cobs.si/api/obs_list.api?'+urllib.parse.urlencode(dict(format='icq',des=f'{n}P',page=pg))
        try: b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=90).read()
        except Exception as e: sys.exit(f'{n}: stopped, {type(e).__name__} {getattr(e,"code","")}')
        tot+=len(b); ls=b.decode('utf-8','replace').splitlines()
        for l in ls:
            try:
                d=l[11:24].split(); t=date(int(d[0]),int(d[1]),1).toordinal()+float(d[2])-1+1721424.5; m=float(l[28:32]); ob=l[75:80].strip(); ap=float(l[35:40]) if l[35:40].strip() else np.nan
            except (ValueError,IndexError): bad+=1; continue
            rows.append((t,ord(l[26]),ids.setdefault(ob,rnd.getrandbits(40)),l[27] in '[>',l[32]==':',ap,m))
        if len(ls)<2500 or pg>=6: break
        pg+=1
    a=np.array(rows,float).reshape(-1,7); np.savez_compressed(f,a=a)
    s=lambda x:x[np.lexsort((x[:,1],x[:,0]))][:,:2]; print(n,'rows',len(a),'first loading',len(old),'unread',bad,'pages',pg,'| same days and methods:',len(a)==len(old) and bool((s(a)==s(old)).all()),flush=True)
print('bytes',tot)
