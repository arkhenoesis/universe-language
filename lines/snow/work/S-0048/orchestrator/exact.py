"""Second calculation of the counterexamples with exact fractions (lengths of stays; model built anew, from the statement alone)."""
import sympy as s, itertools
Q=s.Rational
def D_sign(g,R,r,G,p):
    N=len(g); F=list(itertools.product((0,1),repeat=N)); n=len(F); r=r if isinstance(r,(list,tuple)) else [r]*N
    st=[(q,f) for q in (0,1) for f in F]; W=s.zeros(2*n)
    for i,(q,f) in enumerate(st):
        def go(q2,f2,a): W[i,st.index((q2,f2))]+=a; W[i,i]-=a
        go(1-q,f,G*(1-p) if q else G*p)
        for k in range(N):
            h=f[:k]+(1-f[k],)+f[k+1:]; go(q,h,R[k]*((1-r[k]) if f[k] else r[k]))
            if f[k]!=q: go(1-q,h,g[k])
    pi=(W.T.col_join(s.ones(1,2*n))).gauss_jordan_solve(s.zeros(2*n,1).col_join(s.ones(1,1)))[0].T
    A={0:W[:n,:n],1:W[n:,n:]}; J={0:W[:n,n:],1:W[n:,:n]}; P={0:pi[:,:n],1:pi[:,n:]}; one=s.ones(n,1); c=(P[0]*J[0]*one)[0]
    assert s.simplify(c-(P[1]*J[1]*one)[0])==0
    I={q:(-A[q]).inv() for q in (0,1)}; m={}
    for q in (1,0):                       # stay in q, then stay in 1-q
        a=P[1-q]*J[1-q]/c                 # state of the hidden parts when a stay in q begins
        m[q]=(a*I[q]*I[q]*J[q]*I[1-q]*one)[0]
        m['mean',q]=(a*I[q]*one)[0]; m['sq',q]=2*(a*I[q]*I[q]*one)[0]
    var={q:m['sq',q]-m['mean',q]**2 for q in (0,1)}; diff=m[1]-m[0]   # means cancel, they are the same in both orders
    return s.sign(diff), s.N(diff/s.sqrt(var[0]*var[1]),8)
print("2 parts, common hotter bath (minus expected):",D_sign([Q(5),Q(1,5)],[Q(1,10000),Q(5)],Q(9,10),1,Q(1,200)))
print("2 parts, both baths colder, different (plus expected):",D_sign([1,1],[10,1],[Q(1,10),Q(2,5)],1,Q(1,2)))
print("1 part, colder (plus expected):",D_sign([Q(2)],[Q(1,2)],Q(1,5),1,Q(3,5)))
print("1 part, hotter (minus expected):",D_sign([Q(2)],[Q(1,2)],Q(4,5),1,Q(3,5)))
g,R,r,G,p=s.symbols('g R r G p',positive=True)
