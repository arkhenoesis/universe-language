import re,glob
a=list(dict.fromkeys(re.findall(r'clm-\w+',open('lines/snow/work/S-0020/orchestrator/draw20.txt').read())))[:20]
b=re.findall(r'clm-\w+',open('lines/snow/work/S-0021/draw.txt').read())
for g in(a,b):
  for c in g:
    t=open(glob.glob(f'knowledge/claims/*/{c}.md')[0]).read().split('---',2)[2].split('## Scope')[0]
    for m in re.finditer(r'\b(so|thus|hence|therefore)\b',t,re.I): print(c,'...',' '.join(t[max(0,m.start()-50):m.end()+90].split()))
  print('--',len(g))
