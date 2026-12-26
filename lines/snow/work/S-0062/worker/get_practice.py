"""Fetch the practice stars only. Practice star: sha256(name) mod 10 is 0 or 1 (rule fixed before any pulse was read).
usage: get_practice.py menu.json OUTDIR MIN_SNR"""
import json,sys,hashlib,os,time,urllib.request
U="https://psrweb.jb.man.ac.uk/tpa/singlepulse/"
o=json.load(open(sys.argv[1]))['obs'];out=sys.argv[2];ms=float(sys.argv[3])
tot=0;n=0
for p,v in sorted(o.items()):
    if int(hashlib.sha256(p.encode()).hexdigest(),16)%10>1: continue
    b=v[0]
    if float(b['snr'] or 0)<ms: continue
    f=os.path.join(out,p+'.npz')
    if os.path.exists(f): n+=1; tot+=os.path.getsize(f); continue
    url=f"{U}{p}/{b['utc']}/{b['bandname']}/plots/{b['utc']}.npz"
    try:
        r=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'research script'}),timeout=60)
        s=int(r.headers['Content-Length'])
        if tot+s>400e6: print('limit');break
        open(f,'wb').write(r.read());tot+=s;n+=1
    except Exception as e: print(p,type(e).__name__,e)
    time.sleep(0.5)
print(n,'stars',round(tot/1e6),'MB')
