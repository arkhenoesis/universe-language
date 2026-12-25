"""Exact check (sympy) that a real model with independent sources reaches F = 6 sqrt6 in the 3-6-3 test without loss.
A and B share the real, maximally entangled state of two 4-level systems; C always says -1, so its source is not needed.
For M on A and a real projector |v><v| on B: <M x |v><v|> = v^T M v / 4."""
import sympy as s, itertools
C=s.Matrix([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]]); O=C/s.sqrt(3); I=s.eye(4)
assert (O.T*O-I).applyfunc(s.simplify)==s.zeros(4) and O.T==-O
def D(i): return s.diag(*[1 if k in (0,i) else 0 for k in range(4)])
A={i:(s.sqrt(6)/2*(D(i)-O.T*D(i)*O)).applyfunc(s.simplify) for i in (1,2,3)}
for i in A: assert A[i].T==A[i] and (A[i]*A[i]-I).applyfunc(s.simplify)==s.zeros(4)
print("A1, A2, A3 are real, symmetric, with square 1")
F=0
for h in itertools.permutations((1,2,3)):
    sg=s.LeviCivita(*h); basis=I if sg==1 else O.T
    val=0
    for b in range(4):
        S=s.zeros(4)
        for z in (1,2,3): S+=sg*(-1)**(int(z==b)+int(b==0))*A[h[z-1]]*(-1)
        # B may give its four outcomes any names: take the best basis vector for each b, all different
        val=val+0; row=[s.simplify((basis[:,k].T*S*basis[:,k])[0]/4) for k in range(4)]
        k=max(range(4),key=lambda k:s.N(row[k])); val+=row[k]
        used=(k,) if b==0 else used+(k,)
    assert len(set(used))==4; print("setting",h,"sign",sg,"gives",s.simplify(val)); F+=val
print("F =",s.simplify(F),"=",s.N(F))
