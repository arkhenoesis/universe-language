"""S-0062, second program. Shares no code with run.py or the critic's programs: own window (the stretch that gathers most light for its noise),
own quiet part (all of the turn at least a tenth of a turn away from it, its middle value), own noise (light of same-width stretches out there).
The locked words are the same: silent under 0.2, two real pulses on each side, 8 silences, noise under 0.16, inside within 0.05.
Written before M was seen. usage: plain.py DIR [TABLE of run.py, to compare]   |   plain.py turn DIR  (practice: records turned by a coin, no arrow printed)"""
import sys,os,math,multiprocessing
sys.path.append(os.path.expanduser('~/.local/lib/python3.10/site-packages'))
import numpy
def pulse_energies(path):
    light=numpy.asarray(numpy.load(path,allow_pickle=False)['dat'][:,0,:],dtype='f8'); turns,bins=light.shape
    good=[bool(numpy.all(numpy.isfinite(row)) and row.max()>row.min()) for row in light]
    mean=numpy.mean([row for row,g in zip(light,good) if g],axis=0); mean=mean-numpy.median(mean); three=numpy.concatenate([mean,mean,mean]); total=numpy.concatenate([[0],numpy.cumsum(three)])
    best=(-1,0,0); width=max(3,bins//200)
    while width<=bins//3:
        got=(total[bins+width:2*bins+width]-total[bins:2*bins])/math.sqrt(width); k=int(got.argmax()); best=max(best,(float(got[k]),k,width)); width=int(width*1.15)+1
    _,first,width=best; on=[(first+i)%bins for i in range(width)]; gap=bins//10; far=[(first+width+gap+i)%bins for i in range(bins-width-2*gap)]
    energy=[]; blank=[]; boxes=max(2,len(far)//width) if len(far)>=2*width else 1
    for row,g in zip(light,good):
        if not g: energy.append(None); continue
        zero=float(numpy.median(row[far])); energy.append(float(row[on].mean())-zero)
        if boxes>1: blank+= [float(row[far[b*width:(b+1)*width]].mean())-zero for b in range(boxes)]
        else: blank.append((float(row[far[::2]].mean())-float(row[far[1::2]].mean()))*math.sqrt(len(far)/width)/2)
    unit=sum(x for x in energy if x is not None)/sum(good); blank=sorted(blank); n=len(blank); noise=(blank[int(.8413*n)]-blank[int(.1587*n)])/2/abs(unit)
    return [None if x is None else x/unit for x in energy],noise
def one_star(energy,noise):
    steps=[]; inside=[]; t=0; n=len(energy); full=lambda k: 0<=k<n and energy[k] is not None and energy[k]>=.2
    while t<n:
        if energy[t] is None or energy[t]>=.2: t+=1; continue
        begin=t
        while t<n and energy[t] is not None and energy[t]<.2: t+=1
        if full(begin-2) and full(begin-1) and full(t) and full(t+1): steps.append((energy[t]+energy[t+1])/2-(energy[begin-1]+energy[begin-2])/2); inside+=energy[begin:t]
    if len(steps)<8 or noise>=.16: return None
    x=.2/noise; z=sum(inside)/len(inside)+noise*math.exp(-x*x/2)/math.sqrt(2*math.pi)/(.5+.5*math.erf(x/math.sqrt(2)))
    a=sum(steps)/len(steps); return len(steps),z,a,math.sqrt(sum((s-a)**2 for s in steps)/(len(steps)-1)/len(steps))
def t99(df):          # value that a t number with df passes in 0.5 percent of cases, by adding up the curve
    c=math.exp(math.lgamma((df+1)/2)-math.lgamma(df/2))/math.sqrt(df*math.pi); x=0.;s=.5;h=1e-4
    while s<.995: s+=h*c*(1+(x+h/2)**2/df)**(-(df+1)/2); x+=h
    return x
def summary(label,a):
    n=len(a)
    if n<3: print(label,'only',n,'stars'); return
    m=sum(a)/n; h=t99(n-1)*math.sqrt(sum((v-m)**2 for v in a)/(n-1)/n); print(f'{label}: {m:+.3f} (99 percent: {m-h:+.3f} to {m+h:+.3f}), {n} stars, {sum(v>0 for v in a)} above 0')
if __name__=='__main__':
    turn=sys.argv[1]=='turn'; folder=sys.argv[2] if turn else sys.argv[1]; found={}; usable=0; every=[]
    names=[n for n in sorted(os.listdir(folder)) if n.endswith('.npz')]      # four at a time: only for speed, added after a first run was cut off by the time limit without printing anything
    with multiprocessing.Pool(4) as pool: read=pool.map(pulse_energies,[os.path.join(folder,n) for n in names],chunksize=4)
    for name,(energy,noise) in zip(names,read):
        if turn and os.urandom(1)[0]%2: energy.reverse()
        got=one_star(energy,noise)
        if got is None: continue
        usable+=1; every.append(got[2])
        if turn: print(name[:-4],'silences',got[0],'noise %.3f inside %.3f error %.3f'%(noise,got[1],got[3]),'TRULY SILENT' if abs(got[1])<=.05 else '')
        if abs(got[1])<=.05: found[name[:-4]]=got
    print('usable',usable,'; truly silent',len(found))
    if not turn:
        summary('M, second program',[g[2] for g in found.values()]); summary('all usable stars',every)
        if len(sys.argv)>2:
            first={l.split()[0]:float(l.split()[3]) for l in open(sys.argv[2]).read().splitlines()[1:]}; both=sorted(set(first)&set(found))
            print('truly silent in both:',len(both),'; only here:',len(found)-len(both),'; only in run.py:',len(first)-len(both)); summary('M here, on the shared stars',[found[k][2] for k in both]); summary('M of run.py, on the shared stars',[first[k] for k in both])
            d=sorted((abs(found[k][2]-first[k]),k) for k in both); print('largest differences of A:',[(k,round(v,3)) for v,k in d[-3:]],'; middle difference %.3f'%d[len(d)//2][0] if d else '')
