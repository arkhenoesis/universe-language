"""The search of search.py where R fell most (strip, triangle; contrast 3, 10, 100), many more steps, goes on until it stands still."""
import re
src=open('search.py').read()
src=src.replace("k=['disc','L','strip','triangle'][q%4]; C=[2,1.05,10,1000][(q+q//4)%4]; n=[5,4,6,7][(q+q//8)%4]","k=['strip','triangle'][q%2]; C=[10,3,100][q%3]; n=[5,6,7,5][q%4]")
src=src.replace("maxiter=40,maxfun=50","maxiter=400,maxfun=450,ftol=1e-7,gtol=1e-9")
i=src.index("    # second goal"); j=src.index("    allR.append")
src=src[:i]+"    allR.append((C,b*z['lam']/l0)); print('%-8s n %d C %-4g %-17s R start %.3f end %.4f after %d steps, rechecked %.4f lam2 %.2e err %.0e raw %.0e | cells at 1, at C, between: %d %d %d%s'%(k,n,C,kind,a0,r.fun,r.nit,b*z['lam']/l0,z['lam'],z['err'],z['raw'],(r.x<1e-4).sum(),(r.x>1-1e-4).sum(),((r.x>=1e-4)&(r.x<=1-1e-4)).sum(),'  <<< POSITIVE' if z['lam']>5*z['err'] else ''),'%.0fs'%(time.time()-t0),flush=True)\n"+src[src.index("for C in sorted"):]
exec(src)
