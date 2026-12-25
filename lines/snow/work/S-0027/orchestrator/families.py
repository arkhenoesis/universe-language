"""S-0027: each core claim with the claims that rest on it directly (or correct it), statement and scope only. Reads our own pages; writes text files.
Usage: python3 -I families.py REPO OUT"""
import sys,glob,re,json,os
R,O=sys.argv[1:3]; C={}
for f in glob.glob(R+'/knowledge/claims/*/*.md'):
    s=open(f).read(); h,b=s.split('\n---\n',1); k=os.path.basename(f)[:-3]
    g=lambda n:(re.search(r'^%s: (.*)$'%n,h,re.M) or [0,''])[1]
    try: dep=json.loads(g('depends') or '[]')
    except ValueError: dep=re.findall(r'clm-\w+',g('depends'))
    b=b.split('## Behind it')[0].strip(); C[k]=dict(core=g('core')=='true',dep=dep,text=b,links=set(re.findall(r'clm-\w+',b))-{k},head=set(re.findall(r'clm-\w+',h))-{k},theme=f.split('/')[-2])
core=sorted(k for k in C if C[k]['core']); parts=[[] for _ in range(3)]; tot=pairs=0; size=[0,0,0]
for k in sorted(core,key=lambda k:(C[k]['theme'],k)):
    kids=sorted(c for c in C if c!=k and k in C[c]['dep']+list(C[c]['links'])+list(C[c]['head'])); known=C[k]['links']|C[k]['head']
    t='######## CORE %s (theme %s)\n%s\n\n'%(k,C[k]['theme'],C[k]['text'])+''.join('---- CHILD %s%s\n%s\n\n'%(c,' (the core page names it)' if c in known else '',C[c]['text']) for c in kids)
    i=size.index(min(size)); parts[i].append(t); size[i]+=len(t); pairs+=len(kids); print(k,len(kids),*kids)
for i,p in enumerate(parts): open('%s/families_%d.txt'%(O,i+1),'w').write(''.join(p))
print('core',len(core),'pairs',pairs,'bytes',size)
