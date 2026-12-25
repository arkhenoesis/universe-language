"""Pool and draw for S-0035. Usage: python3 -I draw.py REPO [SEED]. Prints counts and names only, no text of a page."""
import sys, re, os, glob, random
R = sys.argv[1]; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 35
P = {os.path.basename(f)[:-3]: open(f).read() for f in sorted(glob.glob(R + '/knowledge/claims/*/clm-*.md'))}
rep = open(R + '/lines/snow/work/S-0020/repairs.md').read()
corr = {t for s in P.values() for t in re.findall(r'clm-\w+', re.search(r'^corrects:(.*)$', s, re.M)[1])}
def body(s): return re.sub(r'\]\([^)]*\)', ']', s[s.index('\n# '):].split('## Behind it')[0])
def n(s): return len(re.findall(r'(?<![\w-])\d[\d,]*(?:\.\d+)?', body(s)))
core = [k for k in P if re.search(r'^core: true', P[k], re.M)]
a = [k for k in core if k not in corr]; b = [k for k in a if k not in rep]; pool = sorted(k for k in b if n(P[k]) >= 4)
print(f'claims {len(P)} | core {len(core)} | not corrected {len(a)} | not on the list of repairs {len(b)} | at least 4 numbers {len(pool)}')
order = random.Random(seed).sample(pool, len(pool)); print('seed', seed)
for i, k in enumerate(order, 1): print(f'{i:02d} {k} numbers {n(P[k])}' + ('   <- trial' if i <= 5 else ''))
