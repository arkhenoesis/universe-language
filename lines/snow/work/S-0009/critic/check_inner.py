"""Critic 1: even sheet, contacts inside and on the rim. Table (|z-w| |1-z w*|)^(1/s), zero diagonal: second/first eigenvalue. 40 digits, fixed seed."""
import mpmath as mp, random
mp.mp.dps = 40; r = random.Random(12)
for s in (1, mp.mpf('1.3'), 3, 20, mp.mpf('0.95'), mp.mpf('0.6')):
    top = -mp.inf; many = 0
    for t in range(60):
        n = r.randint(4, 9); z = [mp.mpf(r.choice([1, 1-10**-r.uniform(0, 6), r.random()]))*mp.expjpi(2*r.random()) for _ in range(n)]
        P = mp.matrix(n, n)
        for i in range(n):
            for j in range(n):
                if i != j: P[i, j] = (abs(z[i]-z[j])*abs(1-z[i]*mp.conj(z[j])))**(1/mp.mpf(s))
        e = sorted(mp.eigsy(P, eigvals_only=True)); top = max(top, e[-2]/e[-1]); many += e[-2] > mp.mpf('1e-30')
    print("conductance %-5s largest second/first eigenvalue %10s   tables with two positive ones: %d of 60" % (mp.nstr(s, 3), mp.nstr(top, 3), many))
