"""S-0021 worker: what can be restored of 'both together' when some copies are missing?
Own cases only, no data. State: a|0>|E0> + b|1>|E1>, E0 and E1 pure states of n two-level copies.
Three numbers for each case, as a share of the starting coherence |a b|:
  prod   = product over the missing copies of the fidelity of each copy's own two states (the page's rule;
           for unlinked pure copies this is the size of the inner product)
  joint  = fidelity of the two states of the missing part taken as a whole (my derivation)
  done   = coherence really left in the system after an explicit step on the held part, by full simulation
  search = best of a blind hill climb over steps on the held part; it knows no formula
Numbers are root fidelities. Run: python3 missing.py (needs numpy)
"""
import numpy as np
rng = np.random.default_rng(21)

def split(E, n, miss):
    held = [k for k in range(n) if k not in miss]
    return np.transpose(E.reshape([2]*n), held+list(miss)).reshape(2**len(held), 2**len(miss))

def root(r):
    w, v = np.linalg.eigh(r); return (v*np.sqrt(np.clip(w, 0, None))) @ v.conj().T

def fid(r0, r1): return np.linalg.svd(root(r0) @ root(r1), compute_uv=False).sum()

def reduced(E, n, miss):
    m = split(E, n, miss); return m.T @ m.conj()

def prod(E0, E1, n, miss):
    return float(np.prod([fid(reduced(E0, n, [k]), reduced(E1, n, [k])) for k in miss]))

def joint(E0, E1, n, miss): return fid(reduced(E0, n, miss), reduced(E1, n, miss))

def left(E0, E1, n, miss, U, a=0.6, b=0.8):
    """apply U on the held part if the fact is 1, then trace out everything but the system; share of |ab|"""
    psi = np.stack([a*split(E0, n, miss), b*(U @ split(E1, n, miss))]).reshape(2, -1)
    rho = psi @ psi.conj().T
    assert abs(rho[0, 0]-a*a) < 1e-9 and abs(rho[1, 1]-b*b) < 1e-9      # the fact is untouched
    return abs(rho[0, 1])/(a*b)

def best_step(E0, E1, n, miss):
    C = split(E1, n, miss) @ split(E0, n, miss).conj().T
    u, s, vh = np.linalg.svd(C); return (u @ vh).conj().T

def ru(d):
    q, r = np.linalg.qr(rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)))
    return q*(np.diag(r)/abs(np.diag(r)))

def climb(E0, E1, n, miss, steps=1500):
    d = 2**(n-len(miss)); best = 0
    for start in range(2):
        U = ru(d); f = left(E0, E1, n, miss, U); size = 0.5
        for _ in range(steps):
            g = rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)); g = (g-g.conj().T)*size/d
            V = np.linalg.solve(np.eye(d)-g/2, np.eye(d)+g/2) @ U
            h = left(E0, E1, n, miss, V)
            if h > f: U, f = V, h; size = min(size*1.3, 1)
            else: size = max(size*0.97, 1e-4)
        best = max(best, f)
    return best

def kron(vs):
    out = np.ones(1, complex)
    for v in vs: out = np.kron(out, v)
    return out
def rv(d):
    v = rng.normal(size=d)+1j*rng.normal(size=d); return v/np.linalg.norm(v)
def basis(n, i): v = np.zeros(2**n, complex); v[i] = 1; return v

def unlinked(n): return kron([rv(2) for _ in range(n)]), kron([rv(2) for _ in range(n)])
def passed_on(n, p=0.9):
    """a first note is right with chance p; the other n-1 notes are perfect copies of the first note"""
    z, o = basis(n, 0), basis(n, 2**n-1); s, t = np.sqrt(p), np.sqrt(1-p)
    return s*z+t*o, t*z+s*o
def sign_only(n):
    """copies start linked (all 0 plus all 1); the fact 1 turns the sign, by a touch on one copy"""
    z, o = basis(n, 0), basis(n, 2**n-1); return (z+o)/2**.5, (z-o)/2**.5
def stirred(n):
    U = ru(2**n); return U[:, 0], U[:, 1]
def linked(n): return rv(2**n), rv(2**n)

print("case                              n missing    prod    joint     done   search")
def show(name, pair, n, miss, do_search=True):
    E0, E1 = pair; p, j = prod(E0, E1, n, miss), joint(E0, E1, n, miss)
    d = left(E0, E1, n, miss, best_step(E0, E1, n, miss))
    s = climb(E0, E1, n, miss) if do_search and n-len(miss) <= 3 else float('nan')
    print(f"{name:32s} {n:2d} {len(miss):4d} {p:11.6f} {j:8.6f} {d:8.6f} {s:8.6f}")
    assert abs(j-d) < 1e-6 and not s > j+1e-6
    return p, j
for m in (0, 1, 2, 3): show("unlinked, random", unlinked(4), 4, list(range(m)))
for n, m in ((4, 1), (4, 2), (4, 3), (4, 4), (10, 1), (10, 5), (10, 10)):
    show("note 90% right, then passed on", passed_on(n), n, list(range(n-m, n)))
for n, m in ((2, 1), (2, 2), (4, 3), (4, 4)): show("linked start, sign only", sign_only(n), n, list(range(m)))
for m in (2, 4, 6, 8): show("stirred, nothing unknown", stirred(8), 8, list(range(m)))
z, o = basis(4, 0), basis(4, 15)
show("one perfect copy, 1 missing", (z, o), 4, [0]); show("one perfect copy, 0 missing", (z, o), 4, [])

print("\nMany random cases, 2 to 6 copies, every number of missing ones")
def count(make, tries=1500):
    over = under = bad = above_min = 0; worst = 0
    for _ in range(tries):
        n = int(rng.integers(2, 7)); m = int(rng.integers(0, n+1)); miss = list(rng.choice(n, m, replace=False))
        E0, E1 = make(n); p, j = prod(E0, E1, n, miss), joint(E0, E1, n, miss)
        d = left(E0, E1, n, miss, best_step(E0, E1, n, miss))
        r = left(E0, E1, n, miss, ru(2**(n-m)))
        lo = min([1.]+[fid(reduced(E0, n, [k]), reduced(E1, n, [k])) for k in miss])
        worst = max(worst, abs(j-d)); bad += (r > j+1e-6) + (abs(j-d) > 1e-6); above_min += j > lo+1e-6
        over += j > p+1e-6; under += j < p-1e-6
    return f"rule too low {over:5d}, rule too high {under:5d}, joint wrong {bad}, joint above smallest single {above_min}, largest gap joint-done {worst:.1e}"
print("unlinked :", count(unlinked)); print("linked   :", count(linked)); print("passed on:", count(lambda n: passed_on(n, rng.uniform(.5, 1))))

print("\nCan the test fail?")
E0, E1 = unlinked(4)
print(" planted: product rule with one missing copy left out, unlinked: rule", round(prod(E0, E1, 4, [0]), 4), "true", round(joint(E0, E1, 4, [0, 1]), 4))
rho = np.array([[.36, 0], [0, .64]]); fresh = np.array([.6, .8])
print(" forbidden step (throw the system away, make a new one with the same chances): share", round(fresh[0]*fresh[1]/.48, 4),
      "although a perfect copy is missing. It gives the same state for fact 0 and fact 1, so it touches the fact.")
print("\nMixed joint state, nothing missing: half |00>, half |11>, no link to anything we hold: coherence block =",
      np.linalg.svd(np.zeros((2, 2)), compute_uv=False).sum(), "of 0.5. The page excludes this case by 'pure'.")
