"""Which claim pages are named as corrected, replaced or withdrawn by another page, and does the corrected page tell its reader? Usage: python3 -I corrected.py REPO"""
import sys,glob,re,os
R=sys.argv[1]; P={os.path.basename(f)[:-3]:open(f).read() for f in glob.glob(R+'/knowledge/claims/*/*.md')}
body=lambda s:s[s.index('\n# '):].split('## Behind it')[0]
verb=re.compile(r'\b(Corrects|Correction of|Replaces|Withdraws|Supersedes)\b([^.;]*?(?:\.md[^.;]*?)*)(?=[.:;]|$)',re.S)
hit={}
for k,s in P.items():
    for m in verb.finditer(body(s)):
        for t in re.findall(r'(clm-\w+)\.md',body(s)[m.start():m.start()+700].split('\n\n')[0].split('. ')[0]):
            if t!=k: hit.setdefault(t,set()).add(k)
tells=lambda t:[c for c in hit[t] if c in P[t]]
word=lambda t:bool(re.search(r'correct(ed|ion)|withdrawn|superseded|replaced',P[t],re.I))
core=lambda t:'\ncore: true' in P[t]
silent=sorted(t for t in hit if not tells(t) and not word(t))
print('pages named as corrected:',len(hit),'| of them core:',sum(map(core,hit)),'| the corrected page names the correction:',sum(bool(tells(t)) for t in hit),'| or says a word about it:',sum(word(t) for t in hit),'| silent:',len(silent),'| silent and core:',sum(map(core,silent)))
for t in sorted(hit): print(t,'core' if core(t) else '-','corrected by',*sorted(hit[t]),'| names it' if tells(t) else '','| has a word' if word(t) else '')
