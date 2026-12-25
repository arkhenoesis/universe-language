"""Names with the full rule. Columns 0-19 finder A, 20-39 finder B."""
import sys, numpy as np, worlds as W
o=np.concatenate([np.load(f) for f in sys.argv[1:]]); n=20
def parts(y):
    S=y[:,3]-y[:,2]+y[:,5]-y[:,4]
    return S,(y[:,10]/y[:,11]>4)&(y[:,8]/y[:,6]<.35)&(y[:,6]>0),(y[:,16]/y[:,17]>3)&(y[:,14]/y[:,12]<.35)&(y[:,12]>0),y[:,18],y[:,19]
if __name__=='__main__':
    print(f'{len(o)//len(set(o[:,0]))} cases for each world. first forecast, A alone | B alone | both agree: ceiling/none/floor || of ALL cases: floor and second forecast passed; ceiling and second passed || second forecast alone: BACK both finders, AHEAD finder B || power, wait finder B 10,50,90 %')
    q=lambda a:' '.join(f'{v:+.2f}' for v in np.percentile(a,[10,50,90]))
    for i,k in enumerate(W.KINDS):
        if not (o[:,0]==i).any(): continue
        x=o[o[:,0]==i][:,2:]; A=parts(x[:,:n]);B=parts(x[:,n:]); t=lambda S:f'{np.mean(S>.24):.2f}/{np.mean(abs(S)<=.24):.2f}/{np.mean(S<-.24):.2f}'
        fl=(A[0]<-.24)&(B[0]<-.24); ce=(A[0]>.24)&(B[0]>.24); bk=A[1]&B[1]; ah=B[2]&(B[3]>.75*B[4])&(B[3]>.08)
        print(f'{W.KINDS[k]} {k:44s} {t(A[0])} | {t(B[0])} | {ce.mean():.2f}/{1-ce.mean()-fl.mean():.2f}/{fl.mean():.2f} || {np.mean(fl&bk):.2f} {np.mean(ce&ah):.2f} || {bk.mean():.2f} {ah.mean():.2f} || {q(B[3])} , {q(B[4])}')
