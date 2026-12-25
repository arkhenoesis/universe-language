"""Second look at the one flagged sheet of attack.py 11 (strip, one poor cell, contrast 100)."""
import re, sys, numpy as np
sys.argv=['x','11','240']
src=open('attack.py').read().replace('r=s.check(sg)','keep.append((k,kind,C,s,sg)); continue',1)
src=re.sub(r"\n    if min\(r\['lo'\].*",'',src); src=src[:src.index("print('seed'")]
keep=[]; exec(src)
for k,kind,C,s,sg in keep:
    if not(k=='strip' and kind=='one cell' and C==100): continue
    i=np.flatnonzero(sg!=np.bincount((sg>50).astype(int)).argmax()*99+1); m,M=sg.min(),sg.max()
    if (sg>50).sum()<2: continue
    j=sg.argmin(); w=s.vgrad(np.ones(s.nc),1)[1]
    print('poor cell centre',s.cen[j],'contacts',s.P0[s.c].tolist(),'R even',s.RR(np.ones(s.nc),1),'first-order weight of the cell %.2e'%w[j])
    for slope in (.5,.35,.2):
        for hm in (.4,.2):
            q=Sheet(s.P0,s.T0,s.c,hmax=hm,slope=slope,extra=list(s.T0[j]))
            r=[]
            for l in range(3):
                if q.mesh(l).n>2.5e5: break
                r.append(1-q.cal(sg,l)/M)
            print('  slope %.2f hmax %.1f grade at the cell corners: (M-v)/M by level'%(slope,hm),' '.join('%.4e'%x for x in r),'raw v error of even sheet %.1e'%(q.one[0]-1))
