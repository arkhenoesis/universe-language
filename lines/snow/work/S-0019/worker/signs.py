"""S-0019, second route for undoable steps (R1), and the other worlds (P4).
1. Real worlds: a step fixing all answers sends a sharp state u to a sharp state u' with u'_i = +-u_i. So as a linear
   map it multiplies each place ij by a sign s_ij. We go through ALL sign tables (also those that are no proper step),
   for 2 to 5 levels: twice is nothing for each. Those that keep sharp states sharp are counted: 2^(n-1) are expected.
2. Quaternions diag(1, i, ..): twice is not nothing. Balls of dimension 3 to 7: quarter turn about the axis."""
import itertools, numpy as np
rng = np.random.default_rng(5)
for n in range(2, 6):
    pairs = list(itertools.combinations(range(n), 2)); good = 0; bad = 0
    us = [u/np.linalg.norm(u) for u in rng.normal(size=(20, n))]
    for s in itertools.product((1, -1), repeat=len(pairs)):
        t = np.ones((n, n))
        for (i, j), v in zip(pairs, s): t[i, j] = t[j, i] = v
        bad += not np.array_equal(t*t, np.ones((n, n)))
        good += all(np.linalg.norm(t*np.outer(u, u) @ (t*np.outer(u, u)) - t*np.outer(u, u)) < 1e-9 for u in us)
    print(f"real, {n} levels: sign tables {2**len(pairs)}, not nothing after two times {bad}, proper steps {good}, expected {2**(n-1)}")
def q(a, b):                                    # quaternion product
    w, x, y, z = a; W, X, Y, Z = b
    return np.array([w*W-x*X-y*Y-z*Z, w*X+x*W+y*Z-z*Y, w*Y-x*Z+y*W+z*X, w*Z+x*Y-y*X+z*W])
i_star = np.array([0, -1., 0, 0]); x12 = np.array([1., 0, 0, 0])
print("quaternions, step diag(1, i): place 12 goes from", x12, "after two times to", q(q(x12, i_star), i_star))
for d in range(3, 8):
    R = np.eye(d); R[1:3, 1:3] = [[0, -1], [1, 0]]
    print(f"ball of dimension {d}: answer axis kept {np.allclose(R[0], np.eye(d)[0])}, twice is nothing {np.allclose(R@R, np.eye(d))}")
