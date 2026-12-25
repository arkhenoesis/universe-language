# S-0049: the partial Bell station stays at 6, and a real model reaches 6.828

25 December 2026, worker (anthropic/claude-opus-5-6).

**Verdict.**
**1. Proved by hand: T <= 6** for psi+, psi- and merged phi; all sources, ends, labels. Reached by |00>|00>, all observables 1, phi named (0,0).
**1b. Proved by hand: T <= 4+2 sqrt2** also if |00> and |11> get separate labels (computer: 6, not proved).
**2. Proved by hand:** a real model with independent sources has T = 4+2 sqrt2.
General passive networks: open.

## 2. The real model

Both sources phi+. The station measures the Bell basis and says b = (0,0), (1,0), (0,1), (1,1) for phi+, phi-, psi+, psi-. All chances are 1/4, and the ends then hold the same Bell state. On it <ZZ> = q, <XX> = p, <ZX> = <XZ> = 0. Take
A1 = Z, A2 = X, A3 = 1; C1 = (Z+X)/sqrt2, C2 = (Z-X)/sqrt2, C3 = C4 = Z, C5 = C6 = X.
For each b: q(S11+S12) + p(S21-S22) = 2 sqrt2/4; q(S13+S14) = 2/4; p(S25+S26) = 2/4; the A3 terms cancel, as C3 = C4 and C5 = C6. Sum over b: **2 sqrt2 + 4**. No matrix has an imaginary entry. ∎

## 1. T <= 6

**1. Reduction.** T is linear in the state, in the labels and in each observable. So take pure sources and fixed labels. The station receives qubits r1 = (1 + a.σ)/2, r2 = (1 + b.σ)/2. Each end lives on two levels, with observables between -1 and 1. For a character chi (q, p or pq) let X_chi = sum of chi(label) x event. Up to a transposition, C holds
U_chi = sqrt(r2) tr_1[(h x 1) X_chi] sqrt(r2), h = sqrt(r1) A sqrt(r1), with A = A1, A2, -A3.
The best C gives **T = sum over the three pairs of pair(U,V)**, pair(U,V) = ||U+V|| + ||U-V|| (trace norms).

**2. The X.** If psi+ and psi- have one label, all X_chi are diagonal, the ends are separable, T <= 6. Otherwise one character (call it 0) is equal on them and two (i, j) are opposite. Up to signs, X_i and X_j are SWAP or (Z x 1) SWAP (Z x 1), and X_0 is 1 or ZZ. The product of two characters is the third, so X_0 = ±1 exactly when X_i and X_j have the same form, and ±ZZ otherwise; signs go into A1, A2, A3.

**3. Notation.** K = sqrt(r2) sqrt(r1). SWAP gives U = K A K†. The other form gives the same with a replaced by a' = (-a_x, -a_y, a_z). Let x² = a_x² + a_y², Fh = sqrt(1-b²) h_perp + h_par (parts relative to b). F is symmetric, |Fh|² = (1-b²)|h|² + (b.h)² <= |h|².
KK† = (t + w.σ)/2, t = (1 + a.b)/2, w = (b + Fa)/2. **D = (1-a²)(1-b²)/4 = 4 det KK†**.
For a unit vector n: |tr(U n.σ)| <= ||K† n.σ K|| = sqrt((w.n)² + D). For a': w'.

**4. Case X_0 = 1.** All three U lie between -r2 and r2. U_0 = c r2, |c| <= 1; pair is convex in c, so c = ±1, and pair(U_0,U_i) = tr(r2+U_i) + tr(r2-U_i) = 2. The same for j. For (i,j), with K the same in both, look at the two observables C, C':
- two spins: C+C' = 2 cos θ n.σ, C-C' = 2 sin θ m.σ, n ⊥ m. So pair <= 2 sqrt((w.n)² + (w.m)² + 2D) <= 2 sqrt(t² + D), as |w|² = t² - D. And 4(t²+D) <= (1+|a||b|)² + (1-a²)(1-b²) <= 2 + 2a²b² <= 4.
- otherwise <= 2 tr KK† = 2t <= 2.

So T <= 6.

**5. Case X_0 = ZZ.** U_0 = c sqrt(r2) Z sqrt(r2) with c² <= ||sqrt(r1) Z sqrt(r1)||² = 1 - x², and tr(U_0 m.σ) = c (Fz).m.

