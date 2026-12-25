"""Point 4. Pairs of entries by time gap (begin times), against clocks shifted by many amounts. usage: followers.py FOLDER_snm"""
import sys,numpy as np
from own_load import *
F=sys.argv[1]; tb=np.array([0,.25,.5,1,1.5,2,3,4,6,8,12]); DB=[(20,60),(60,120),(120,200),(200,300),(300,500),(500,1500)]
SH=[15,-15,30,-30,60,-60,120,-120,300,-300]; S=np.zeros((len(DB),len(tb)-1)); B=np.zeros((len(SH),)+S.shape); ex=[];bg=[]; SG=S.copy(); BG=S.copy()
for y in range(2007,2023):
    d=year(F,y)
    for q,sh in enumerate([0]+SH):
        i,j=near(d['t'],12.,sh); D,_=gap(d,i,j); dt=abs(d['t'][j]+sh-d['t'][i]); g=(d['sh'][i]=='GEM_ja')&(d['sh'][j]=='GEM_ja')
        for a,(lo,hi) in enumerate(DB):
            k=(D>=lo)&(D<hi); h=np.histogram(dt[k],tb)[0]; hg=np.histogram(dt[k&g],tb)[0]
            if sh==0: S[a]+=h; SG[a]+=hg
            else: B[q-1,a]+=h/2; BG[a]+=hg/2/len(SH)
        k=(D>=20)&(D<200)&(dt<.5); row=np.c_[np.minimum(d['Qc'][i],d['Qc'][j]),np.maximum(d['Er'][i],d['Er'][j]),abs(d['amag'][i]-d['amag'][j]),ang(d['u'][i],d['u'][j]),abs(d['vg'][i]-d['vg'][j])][k]
        if sh==0: ex.append(row)
        elif abs(sh)>=60: bg.append(row)
print('time bins s:',tb.tolist())
for a,(lo,hi) in enumerate(DB):
    b=B[4:8,a].mean(0); print('%d to %d km\n   seen   %s\n   chance %s (shift 1 and 2 min)\n   ratio  %s'%(lo,hi,S[a].astype(int).tolist(),b.round(0).tolist(),(S[a]/b).round(2).tolist()))
print('20 to 200 km, background by the size of the shift (sum of both signs, mean):'); 
for q in range(0,len(SH),2): print('  shift %3d s: %s'%(SH[q],((B[q,:3]+B[q+1,:3])/2).sum(0).round(0).tolist()))
s=S[:3].sum(0); b=B[4:8,:3].mean(0).sum(0); print('  seen        : %s\n  ratio       : %s'%(s.astype(int).tolist(),(s/b).round(3).tolist()))
print('Geminid pairs only, 20 to 200 km, seen/chance:',(SG[:3].sum(0)/BG[:3].sum(0)).round(2).tolist())
k=(tb[:-1]>=4); x,z=s[k].sum(),b[k].sum(); print('4 to 12 s: seen %d, chance %.0f, surplus %.1f percent +- %.1f'%(x,z,100*(x/z-1),100/np.sqrt(z)*1.2))
ex=np.concatenate(ex); bg=np.concatenate(bg); 
print('20 to 200 km within 0.5 s: seen %d, chance %.0f. medians of the pair (seen / chance): crossing angle of the worse %.0f/%.0f, Er %.2f/%.2f, brightness difference %.2f/%.2f, direction %.1f/%.1f deg, speed %.1f/%.1f'%((len(ex),len(bg)/12)+tuple(v for a in range(5) for v in (np.median(ex[:,a]),np.median(bg[:,a])))))
for lim in (2,4,10): print('  direction within %d deg and speed within 3 km/s: seen %d, chance %.0f'%(lim,((ex[:,3]<lim)&(ex[:,4]<3)).sum(),((bg[:,3]<lim)&(bg[:,4]<3)).sum()/12))
