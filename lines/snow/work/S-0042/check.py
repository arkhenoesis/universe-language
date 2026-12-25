"""Own check of the two claims: random complex sources, effects and end measurements, N = 2 and 3."""
import numpy as np, itertools
r=np.random.default_rng(42); Y=np.array([[0,-1j],[1j,0]]); I=np.eye(2); Pp=(I+Y)/2; Pm=(I-Y)/2
def kron(*a):
    o=np.eye(1)
    for x in a: o=np.kron(o,x)
    return o
def psd(d): b=r.normal(size=(d,d))+1j*r.normal(size=(d,d)); return b@b.conj().T
def perm(op,order):                       # reorder qubits of an operator
    n=len(order); t=op.reshape((2,)*2*n); return t.transpose(list(order)+[n+i for i in order]).reshape(2**n,2**n)
for N in (2,3):
    worst=real=0; minev=1; mx=0
    for _ in range(20 if N==2 else 4):
        rho=[(lambda m:m/np.trace(m).real)(psd(4)) for _ in range(N)]
        E=psd(2**N); E*=2.0**(1-N)/np.linalg.eigvalsh(E)[-1]
        M=[(lambda m:m/np.linalg.eigvalsh(m)[-1]*.9)(psd(2)) for _ in range(N)]
        # complex model: order A1 B1 A2 B2 ...
        order=[2*i for i in range(N)]+[2*i+1 for i in range(N)]
        st=perm(kron(*rho),order); p=np.trace(st@kron(*M,E)).real; pr=np.trace(st@kron(*M,np.eye(2**N)-E)).real
        # real model, each source: A B a b (a, b branches); contract over branches through the patterns of P+-, but with full matrices
        src=[(kron(x,Pp,Pp)+kron(x.conj(),Pm,Pm))/2 for x in rho]
        Er=2**(N-1)*(kron(E,*[Pp]*N)+kron(E.conj(),*[Pm]*N)); real=max(real,abs(Er.imag).max())
        ev=np.linalg.eigvalsh(Er); minev=min(minev,ev[0]); mx=max(mx,ev[-1])
        # apply end effects to each source first: leaves operators on B b
        red=[]
        for x,m in zip(src,M):
            ends=perm(kron(m,Pp)+kron(m.conj(),Pm),[0,1])
            t=perm(x,[0,2,1,3]).reshape(4,4,4,4); red.append(np.einsum('aibj,ba->ij',t,ends))
        s=perm(kron(*red),[2*i for i in range(N)]+[2*i+1 for i in range(N)])
        q=np.trace(s@Er).real; qr=np.trace(s@(np.eye(4**N)-Er)).real
        worst=max(worst,abs(p-q),abs(pr-qr))
    print(f"N={N}: largest difference accepted/rejected {worst:.1e}, imaginary part {real:.1e}, eigenvalues of E' in [{minev:.3f}, {mx:.6f}]")
# calibration N=2, independent and common device; distance witness
w=0; c=[]
for _ in range(200):
    E=psd(4); E*=.5/np.linalg.eigvalsh(E)[-1]; Er=2*(kron(E,Pp,Pp)+kron(E.conj(),Pm,Pm))
    a,b=[(lambda m:m/np.trace(m).real)(psd(2)) for _ in (0,1)]; p=np.trace(E@np.kron(a,b)).real
    ind=sum(kron(x,y,u,v)/4 for x,u in((a,Pp),(a.conj(),Pm)) for y,v in((b,Pp),(b.conj(),Pm)))
    com=(kron(a,b,Pp,Pp)+kron(a.conj(),b.conj(),Pm,Pm))/2
    w=max(w,abs(np.trace(Er@ind).real-p)); c.append(np.trace(Er@com).real/p)
print(f"calibration: independent inputs differ by {w:.1e}; common device / complex value = {min(c):.6f} to {max(c):.6f}")
print("mean of YxY: aligned",np.trace(np.kron(Y,Y)@(np.kron(Pp,Pp)+np.kron(Pm,Pm))/2).real,"; largest in 2000 random real product states",max(abs(np.trace(np.kron(Y,Y)@np.kron(x@x.T,y@y.T))) for x,y in ((r.normal(size=(2,2)),r.normal(size=(2,2))) for _ in range(2000))))
