"""Critic: simple links on all claim pages (title, statement, scope). Usage: python3 -I scan.py REPO
Tests: 'a of b' or a/b with a percent close by; value inside its own range; a +- e with 'n sigma' close by; percent lists adding to 100."""
import sys,re,glob,os
R=sys.argv[1]; N=r'(\d[\d,]*(?:\.\d+)?)'
num=lambda s: float(s.replace(',',''))
half=lambda s: .5*10**-(len(s.split('.')[1]) if '.' in s else 0)
pages={os.path.basename(f)[:-3]:open(f).read() for f in sorted(glob.glob(R+'/knowledge/claims/*/clm-*.md'))}
cnt={k:set() for k in('share pair','share tested','share fits','share misses','range','sigma')}; out=[]
for k,s in pages.items():
    t=re.sub(r'\]\([^)]*\)',']',s[s.index('\n# '):].split('## Behind it')[0]); t=re.sub(r'\s+',' ',t)
    for m in re.finditer(r'(?<![\w.,-])(\d[\d,]*) (?:out )?of (?:the |all )?(\d[\d,]*)(?![\w.]*\d)|(?<![\w.,/-])(\d[\d,]*)/(\d[\d,]*)(?![\w./])',t):
        a,b=(m[1] or m[3]).rstrip(','),(m[2] or m[4]).rstrip(','); a,b=num(a),num(b)
        if not b or a>b: continue
        cnt['share pair'].add(k)
        w=t[max(0,m.start()-45):m.end()+45]; ps=re.findall(N+r' ?(?:%|percent|per cent)',w)
        if not ps: continue
        cnt['share tested'].add(k); c=100*a/b
        if any(abs(num(p)-c)<=half(p)*1.0001 or abs(100-num(p)-c)<=half(p)*1.0001 for p in ps): cnt['share fits'].add(k)
        else: cnt['share misses'].add(k); out.append(('SHARE',k,f'{a:g}/{b:g}={c:.2f}%',ps,w))
    for m in re.finditer(r'(?<![\w.^])(-?\d+(?:\.\d+)?)(?: ?%| percent)? ?[\(\[](?:95 ?(?:%|percent)[^\d]{0,12})?(-?\d+(?:\.\d+)?) ?(?:to|–|,|\.\.) ?(-?\d+(?:\.\d+)?)[ ,;%\)\]]',t):
        x,lo,hi=map(float,m.groups())
        if lo<hi:
            cnt['range'].add(k)
            if not lo<=x<=hi: out.append(('RANGE',k,m[0],'',t[max(0,m.start()-60):m.end()+40]))
    for m in re.finditer(r'(-?\d+(?:\.\d+)?) ?(?:\+-|\+/-|±) ?(\d+(?:\.\d+)?)[^.;]{0,40}?(\d+(?:\.\d+)?) ?(?:sigma|σ)',t):
        x,e,z=map(float,m.groups())
        if e: 
            cnt['sigma'].add(k); hx,he,hz=half(m[1]),half(m[2]),half(m[3]); lo=(abs(x)-hx)/(e+he); hi=(abs(x)+hx)/max(e-he,1e-9)
            if hi<z-hz or lo>z+hz: out.append(('SIGMA',k,f'{x}/{e}={x/e:.2f} not {z}','',t[max(0,m.start()-60):m.end()+40]))
print('pages',len(pages),{k:len(v) for k,v in cnt.items()})
u=set().union(cnt['share tested'],cnt['range'],cnt['sigma']); print('pages with a link this program can test:',len(u))
for o in out: print(*o,sep=' | ')
