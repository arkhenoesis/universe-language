"""S-0028: do the rows of the platform table speak of the same thing?
Own four-qubit program (A, B1, B2, C). No data opened: only numbers printed in the papers.
Reading errors: chance e that an answer bit is turned. Seeds fixed."""
import numpy as np, itertools
rng = np.random.default_rng(28)
I = np.eye(2); X = np.array([[0,1],[1,0]]); Y = np.array([[0,-1j],[1j,0]]); Z = np.diag([1.,-1])
P = [I, X, Y, Z]
def kron(*m):
    r = np.eye(1)
    for a in m: r = np.kron(r, a)
    return r
# Bell states by (phase bit p, parity bit q): (Z^p X^q on the second qubit of phi+)
phi = np.array([1,0,0,1]) / np.sqrt(2)
def bell(p, q): return kron(I, np.linalg.matrix_power(Z,p) @ np.linalg.matrix_power(X,q)) @ phi
B = {(p,q): np.outer(bell(p,q), bell(p,q).conj()) for p in (0,1) for q in (0,1)}
sg = {b: {k: np.real(np.trace(B[b] @ kron(s, s))) for k, s in zip('xyz', (X,Y,Z))} for b in B}
E = sum(np.kron(np.outer(np.eye(2)[i], np.eye(2)[j]), np.outer(np.eye(2)[i], np.eye(2)[j])) for i in (0,1) for j in (0,1))
def flip(e): return np.array([[1-e[0], e[1]], [e[0], 1-e[1]]])      # column = true answer, row = answer read
def run(rho, vB=1.0, eA=(0,0), eB=(0,0), eC=(0,0)):
    """Renou score, Batle score, mean quality after the swap (state only, reading errors not in it)."""
    M = {b: vB*B[b] + (1-vB)*np.eye(4)/4 for b in B}
    sub = {}
    r = rho.reshape([2]*8)
    for b in B:
        m = M[b].reshape(2,2,2,2)
        sub[b] = np.einsum('abcdefgh,fgbc->adeh', r, m).reshape(4,4)     # not normalised
    Fbar = sum(np.real(np.trace(sub[b] @ B[b])) for b in B)
    fA, fB, fC = flip(eA), flip(eB), flip(eC)
    def corr(OA, OC, sign):
        """sum over outcomes of a*c*sign(b read), with reading errors"""
        wa, Va = np.linalg.eigh(OA); wc, Vc = np.linalg.eigh(OC); tot = 0
        for b in B:
            for ia, ic in itertools.product((0,1),(0,1)):
                va, vc = Va[:,ia], Vc[:,ic]; v = np.kron(va, vc)
                pr = np.real(v.conj() @ sub[b] @ v)
                ta, tc = int(wa[ia] < 0), int(wc[ic] < 0)
                Ea = fA[0,ta]-fA[1,ta]; Ec = fC[0,tc]-fC[1,tc]
                Eb = sum(fB[p,b[0]]*fB[q,b[1]]*sign[(p,q)] for p in (0,1) for q in (0,1))
                tot += pr*Ea*Ec*Eb
        return tot
    S = dict(x=X, y=Y, z=Z); ren = 0; bat = 0
    for u, w in (('z','x'),('z','y'),('x','y')):
        for s in (1,-1):
            OC = (S[u] + s*S[w])/np.sqrt(2)
            ren += corr(S[u], OC, {b: sg[b][u] for b in B}) + s*corr(S[w], OC, {b: sg[b][w] for b in B})
    for k in 'xyz': bat += 6*corr(S[k], S[k], {b: sg[b][k] for b in B})  # six middle bases, all alike here
    return ren, bat, Fbar
def link(tx, ty, tz):  # Bell-diagonal link near phi+, given sizes of the three agreements
    return (np.eye(4) + tx*kron(X,X) - ty*kron(Y,Y) + tz*kron(Z,Z))/4
R2 = 7.6605; BT = 6*np.sqrt(6)
ideal = np.kron(link(1,1,1), link(1,1,1))
print("== Known answers")
print("perfect parts: Renou %.4f (8.4853), Batle %.4f (18), quality %.4f" % run(ideal))
for v1,v2,vB in ((.96,.96,1),(.9,.8,.7)):
    r = run(np.kron(link(v1,v1,v1), link(v2,v2,v2)), vB); print("white noise", v1, v2, vB, "Batle %.4f, 18*product %.4f" % (r[1], 18*v1*v2*vB))
print("useless reading at A (error 1/2): Renou %.1e Batle %.1e" % run(ideal, eA=(.5,.5))[:2])
print("needed middle visibility from 0.970, white noise: %.4f" % (BT/18/((4*.97-1)/3)**2))
print("== 1. Is white noise needed? Random noise of any shape on the four qubits")
worst = [0,0]
for t in range(40):
    G = rng.normal(size=(16,16)) + 1j*rng.normal(size=(16,16)); N = G @ G.conj().T; N /= np.trace(N).real
    H = rng.normal(size=(16,16)) + 1j*rng.normal(size=(16,16)); H = (H+H.conj().T)*rng.uniform(0,.05)
    w, V = np.linalg.eigh(H); U = V @ np.diag(np.exp(1j*w)) @ V.conj().T
    q = rng.uniform(0,.4); rho = (1-q)*U@ideal@U.conj().T + q*N
    r, b, F = run(rho)
    worst[0] = max(worst[0], abs(r - 2*np.sqrt(2)*(4*F-1))); worst[1] = max(worst[1], abs(b - 6*(4*F-1)))
