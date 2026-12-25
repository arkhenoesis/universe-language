"""Critic: ten of the 57 pages. Usage: python3 -I draw_ten.py REPO. Prints title, statement, scope only."""
import sys,re,glob,random,os
R=sys.argv[1]; W=R+'/lines/snow/work/S-0035/worker/'
core=[l.split()[1] for l in open(W+'draw.txt') if re.match(r'\d\d clm',l) and 'trial' not in l]
more=[l.strip() for l in open(W+'draw_more.txt') if l.startswith('clm')]
seed=351; pick=random.Random(seed).sample(core+more,10)
print('seed',seed,'| core',len(core),'other',len(more),'| drawn',[(k,'core' if k in core else 'other') for k in pick])
for k in pick:
    s=open(glob.glob(R+f'/knowledge/claims/*/{k}.md')[0]).read()
    print('\n#####',k,'core' if k in core else 'other'); print(re.sub(r'\]\([^)]*\)',']',s[s.index('\n# '):].split('## Behind it')[0]).strip())
