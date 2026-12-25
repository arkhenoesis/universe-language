import sys, os, io, re, contextlib, random, json, secrets
R, M = sys.argv[1:3]; W = R + '/lines/snow/work/S-0035/worker/'; G = {}; sys.argv = ['draw.py', R]
b = io.StringIO()
with contextlib.redirect_stdout(b): exec(open(W + 'draw.py').read(), G)
P, body = G['P'], G['body']
core = re.findall(r'^\d\d (clm-\w+) numbers \d+$', b.getvalue(), re.M); more = [l.strip() for l in open(W + 'draw_more.txt') if l.startswith('clm-')]
assert len(core) == 17 and len(more) == 40 and 'clm-bgghce3k' not in core + more
# page: (small change, large change); a change is a list of (old, new)
L = {'clm-sedj73nd': ([('/13 refutes', '/17 refutes'), ('about 13,', 'about 17,')], [('/13 refutes', '/26 refutes'), ('about 13,', 'about 26,')]),
 'clm-hasjk98x': (None, [('about 3% relative', 'about 7% relative')]),
 'clm-peb7ub52': ([('0.55279', '0.71279')], [('0.55279', '0.23279')]),
 'clm-zy7e8gcs': ([('gamma - 3;', 'gamma - 4;')], [('gamma - 3;', 'gamma - 7;')]),
 'clm-p483dxcy': ([('4 rebits independent', '5 rebits independent')], [('4 rebits independent', '8 rebits independent')]),
 'clm-2pbsuev5': ([('counting explains 2', 'counting explains 3')], [('counting explains 2', 'counting explains 5')]),
 'clm-etn8esja': ([('and 6 a fourth', 'and 8 a fourth')], [('3 a faint', '7 a faint')]),
 'clm-8rq5u8mp': ([('0.1447', '0.1847')], [('0.1447', '0.3347')]),
 'clm-a9fyfrg9': ([('+0.0024', '+0.0033')], [('+0.0024', '+0.0058')]),
 'clm-9pvxypg4': ([('0.74', '0.54')], [('0.26', '0.62')]),
 'clm-nm4yv2rd': ([('0.55', '0.75')], [('0.55', '1.35')])}
r = random.Random(38); chosen = r.sample(sorted(L), 8); small = set(r.sample([c for c in chosen if L[c][0]], 4))
T = {k: body(P[k]).strip() for k in core + more}; plants = {}
for k in chosen:
    t = body(P[k]).strip(); ch = L[k][0 if k in small else 1]
    for a, z in ch: assert t.count(a) == 1, (k, a, t.count(a)); t = t.replace(a, z)
    T[k] = t; plants[k] = {'size': 'small' if k in small else 'large', 'change': ch}
names = sorted(T); r.shuffle(names); assert len(names) == 65; key = {}
for i, k in enumerate(names, 1):
    key['%02d' % i] = k; open(M + '/pages/%02d.md' % i, 'w').write(re.sub(r'clm-\w+', 'another page', T[k]) + '\n')
json.dump({'salt': secrets.token_hex(16), 'key': key, 'plants': plants, 'core': core}, open(M + '/private/key.json', 'w'), indent=1)
print('65 pages written: 17 core, 40 others, 8 with one changed number (4 small, 4 large)')