print("largest gap to 2 root2 (4F-1): %.1e; to 6(4F-1): %.1e, 40 random cases" % tuple(worst))
print("== 2. Chen 2022 (printed: 0.952(1), 8.09(1), both after a reading correction)")
f = lambda F: 2*np.sqrt(2)*(4*F-1)
s = np.hypot(.01, 8*np.sqrt(2)*.001)
print("score that belongs to 0.952: %.3f +- %.3f; printed 8.09; gap %.3f = %.1f errors" % (f(.952), 8*np.sqrt(2)*.001, 8.09-f(.952), (8.09-f(.952))/s))
print("quality that belongs to 8.09: %.4f; both above 0.9271: yes" % ((8.09/2/np.sqrt(2)+1)/4))
def bis(g, a, b):
    for _ in range(60):
        m = (a+b)/2
        if g(a)*g(m) <= 0: b = m
        else: a = m
    return (a+b)/2
v = 8.09/(6*np.sqrt(2)); base = np.kron(link(v,v,v), link(1,1,1))
print("score with equal reading error e on all four qubits, start 8.09:")
for e in (0,.0034,.005,.01,.02,.03): print("   e = %.4f  score %.3f" % (e, run(base, eA=(e,e), eB=(e,e), eC=(e,e))[0]))
for name, mk in (("equal both ways", lambda e:(e,e)), ("only 1 read as 0", lambda e:(0,2*e))):
    print("border e (%s, mean over 0 and 1): %.4f from 8.09;" % (name, bis(lambda e: run(base, eA=mk(e), eB=mk(e), eC=mk(e))[0]-R2, 0, .05)), end=' ')
    v2 = (4*.952-1)/3; b2 = np.kron(link(v2,v2,v2), link(1,1,1))
    print("%.4f from 0.952" % bis(lambda e: run(b2, eA=mk(e), eB=mk(e), eC=mk(e))[0]-R2, 0, .05))
print("== 3. Saha 2024 (printed: raw; P 0.990/0.996, C 0.948/0.949; reading right in more than 99.5 percent)")
need = BT/18
for n,(p1,c1),(p2,c2) in (("both links psi+",(.990,.948),(.990,.948)),("both links psi-",(.996,.949),(.996,.949))):
    a = run(np.kron(link(c1,c1,2*p1-1), link(c2,c2,2*p2-1)))[1]/18; print("%s: links leave %.4f, middle needs %.4f" % (n, a, need/a))
lo = [((x,1,1),(x,1,1)) for x in (3*.96-2,)][0]; hi = ((3*.96-2,1,1),(1,3*.96-2,1))
for n,(l1,l2) in (("same direction hurt",lo),("other direction hurt",hi)):
    a = run(np.kron(link(*l1), link(*l2)))[1]/18; print("quality 0.970, %s: middle needs %.4f" % (n, need/a))
for dF in (-.004,.004): print("quality %.3f: middle needs %.4f" % (.97+dF, need/((4*(.97+dF)-1)/3)**2))
base = need/.96**2
print("middle's own two readings are already in the raw links; at error 0.005 each the demand falls to %.4f" % (base*(1-2*.005)**2))
print("if a share d of pairs per link is thrown away after the reading and must count as zero:")
for d in (0,.005,.01,.02,.04): print("   d = %.4f  middle needs %.4f, with the reading credit %.4f" % (d, base/(1-d)**2, base/(1-d)**2*.99**2))
print("   border d where even a perfect middle fails: %.4f" % (1-np.sqrt(base)))
x = .24*.02/.73; y = 1*(.24*.02)/(.49*1)
print("   d from printed numbers (24 percent wrong decay, polariser passes under 2 percent, 49 percent right decay): under %.4f if both kinds are collected alike, under %.4f if the wrong kind is collected twice as well" % (1-(1/(1+y))**2, 1-(1/(1+2*y))**2))
print("printed in the journal version: the check that throws pairs away gave at least 0.01 of quality. Without it the quality is at most 0.960:")
for g in (.01,.02,.03):
    n = need/((4*(.97-g)-1)/3)**2; print("   gain %.2f: middle needs %.4f; with the largest reading credit %.4f" % (g, n, n*.99**2))
print("   border gain where even a perfect middle fails: %.4f" % (.97-(3*np.sqrt(need)+1)/4))
print("== 4. Pompili 2021 (printed: reading corrected): 0.551 -> Batle %.2f; best single outcome 0.587 -> %.2f; needs %.2f" % (6*(4*.551-1), 6*(4*.587-1), BT))
