"""Size of the test list after all printed stars are out. No pulse is read. usage: list_final.py menu.json out_stars.txt"""
import sys,json,hashlib
o=json.load(open(sys.argv[1]));per={p['name']:float(p['info'].get('period') or 0) for p in o['pulsars']};o=o['obs']
X=[l.split(',')[0] for l in open(sys.argv[2]) if l.startswith('J')]
out={p for p in o if any(p==x or (len(x)<10 and p.startswith(x)) for x in X)}
sn=lambda p:float(o[p][0]['snr'] or 0);pr=lambda p:int(hashlib.sha256(p.encode()).hexdigest(),16)%10<2
print('printed stars in the owners list:',len(out),'; without a period in the list:',sum(not per.get(p) for p in o))
for ms,mp in((12,0),(10,.5),(12,.5),(15,.5),(20,.5),(12,.7)):
    T=[p for p in o if p not in out and not pr(p) and sn(p)>=ms and per.get(p,0)>=mp];g=sum(int(o[p][0]['np'])*16384 for p in T)/1e9
    print(f'signal>={ms} period>={mp}: {len(T)} stars, at most {g:.2f} GB, by practice about {.78*g:.2f} GB; fewer than 500 pulses: {sum(int(o[p][0]["np"])<500 for p in T)}')
for x in('J0820-4114','J1502-5653','J1946+1805','J1709-1640','J1701-3726','J1819+1305','J1738-2330'):print(x,[(sn(p),o[p][0]['np'],per[p],'practice' if pr(p) else '') for p in o if p==x])
