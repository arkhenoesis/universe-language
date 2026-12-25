import sys, numpy as np, worlds as W
o=np.concatenate([np.load(f) for f in sys.argv[1:]]); n=20
print('per rule: number used a year of pairs, sum of cuts (5,50,95 percent), share named ceiling/none/floor at 0.24 | BACK inside, outside (in errors), out/in 10,50,90 percent | AHEAD same')
f=lambda a:' '.join(f'{v:+.2f}' for v in np.percentile(a,[10,50,90]))
for i,k in enumerate(W.KINDS):
    x=o[o[:,0]==i]
    for j,nm in ((2,'A'),(2+n,'B')):
        y=x[:,j:j+n]; S=y[:,3]-y[:,2]+y[:,5]-y[:,4]; q=np.percentile(S,[5,50,95])
        print(f'{k if nm=="A" else "":44s}{nm} {np.median(y[:,0]):5.0f}/yr {np.median(y[:,1]):5.0f} '+' '.join(f'{v:+.2f}' for v in q)+f' {np.mean(S>.24):.2f}/{np.mean(abs(S)<=.24):.2f}/{np.mean(S<-.24):.2f}'
        +''.join(f' | {np.median(y[:,a]):+.3f}({np.median(y[:,a]/y[:,a+1]):+3.0f}) {np.median(y[:,a+2]):+.3f}({np.median(y[:,a+2]/y[:,a+3]):+3.0f}) ratio {f(y[:,a+2]/y[:,a])} diff/err {f(y[:,a+4]/y[:,a+5])}' for a in (6,12)))
