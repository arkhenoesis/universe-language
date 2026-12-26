"""Loads one comet after the other from COBS (CC BY-NC-SA 4.0). Observer codes become chance
numbers in memory; no code or name is written. For comets not in the practice list the
BRIGHTNESS IS NOT KEPT AND NOT PRINTED: only day, method and observer number, for counting.
Usage: load.py DATADIR NAMES_IN_PRINT   Rule: period under 20 years, q under 2.5 AU, listed brightness at the Sun 15 or brighter."""
import sys,json,time,random,urllib.request,urllib.parse,os,numpy as np
D=sys.argv[1]; pr=set()
for l in open(sys.argv[2]):
    if l.startswith('closed'): pr|=set(map(int,l.split()[1:]))
z=np.load(D+'/orbits.npz'); ix={int(n):i for i,n in enumerate(z['num'])}; sel=[]
for o in json.load(open(D+'/cobs/list_P.json'))['objects']:
    n=o['name'][:-1]
    if not n.isdigit() or int(n) not in ix: continue
    i=ix[int(n)]
    if z['per'][i]<20*365.25 and z['q0'][i]<2.5 and o['perihelion_mag'] and float(o['perihelion_mag'])<=15: sel.append(int(n))
sel.sort(); print(len(sel),'comets; practice',[n for n in sel if n in pr]); print('others',[n for n in sel if n not in pr],flush=True)
os.makedirs(D+'/obs',exist_ok=True); rnd=random.SystemRandom(); tot=0
from datetime import date
for n in sel:
    f=f'{D}/obs/{n}.npz'
    if os.path.exists(f): continue
    ids={}; rows=[]; bad=0; pg=1
    while True:
        u='https://cobs.si/api/obs_list.api?'+urllib.parse.urlencode(dict(format='icq',des=f'{n}P',page=pg))
        b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=90).read(); tot+=len(b)
        ls=b.decode('utf-8','replace').splitlines()
        for l in ls:
            try:
                d=l[11:24].split(); t=date(int(d[0]),int(d[1]),1).toordinal()+float(d[2])-1+1721424.5
                m=float(l[28:32]); ob=l[75:80].strip(); ap=float(l[35:40] or 'nan') if l[35:40].strip() else np.nan
            except (ValueError,IndexError): bad+=1; continue
            k=ids.setdefault(ob,rnd.getrandbits(40))
            rows.append((t,ord(l[26]),k,l[27] in '[>',l[32]==':',ap,m if n in pr else np.nan))
        time.sleep(1.2)
        if len(ls)<2500 or pg>=6: break
        pg+=1
    a=np.array(rows,float).reshape(-1,7); np.savez_compressed(f,a=a)
    print(n,'P' if n in pr else 'T','rows',len(a),'unread',bad,'pages',pg,flush=True)
print('bytes',tot)
