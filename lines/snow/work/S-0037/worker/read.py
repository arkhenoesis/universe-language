"""Reads kill.jsonl: words, spread, and what they mean for a test on real grains. Usage: read.py kill.jsonl"""
import sys,json; import numpy as np
R=[json.loads(l) for l in open(sys.argv[1])]; K=[(c,k) for c in('10','9','13') for k in('body','low','glider')]
word=lambda b,o:'open' if o>.2 or .1<b<.25 else 'gives way' if b>=.25 else 'does not'
print('films',len(R)); print('cloud kind | films | b, true path, reading error 0.003 / 0.005 / 0.010 mm (middle) | each film: place error mm / b / leftover minus that of the true path (path with the smaller leftover) | words'); tot={}
for c,k in K:
    q=sorted([r for r in R if r['cloud']==c and r['kind']==k],key=lambda r:r['film'])
    if not q: continue
    t=[np.median([r['true'][n][0] for r in q]) for n in('0.003','0.005','0.01')]; f=[min(r['found'],key=lambda v:v[2]) for r in q]; w=[word(v[1],v[3]) for v in f]; tot.setdefault(k,[]).extend(zip(w,f,q))
    print('%-3s%-7s| %d | %s | %s | %s'%(c,k,len(q),' / '.join('%+.2f'%x for x in t),'  '.join('%.2f/%+.2f/%+.1f'%(v[0],v[1],v[2]-r['truth_left']) for v,r in zip(f,q)),', '.join(w)))
print()
for k,v in tot.items():
    w=[a for a,_,_ in v]; good=[(f,r) for _,f,r in v if f[0]<.15]
    print('%-7s all: %s | path within 0.15 mm: %d of %d, b there %s, with word: %s'%(k,{x:w.count(x) for x in('gives way','open','does not')},len(good),len(v),np.round(sorted(f[1] for f,_ in good),2),[word(f[1],f[3]) for f,_ in good].count('gives way')))
    print('        b on the true path, 0.005 mm: %s'%np.round(sorted(r['true']['0.005'][0] for _,_,r in v),2),'| the two starts gave the same word in %d of %d'%(sum(word(r['found'][0][1],r['found'][0][3])==word(r['found'][1][1],r['found'][1][3]) for _,_,r in v),len(v)))
