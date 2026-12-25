"""Critic, second pass: written equations, sums, 0 of n limits, G/chi-square with chance. Usage: python3 -I scan2.py REPO"""
import sys,re,glob,os
from math import *
R=sys.argv[1]
sup=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻','0123456789-')
def norm(t):
    t=re.sub(r'[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+',lambda m:'^'+m[0].translate(sup),t)
    t=t.replace('−','-').replace('×','*').replace('·','*').replace('π','pi').replace('≈','=').replace('≃','=')
    t=re.sub(r'√\(?(\d+(?:\.\d+)?)\)?',r'sqrt(\1)',t); t=re.sub(r'(\d),(\d{3})\b',r'\1\2',t); t=re.sub(r'(?<=\d) x (?=\d)','*',t)
    return t
tok=r'(?:\d+(?:\.\d+)?(?:e-?\d+)?|pi|sqrt\(\d+(?:\.\d+)?\)|sqrt \d+)'
expr=rf'\(?{tok}\)?(?: ?(?:\*|/|\+|-|\^) ?\(?-?{tok}\)?)*'
eq=re.compile(rf'(?<![\w.^*/+)-])({expr}) ?= ?(-?{expr})(?![\w^*/(]| ?[*/^+] ?[\w(])')
def val(s):
    s=re.sub(r'sqrt (\d+)',r'sqrt(\1)',s).replace('^','**'); s=re.sub(r'\)(?=sqrt|pi)|(?<=\d)(?=sqrt|pi)',lambda m:m[0]+'*',s)
    if s.count('(')!=s.count(')'): raise ValueError
    return eval(s,{'__builtins__':{}},{'sqrt':sqrt,'pi':pi})
def tol(s):
    m=re.findall(r'\d+(?:\.(\d+))?(?:e(-?\d+))?',s)
    return .5*10**(-len(m[0][0] or '')+int(m[0][1] or 0)) if len(m)==1 else 0
n=set();hits=[];tested=0;p2=set()
def sf(x,k): 
    if k%2==0: return exp(-x/2)*sum((x/2)**i/factorial(i) for i in range(k//2))
    return erfc(sqrt(x/2))+sum(exp(-x/2)*(x/2)**(i-.5)/gamma(i+.5) for i in range(1,(k-1)//2+1))
for f in sorted(glob.glob(R+'/knowledge/claims/*/clm-*.md')):
    k=os.path.basename(f)[:-3]; s=open(f).read()
    t=norm(re.sub(r'\s+',' ',re.sub(r'\]\([^)]*\)',']',s[s.index('\n# '):].split('## Behind it')[0])))
    for m in eq.finditer(t):
        a,b=m[1],m[2]
        if not re.search(r'[*/+^]|sqrt|\d-\d| - ',a+b): continue
        try: x,y=val(a),val(b)
        except Exception: continue
        tested+=1;n.add(k); d=max(tol(a),tol(b),1e-12)*1.01
        if abs(x-y)>d: hits.append((k,m[0],f'{x:.6g} vs {y:.6g}',t[max(0,m.start()-50):m.end()+30]))
    for m in re.finditer(r'(?:G|chi-square|chi2|χ\^2)(?: of)? ?=? ?(\d+(?:\.\d+)?) (?:for|on|with) (\d+)(?: degrees| dof)?[^.]{0,25}?(?:chance|p ?=|p-value)[ =]*(\d\.\d+)',t):
        p2.add(k); q=sf(float(m[1]),int(m[2]))
        print('CHI',k,m[0],round(q,4))
print('written equations tested',tested,'on pages',len(n),'| chi pages',len(p2))
for h in hits: print(*h,sep=' | ')
