"""Counts from the owners' list only (names, signal, pulses). No pulse of a test star is read. usage: count_test.py menu.json"""
import json,sys,hashlib
o=json.load(open(sys.argv[1]))['obs']
X='J0034-0721 J0820-4114 J1502-5653 J1709-1640 J1727-2739 J1741-0840 J1946+1805'.split()  # printed stars that are in the list
pr=lambda p:int(hashlib.sha256(p.encode()).hexdigest(),16)%10<2
for m in (10,12,15,20):
    t=[p for p,v in o.items() if not pr(p) and p not in X and float(v[0]['snr'] or 0)>=m]
    q=[p for p,v in o.items() if pr(p) and p<='J1246+2253' and float(v[0]['snr'] or 0)>=m]
    n=len(t);k=len(q)
    print(f"signal>={m}: test stars {n}, {sum(int(o[p][0]['np']) for p in t)*16384/1e9:.1f} GB; practice stars opened {k}; usable expected {n*6/k:.0f}, truly silent {n*4/k:.0f}")