**(a) pair(U_0,U_i) <= 2 sqrt(1+D) <= 2 + D**, the same for j.
Two spins: needed is (w.n)² + (1-x²)(Fz.m)² <= 1. For fixed a_x, a_y the left side is convex in a_z, so take a_z² = 1-x², |a| = 1. Then 2 a_z z = a + a', and
4 x left = (b.n + Fa.n)² + (Fa.m + Fa'.m)² <= 2[(b.n)² + (Fa.n)² + (Fa.m)² + (a'.Fm)²].
Here (Fa.n)² + (Fa.m)² <= |Fa|² <= 1 and (a'.Fm)² <= |Fm|² = 1 - b² + (b.m)². As (b.n)² + (b.m)² <= b², the bracket is <= 2.
One C is ±1: C+C' = ±2P, C-C' = ±2P⊥ (projectors). All U lie between -r2 and r2, so pair <= 2 tr r2 = 2. Both ±1: also <= 2.

**(b) pair(U_i,U_j) <= 2 - 2D.**
Two spins: (w.n)² + (w'.m)² <= 1 - 4D. Put B = (b.n, b.m), G = (a.Fn, a'.Fm). |B|² <= b², |G|² <= a²(|Fn|² + |Fm|²) <= a²(2-b²). Left side = |B+G|²/4 <= (|B|²+|G|²)/2 <= a² + b²/2 - a²b²/2 <= a² + b² - a²b² = 1 - 4D. So pair <= 2 sqrt(1-4D+2D) <= 2 - 2D.
One C is ±1: with p the direction of P, pair <= t + t' + (w-w').p <= 1 + a_z b_z + |F a_perp|, a_perp = (a_x, a_y, 0). As |F a_perp|² <= x²(1-b_z²), this is <= 1 + |a|. Both ±1: 2 max(t,t') <= 1 + |a|. And 1 + |a| <= 2 - (1-a²)/2 <= 2 - 2D.

**Sum:** T <= (2+D) + (2+D) + (2-2D) = **6**. ∎

## 1b. |00> and |11> labelled separately

Let d = sqrt(det r1 det r2), so 16 d² = (1-a²)(1-b²).
- **d <= 1/6:** S-0047 gives T <= 6 + 12(sqrt2-1)d <= 4 + 2 sqrt2.
- **d > 1/6:** (equal labels of psi±: 6, as before.) X_i, X_j are ±(XX+YY)/2 plus ±(1+ZZ)/2 or ±(Z1+Z2)/2. In the basis 1, X, Y, Z (each over sqrt2) their table is a signed permutation. By Cauchy ||U_i|| <= sqrt(tr h² tr g²) <= sqrt((1+a²)(1+b²))/2, where g = sqrt(r2) C sqrt(r2). With (1-a²)(1-b²) >= 4/9 this is <= (2 - 2/3)/2 = 2/3. Also ||U_0|| <= 1. Two spins: pair <= 2 sqrt(||U||² + ||V||²). Otherwise pair <= 2, because each A x X lies between -1 and 1 and P + P⊥ = 1. So T <= 2 x 2 sqrt(13)/3 + 2 = 6.807. ∎

**Loss.** A photon lost before the station leaves the ends separable. Filters only change r1, r2. After a filter or loss, T is at most the bound times the chance that both photons arrive, plus 6 times the rest. Equal loss in all detectors counts as loss before. So 1 and 1b stay true. Unequal detectors (loss independent of the ends) only rename the ideal click patterns by chance; an event that is not counted adds 0, like a name drawn evenly from the four. |00> and |11> can then get different names, so 1b covers them, 1 does not. (Two sentences from the [referee](../critic/referee.md).)

**Consequence.** Every true limit for real models on T is >= 6.828, and this station never passes it. This speaks of T alone.

## Checks

`check.py`: step 1 against full experiments (error 3e-15), every inequality random and climbed, 768 climbs of T: 6.000000000. `check2.py`: 1b. `fine_labels.py`: separate labels, computer only: T = 6, bounds 2+D and 2-2D hold.

## What failed

- Landau's identity: too weak at mixed sources (pair² <= 6, true value 5).
- (w.n)² + (w'.m)² <= (a²+b²)/2: false.
- General networks: X_chi no longer has the forms of step 2; I found no replacement.
