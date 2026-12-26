"""Loads the test stars, or one named star, one file at a time. Door and address as in get_practice.py.
Refused: stops altogether. Broken: one second try, then listed. Stops at 3 GB. No arrow is computed here.
usage: get_test.py menu.json out_stars.txt OUTDIR LOG [NAME]"""
import sys,os,json,hashlib,time,urllib.request,urllib.error,io
sys.path.append(os.path.expanduser('~/.local/lib/python3.10/site-packages'))
import numpy as np
U="https://psrweb.jb.man.ac.uk/tpa/singlepulse/"; PAUSE=5; LIMIT=3e9
menu,outs,D,LOG=sys.argv[1:5]; o=json.load(open(menu)); per={p['name']:float(p['info'].get('period') or 0) for p in o['pulsars']}; o=o['obs']
X=[l.split(',')[0] for l in open(outs) if l.startswith('J')]; H=lambda p:hashlib.sha256(p.encode()).hexdigest()
out={p for p in o if any(p==x or (len(x)<10 and p.startswith(x)) for x in X)}
T=sorted((p for p in o if p not in out and int(H(p),16)%10>1 and float(o[p][0]['snr'] or 0)>=12 and per.get(p,0)>=.5),key=H)
if len(sys.argv)>5: T=[sys.argv[5]]
else: assert len(T)==177,len(T)
class Refused(Exception): pass
def get(p):
    b=o[p][0]; q=urllib.request.Request(f"{U}{p}/{b['utc']}/{b['bandname']}/plots/{b['utc']}.npz",headers={'User-Agent':'research script'})
    try: r=urllib.request.urlopen(q,timeout=90)
    except urllib.error.HTTPError as e:
        if e.code in(401,403,407,429,451,503): raise Refused(e.code)
        raise
    if 'html' in (r.headers.get('Content-Type') or ''): raise Refused('a web page instead of data')
    n=int(r.headers.get('Content-Length') or 0)
    if tot+n>LIMIT: return None
    x=r.read()
    if n and len(x)!=n: raise IOError('short file')
    a=np.load(io.BytesIO(x),allow_pickle=False)['dat']
    if a.ndim!=3 or a.shape[1]!=4: raise IOError('shape %s'%(a.shape,))
    return x,a.shape
os.makedirs(D,exist_ok=True); done={}
if os.path.exists(LOG): done={l.split()[0]:l.split() for l in open(LOG) if len(l.split())>1}
tot=sum(int(c[2]) for c in done.values() if c[1]=='ok'); L=open(LOG,'a'); why='all asked'
def say(*a): print(*a,file=L,flush=True)
for p in T:
    if p in done: continue
    r=False
    for k in(1,2):
        try: r=get(p); break
        except Refused as e: why='refused %s at %s'%(e,p); break
        except Exception as e: err=type(e).__name__+' '+str(e).replace('\n',' ')[:80]; time.sleep(PAUSE)
    if why!='all asked': break
    if r is None: why='limit of 3 GB at '+p; break
    if r is False: say(p,'broken',err); continue
    open(os.path.join(D,p+'.npz'),'wb').write(r[0]); tot+=len(r[0]); say(p,'ok',len(r[0]),hashlib.sha256(r[0]).hexdigest(),'x'.join(map(str,r[1]))); time.sleep(PAUSE)
say('end:',why)
