"""Which live claim pages call something open in title or statement? Usage: python3 -I open_words.py REPO"""
import sys, re, glob, os
R = sys.argv[1]; P = {os.path.basename(f)[:-3]: open(f).read() for f in glob.glob(R+'/knowledge/claims/*/clm-*.md')}
corr = {t for s in P.values() for t in re.findall(r'clm-\w+', re.search(r'^corrects:(.*)$', s, re.M)[1])}
Q = {os.path.basename(f)[:-3]: open(f).read() for f in glob.glob(R+'/knowledge/questions/*/qst-*.md')}
st = {k: re.search(r'^status: "?([\w-]+)', s, re.M)[1] for k, s in Q.items()}
W = re.compile(r"(?<!-)\b(?:open(?! (?:data|table|film|record|source|quantum|system|universe|cluster|access|channel|loop|state|set|public|air|space|ring|chain|bound|end|interval|water)s?\b)|undecided|unsolved|unproven|unknown|not (?:yet )?(?:known|proved|proven|settled|decided|shown|established)|remains? (?:to be|a question|unclear)|no proof)\b", re.I)
import collections; print('claims', len(P), '| corrected', len(corr), '| questions', dict(collections.Counter(st.values())))
n = 0
for k in sorted(P):
    s = P[k]
    if k in corr: continue
    t = re.search(r'^# (.*)$', s, re.M)[1]; b = re.sub(r'\]\([^)]*\)', ']', s.split('## Statement')[1].split('## Scope')[0]) if '## Statement' in s else ''
    h = [x.strip() for x in re.split(r'(?<=[.;:])\s+', t+'. '+b.strip()) if W.search(x)]
    if h:
        n += 1; print(('CORE ' if re.search(r'^core: true', s, re.M) else '')+k, re.search(r'^since: "(.*)"', s, re.M)[1][5:], '|', ' // '.join(x[:330] for x in h))
print('pages with such a word:', n)
