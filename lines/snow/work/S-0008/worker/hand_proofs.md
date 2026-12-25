# Hand proofs for S-0008: how open must a sum be for three kinds?

Main worker, 25 December 2026. Attacked by critic 1 twice ([first part](../critic/critique.md), [N1 to N6](../critic/critique_new.md)) and repaired here. N7 and N8: attacked in the third round, complete. **N9 is not attacked and open.**

**World.** Values are 0 and pairs (kind, size). Sizes are whole or rational (Theorem 1 also: real), without a largest one. x + y is a non-empty *set* of values. Equal kinds give the one value with the added size. Grouping is free: the two sets for three values are equal. 0 changes nothing. Each value has at least one opposite (0 in x + y). Opposites need not be unique. For Theorem 2 the order is free too.

**Distance.** |r - s| inside one kind, r + s between different kinds. Each kind may have its own unit; all statements hold for every choice of units.

## Theorem 1. With three or more kinds, some fixed thing can move others as far as you like

*(Attacked: complete. Best form: N1. The word "small" was not proved and is gone. The reach is needed on both sides, x + y and y + x. The ruler must let everything that is not of kind A get ever farther from A r when r grows.)*

*Exactly:* suppose that for each y there is a finite number f(y), so that no member of x + y or y + x is farther than f(y) from x, for every x. Then there are exactly two kinds.

*Lemma.* Under this condition, if A r' is in A r + C s with C not A, then r' < r. For if r' = r + d with d >= 0, then by free grouping A r + C(ns) contains A(r + nd) for every n: put C s after it, split off A(nd), use A r + C s once more. This value has a size >= r and another kind than C, so it is at least ns + r away from C(ns). But it may be at most f(A r) away. Wrong for large n.

*Proof.* Let A, C, D be kinds, A not C and A not D, with 0 in C s + D s'. Take r > f(C s). Then A r = A r + 0 lies in (A r + C s) + D s'. So some z in A r + C s has A r in z + D s'. z is nearer than r to A r, so z = A u. By the lemma u < r. By the lemma for D, A u + D s' has no A r with r > u. Contradiction. So for any two kinds A and C, every opposite of C is of kind A. With three kinds A, B, C the opposites of C would be of kind A and also of kind B. One kind alone has no opposites. QED

It needs no unique opposites, no free order, and any number of kinds (also infinitely many). Single answers are the case of one-element sets. It also kills, without any search, the widened pleccative rule, the widened half rule and every "ordinary sum plus noise", as long as the noise from y is limited by y.
Differences of sizes must be sizes (d is used as a size). The three sectors of a grid escape there.

## Theorem 2. With exactly three kinds the openness is at least 1

**Replaced by N3,** which is shorter, wider and needs no suprema. The old proof is kept here, with the gap closed that critic 1 found (case e = A u).

*Openness* w = the largest value of (greatest distance between two members of x + y) / (|x| + |y|), as a supremum over all x, y. Ordinary signs: 0.

*Proof.* The opposites of each kind lie in other kinds. With three kinds, one kind, call it A, has opposites in both others, B and C. Let R_B be the supremum of p/q over all 0 in A p + B q, and R_C the same for C.

1. *R_B infinite* (or R_C). Some fixed pair gives 0 in A p0 + B q0, others have p/q as large as we like. Take multiples with the same B: 0 in A P + B Q and 0 in A P0 + B Q with P/P0 as large as we like. Then A P + B Q contains 0 and A(P - P0). Openness -> 1.
2. *Both finite.* Choose p, b, c with 0 in A p + B b and 0 in A p + C c, both near their suprema. The triple A p, B b, C c contains B b and C c. So some e in A p + B b has B b in e + C c. e is not 0 and not of kind C (then e + C c would be one value of kind C). In the same way some e' in A p + C c has C c in e' + B b, and e' is of kind A or C.
   - *e = A u.* Then 0 is in A(p + u) + C c, so u is tiny against p, since R_C was nearly reached. *Repaired:* a cancelling pair may be multiplied but not divided. So take everything p times (whole sizes; clear denominators first). A(pu) + C(pc) contains B(pb). The pair A p, C c taken u times gives 0 in A(pu) + C(uc), so A(pu) + C(pc) also contains C(pc - uc). Distance pb + pc - uc, total pu + pc. With u/p -> 0 and p/c bounded the quotient tends to at least 1 + b/c.
   - *e = B u, u >= b.* Repeating gives A(np) + B b a member of kind B with size >= b. It also contains A((n-1)p). Openness -> 1.
   - The same for e'.
   - *Left: e = B u with u < b and e' = C u' with u' < c.* Then B b + C c contains B(b - u) + B b = B(2b - u), and also C(2c - u'). Distance 2b - u + 2c - u' > b + c. QED

## The bound is reached: "a rest of one partner"

For different kinds let A r + B s = { 0, all A u with u <= r, all B u with u <= s }. Any number of kinds, whole, rational or real sizes.

*Grouping.* Three different kinds: both ways give 0 and all rests of all three. A r + A s + B t: the left way gives 0, A up to r + s, B up to t. The right way: A r + (rests of A s) = A from r on to r + s; A r + (rests of B t) = 0, A up to r, B up to t. Together the same. A r + B s + A t: both ways give 0, A up to r + t, B up to s. QED
Greatest distance r + s, total r + s: openness exactly 1. So **the least openness for three kinds is 1.** For two kinds it is 0.

This sum still says something: never a third kind, never more than was put in of a kind.

## With odds

Let x + y be a *probability distribution* with finitely many answers; equal kinds are sure; grouping gives the same distribution. For whole sizes this is a commutative algebra with basis 1, A^u, B^u, C^u, whose product table has no negative entries, and every row adds up to 1.

**Two kinds can live so:** AB = (1 + A + B)/3. The reduction is unique, all weights stay >= 0.

**Three kinds cannot, if A1 + B1, A1 + C1 and B1 + C1 give only 0 or one of the partners.** Let 0 have positive weight in AB = pA + qB + g and in AC. Then (A - q)(B - p) = g + pq > 0, so B, and in the same way C, is a fractional linear function of A. So all three are functions on one projective line with one simple pole each, at real places a, b, c, and all are 1 at one real place t0 (weights add up to 1). Put t0 at infinity: A = 1 + l_a/(t - a), and so on. The weight of A in AB is B(a), the weight of B is A(b), the weight of 0 is 1 - A(b) - B(a) = (l_b - l_a)/(b - a) - 1.
Let x < m < y be the three poles in order. A(m) >= 0 for the function with pole x gives l_x >= -(m - x). The one with pole y gives l_y <= y - m. So l_y - l_x <= y - x: **the two outer kinds never cancel.** For the pairs (x, m) and (m, y) to cancel both, l_m - l_x > m - x and l_y - l_m > y - m, so l_y - l_x > y - x. Contradiction. So at most one of the three pairs can cancel.
*Sharper (critic 1):* the weights of 0 obey (y - x) g_xy = (m - x) g_xm + (y - m) g_my, and the outer one is <= 0. So if none is negative, all three are 0.
**The words "every value can cancel" are needed.** With one cancelling pair only, three kinds do live with odds: AB = (1 + A + B)/3, AC = C, BC = C (critic 1, exact). There C swallows A and B and has no opposite.

## Checks by computer

- [open_tables.out](open_tables.out), [open_tables2.out](open_tables2.out): three kinds, triangle rule (no answer larger than the total), 0 in A1 + B1 and A1 + C1. Openness 99/100 impossible, 1 possible in tables up to 8.
- [checks.out](checks.out): the rule "a rest of one partner", 4096 triples each for 3 and 5 kinds, no failure. Four kinds, both ways to pair opposites: 99/100 impossible, 1 possible. 20,000 partial-fraction cases: outer kinds never cancel; the product rule is right in 50 of 50.
- [size_only.out](size_only.out): openness of the *size* alone, names not counted. In tables up to total M the least possible is (M-1)/M for M = 3 to 8. So it seems that sizes alone are forced to openness 1 too. Not proved.

**What a cut-off table allows.** With the triangle rule all inner sums of a triple with total <= M are in the table. So "impossible" holds for all whole-size worlds with this rule and these opposites. "Possible" says nothing about whole worlds. Without the triangle rule neither word says anything.

---

# Second round, by hand only (N1 to N6 attacked and repaired)

## N1 (new, attacked). Theorem 1 without any ruler

**Theorem 1'.** Sizes are positive real numbers, and the difference of two different sizes is a size. Sums are non-empty sets, equal kinds give the one added value, grouping is free, 0 changes nothing, each value x has a y with 0 in x + y. Suppose

> (K) **What is large keeps its kind.** For each value y and each kind A: if r is large enough, all members of A r + y and of y + A r are of kind A.

Then there are exactly two kinds. No distance, no free order, no finite number of kinds is assumed.

*Lemma.* If A r' is in A r + C s with C not A, then r' < r. For if r' = r + d with d >= 0, free grouping gives A(r + nd) in A r + C(ns) for every n. But by (K), with the fixed thing A r and the large thing C(ns), all members are of kind C when n is large.

*Proof.* One cancelling pair and one further kind are enough. (So under (K), with three kinds *nothing ever cancels*.) Let 0 be in C s + D t, and A neither C nor D. A r lies in (A r + C s) + D t. So some z in A r + C s has A r in z + D t. For large r, z is of kind A by (K), z = A u, and u < r by the lemma. Then A u + D t contains A r with r > u, against the lemma. So for any two kinds A and C, every opposite of C is of kind A. With a third kind B, it would also be of kind B. One kind alone has no opposites. QED

**When does (K) hold?** If the reach is finite **and**, in the same ruler, A r gets as far as you like from *all* other kinds and from 0 when r grows. Both together are needed: the world of rests has the second and not (K). Rulers with the second property: strangers at distance r + s; finitely many rays in a plane at any fixed angles. The other way round fails: ordinary signs measured by the square of the size have (K) and endless reach. So Theorem 1' is stronger than Theorem 1.
**Arrows are outside,** in one sentence: *one fixed push from the side turns every arrow a little, however long it is, so nothing is ever large enough to keep its kind.* So (K) fails there, whatever the ruler. Their reach is finite in the plane, but next to each ray lie others as close as you like.

**What three kinds cost, in one sentence:** some fixed thing can still change the kind of things of any size, or wipe them out.

## N2 (new, attacked). S-0003 without Neumann's lemma

If (K) is given, Theorem 1' is already a proof of a few lines. But for single answers and finitely many kinds (K) need not be assumed. A direct proof for real sizes whose differences are sizes:

The values form a group. H_A = all A r, their opposites, and 0.
1. *Some H_A is everything.* In fact each one is. Suppose x is not in H_A. Take a size t and look at x + A(nt), n = 1, 2, 3, ... Finitely many kinds, so one kind K occurs for endlessly many n: x + A(n_i t) = K u_i. For i < j: A((n_j - n_i)t) = -K u_i + K u_j.
   - If u_j > u_i, this is K(u_j - u_i), so K = A by the names, and x = A u_i - A(n_i t) is in H_A. No.
   - u_j = u_i would give A((n_j - n_i)t) = 0. No.
   - So the u_i fall. With e = u_0 - u_1 and m = n_1 - n_0: A(mt) = -K e. Taking multiples, u_0 - u_i = e (n_i - n_0)/m. This passes u_0. But u_i > 0. No.
2. *The negative side is one kind.* All values are A q, 0 or -A q. The other kinds cut the sizes q into finitely many parts Q_K. Each is closed under sums. Each is closed under positive differences: let -A q = K a and -A q' = K b with q > q'. Then -A(q - q') = K a - K b. If a > b this is of kind K, as wanted. If b > a, then A(q - q') = K(b - a) would be of kind K, but it is of kind A. Let x be in Q_K and y in Q_L, two different parts. Among x + ny two lie in the same part; their difference is a multiple of y, so this part is Q_L; then x is a difference in it, so x is in Q_L. No. QED

Only the pigeonhole is used. (It is Neumann's idea in the smallest case. For sizes that are not real numbers, where one size can be endlessly larger than another, step 1 fails. This proof does not cover them; the one with Neumann's lemma does.)

## N3 (new, attacked). Openness is at least 1 for every finite number of kinds from three on

**Theorem 2'.** Free order. Whole or rational sizes. Three or more kinds, **finitely many**. Then w >= 1. By the rest rule the least openness is **exactly 1 for every finite number of kinds from three on.** This also replaces the longer proof of Theorem 2 above. Real sizes are open, since common multiples are used everywhere.

**"Finitely many" is essential.** Points of a plane grid, plain adding, kind = direction, size = greatest common divisor of the two coordinates: whole sizes, equal kinds add, one answer each, endlessly many kinds, openness 0. (The proof uses it in (d), to find one kind E for endlessly many r.)

Suppose w < 1. Write A ~ C if 0 is in some A p + C q. "A absorbs Q" means: some A u + Q q contains A r with r >= u. Repeating, A x + Q(nq) then contains a member A(x') with x' >= x, for every n and every x >= u.

- **(a) Opposites are tame.** Let 0 be in A p + C q. For large r all members of A r + C q are A u with u < r. *Why:* A(r - p) is a member. Another kind, or 0, would be at distance at least r - p, more than w(r + q). And if A absorbed C, then A r + C(nq) with r a multiple of p would hold a member of kind A with size >= r, and C(nq - rq/p). The openness would tend to 1.
- **(b) Each kind has only one opposite kind.** Let 0 be in A p + B b and in C q + B b, A not C. A r lies in A r + C q + B b, so by (a) in some A u + C q with u < r. So A absorbs C. In the same way C absorbs A. Then some A x + C y holds A(>= x) and C(>= y), distance >= x + y. No. *So the number of kinds is even, and three is done.*
- **(c)** If C is neither A nor its opposite A*, then A r + C s never contains 0, A* or C*. Otherwise add A, or C, and A ~ C follows.
- **(d) A absorbs C or C\*.** Let 0 be in C s + C* d. For each large r some z in A r + C s has A r in z + C* d. By (c) z is A u, C u, or of a kind E from another pair.
   - z = C u: for large u, (a) leaves only kind C in C u + C* d. For the other u, which are bounded: if u >= s, C(u - s) is a member, and A r is at least r away. If u < s, take everything N times: C(Nu) + C*(Nd) contains C*(Nd - Nud/s), of size at most Nd, and also A(Nr), at distance at least Nr, while w N(u + d) is allowed. No for large r.
   - z = E e for endlessly many r, with the same E: excluded by the lemma below.
   - So z = A u. If u >= r, A absorbs C. If u < r, A absorbs C*.
- **(e) The end.** Let A absorb Q (Q = C or C*). Let 0 be in A p + A* b, p large enough. For large t (multiples as needed) A p + Q t has a member A v with v >= p. Q t lies in z + A* b for some z in A p + Q t, and by (d), read for Q, z = Q q. Its distance to A v gives q + p <= w(p + t). So adding the fixed A* b lifts Q from q to t, by about (1 - w)t or more, with t as large as we like. Repeat, starting from a size Nx >= q: for fixed x and y, Q(Nx) + A*(Ny) has members larger than N times any number, for suitable N. But it also has N times one fixed member of Q x + A* y. So the openness would be endless. No. QED

**Lemma (no trading of names).** Let E e_j be in A r_j + C s and A r_j in E e_j + D d for r_j going to infinity, A not E. Then w >= 1.
*Idea.* Every member of A r + E e lies both in A(2r) + C s, close to "about E(2e)", and in E(2e) + D d, close to "about A(2r)". But E(2e) and A(2r) are 2e + 2r apart, as much as both allowed distances together, for w = 1.
*Exactly.* Call (r, e) allowed if for some N both E(Ne) is in A(Nr) + C(Ns) and A(Nr) in E(Ne) + D(Nd). Allowed points are closed under rational mixing, since equal kinds add.
*e_j goes to infinity too.* Suppose not; pass to a part that converges to e\*. If all e_j are equal, one fixed set E e\* + D d has endlessly large members. No. Else take P_0 with e_0 not e\* and a rational e' strictly between e_0 and e\*. Mix P_0 and P_j so that the second number is exactly e'. The share of P_j tends to (e' - e_0)/(e\* - e_0) > 0, so the first number r'_j grows without end. Then E(Ne') + D(Nd) holds A(N r'_j) and also N m, for one fixed member m of E e' + D d. The distance is at least N(r'_j - |m|), but only w N(e' + d) is allowed. No.
Now take P = P_0 + (1/2 - h)(P_j - P_0) with a small h > 0, P = (r, e). The segment from P_0 to P_j has a point (2r, e') and a point (r', 2e), as soon as 2h r_j >= (1 + 2h) r_0 and the same for e. e' differs from 2e, and r' from 2r, by a share that goes to 0 as j grows. Any member z of A r + E e (all times N) lies in A(2r) + C s, so its distance to E e' is at most w(2r + s). It lies in E(2e) + D d, so its distance to A r' is at most w(2e + d). Hence e' + r' <= w(2r + 2e + s + d). So w >= 1. QED

## N4 (new, attacked, partly open). Sizes alone

Here only |size - size| counts, also between kinds.
- **Proved, for exactly three kinds,** if some kind A cancels with two kinds at the smallest whole size, 0 in A1 + B1 and in A1 + C1. Then some e, not 0, in A1 + B1 has B1 in e + C1, and e is of kind A or B with size at least 1. If e = B u, then A n + B1 contains 0 for endlessly many n (B stays while A is used up, and what is left of B can be cancelled at the end), and also A(n - 1). Openness -> 1. The same if e = A u. (This gives (M-2)/M for total M. The tables show (M-1)/M; that number is not explained.)
- *General rule behind it:* if A ~ B and one of them absorbs the other, the openness of sizes is at least 1, in any units. (Take everything p times, so that what is left can be cancelled.)
- **Open:** three kinds in general, and four or more kinds. I found no counterexample. The tempting one, "B and C are two names for plus, sizes exact", fails: A1 + B1 = {0} and then + C1 gives only C1, the other grouping only B1.

## N5 (new, attacked). Odds: when is the picture with three points right?

*Set-up:* algebra with basis 1, A^u, B^u, C^u, finite product table without negative entries, rows add up to 1. The point where all kinds are 1 is t0.

**1. It is a curve if no answer is larger than the total.** Then there are 3N + 1 basis elements up to size N, so the dimension is one. It may be in several pieces or have corners. Three points at infinity, counted with multiplicity; two of them may be a complex pair. Isolated points and double points are possible and do no harm.

**2. "Each kind has poles only at its own point" is an extra condition, not automatic.** Example with two kinds: AB = (1 + A^2 + B^2)/3 is a hyperbola on which A and B both have poles at both points.

**3. With own poles and a curve in one piece, higher genus cannot occur, and there is no table at all.** AB has no pole at the point of C. At the point of A, B is finite, so AB has at most the pole of A itself. So AB = pA + qB + g and nothing else. Then (A - q)(B - p) is constant: genus 0, and A and B are fractional linear functions of each other, whatever pole order one began with. This is the case already proved. It also covers cancelling at other sizes only: if g = 0 for a pair, no product of powers of these two ever gives a constant. *Sharper (critic 1):* on one piece the three weights of 0 must all vanish, and then the middle kind would be constant. So not even a table without cancelling exists.
In several pieces the constant can be 0 and the curve need not be a line (example: the swallowing table above). O itself still holds with own poles, **if every value can cancel**: then two pairs cancel, and that is all the three-pole proof needs. Without that condition the swallowing table is a counterexample.
So the examples to look for (higher genus, higher pole order) need **shared poles**.

**4. A hidden ordinary charge, kept on the average.** Differentiate at t0, along any direction D of the curve there. With h(kind, r) = r * D(kind):

    mean of h over the answers of x + y  =  h(x) + h(y),   and h is not 0 everywhere.

So a world with odds always carries a real number per kind that is kept on the average.
*t0 always has a direction (critic 1; checked by the orchestrator and by me).* Let m be all elements whose weights add up to 0. No direction means m = m^2. The algebra is generated by A, B, C, so there is an e = 1 - a, a in m, with m e = 0. So x e = e for every value x. e is a finite combination, not 0. Adding x cannot raise the sum of the absolute weights, and here keeps it, so every answer of x + z, z used in e, is again used in e. But K r + K s = K(r + s) gives endlessly many. No.
**It is not an ordinary charge.** For AB = (1 + A + B)/3 one gets D(B) = -D(A), the usual signs. But for AB = (9/10)A^2 + (1/20)B^2 + 1/20, where A and B cancel too, it is +9 for A and +8 for B (critic 1). "Can cancel" does not mean "opposite charge".

**5. O is true for three kinds with equal rights,** if every value can cancel and no answer is larger than the total, for *every* finite list of answers. It is enough that the world stays the same when the three kinds are turned in a circle. *Proof.* Turning the kinds turns the directions D. The directions form a space that is not 0 and is kept. So either D = (1, 1, 1) is one, or all of (1, -1, 0), (0, -1, 1), ... are. Take A p + C b with a positive chance of 0; its mean size is below p + b.
- (1, 1, 1): the mean size would be p + b. No.
- Else let m_A, m_B, m_C be the mean size that comes out as each kind. (1, -1, 0) gives p = m_A - m_B, and (0, -1, 1) gives b = m_C - m_B. So p + b = m_A + m_C - 2 m_B, at most the mean size. No. QED

**6. Open after N5.** Three kinds with unequal rights and shared poles. *(An earlier sentence here, "some kinds carry plus, some minus", did not follow and is wrong in general.)* N7 and N8 go on.

## N6 (new, attacked). What openness 1 means for a person inside

Openness 0 (our signs): who knows what went in knows what comes out.
Openness 1: for some pairs two possible answers lie as far apart as all that was put in (or nearly so). It is a worst case, not every sum, and it speaks only of the two most distant answers.

In the world of rests such a person can still say:
- **Equal kinds are sure.** A3 and A4 give A7.
- **No surprise kind.** From A and B never comes C.
- **An upper limit for each kind.** Out of a heap comes at most as much A as was put in.
- **Backwards:** who finds A7 knows that at least 7 of A went in.

They cannot say:
- that anything is left. One crumb of B can wipe out any amount of A.
- how much was lost, or which of two partners wins, even if one is a thousand times larger.
- anything like "the total is kept". There is no book-keeping, only a ceiling.

So in the world of rests one has *limits* but no *law of balance*. This is shown for that world only. Two kinds with single answers can keep full accounts (two kinds may also live by the rule of rests, and then they cannot). Endlessly many kinds, such as arrows, can keep full accounts too. And if the answers come with odds, N5 gives a law that holds on the average.

---

# Third round, by hand only (N7 and N8 attacked and repaired)

## N7 (new). The hidden charge does decide part of O: two against one is impossible

**Setting.** Three kinds, whole sizes, finite lists with chances, free grouping and order, **every value can cancel**, no answer larger than the total. Two conditions on the curve: it is in one piece, and t0 is a smooth real point of it. (Both hold for functions on a line.) D(A), D(B), D(C) = the numbers kept on the average, not all 0.

**Theorem.** They cannot be two of one sign and one of the other, with none 0.

A *point* below means: numbers >= 0 for all values, 1 for 0, so that (number of x)(number of y) = mean number over the answers of x + y. t0 gives 1 to all. Every kind has a positive number at every point, since some A p + Y q gives 0 with a positive chance. Write a, b, c for the logarithms of the numbers of A, B, C.

*Step 1, typical answers.* Take weights p, q, r >= 0. Put together np of A, nq of B, nr of C. At most about 3n(p + q + r) + 1 different answers are possible, so one has at least the chance 1/(that number). For n to infinity: **there are a kind Z and a number u >= 0 with u z <= p a + q b + r c at every point.** At t0 both sides are 0. Moving through t0 along the curve gives u D(Z) = p D(A) + q D(B) + r D(C).

*Step 2, order.* Let D(A), D(B) > 0 > D(C) (else turn all signs). Take weights p, q > 0 for A and B only. Then u D(Z) > 0, so Z is A or B; call it A. Step 1 says a/D(A) <= b/D(B) at every point on the curve. The two are not equal everywhere on it: then A and B would have proportional orders at all poles and zeros, so a power of A would equal a power of B, against the basis.

*Step 3, balance.* Choose p, r > 0 with p D(A) + r D(C) = 0. No D is 0, so u = 0, and **p a + r c >= 0 at every point.** So never A < 1 and C <= 1 together.

*Step 4, such a point exists.* Add B again and again to a value x. H(x) = chance to reach 0 or a value B s at some time. After that one stays on the B-line. H(0) = 1, and H(x + B) = H(x).
   - *H(x + nA) goes to 0.* To come from A n and m of B to B(m - w) has at most the chance exp(n a + w b), at every point. If w is far from -n D(A)/D(B), take a point next to t0 on the right side; the slope there makes this small, at least like exp(-k n - k|w|). If w is near, take a point with a/D(A) < b/D(B). The sum over all w goes to 0. A fixed x adds only a fixed factor.
   - Look at all linear f on the algebra that are >= 0 and bounded on the values, do not change when B is added, and for which f(x + nA) goes to 0 for every x. They live on the ring with B set to 1, which has finite dimension. They form a closed cone without a line in it, not only 0, since H is one. "Add A" and "add C" map it into itself and commute. So they have a common eigenvector (Perron, Frobenius). Divided by its value at 0 it is a point with B = 1, A < 1, C <= 1.
   - That contradicts step 3. QED

**So: can three kinds have such a charge with all three pairs cancelling?** Not as + + - or + - -, under the conditions above. **What is left: all of one sign, or a kind with 0.** The signs alone do not settle these. A simple world of two kinds with equal signs: A = x, B = (1 + 2x + 1/x)/4, so AB = 1/4 + A/4 + A^2/2. t0 is x = 1, D(A) = 1, D(B) = 1/4. B is a noisy plus: on the average it goes up, now and then far down.

## N8 (new). Functions on a line: every kind must share its poles

**Statement.** Let A, B, C be functions on a line (genus 0), all 1 at a real t0, with simple poles at three different places in all, and let 1 and all their powers form a basis. If one of them has its pole at one place only, then AB, AC, BC cannot all have weights >= 0. (Cancelling is not used.)

*Proof.* Let A = x have its pole at infinity only.
1. Multiplying by x acts on the polar parts of B and C at the two other places as a 2 x 2 matrix without negative entries. Its eigenvalues are the values of x at these places. So both are real. The residues (of B, of C) at the two places are eigenvectors: at one place they can be taken >= 0; at the other they have opposite signs, or one of them is 0. Opposite signs are impossible: the double pole there is negative in BC but not in pB^2 + rC^2 with p, r >= 0. So one residue is 0. Call that function C and that place x = e:

       C = c0 + c1 x + c3/(x - q),   B = b0 + b1 x + b2/(x - e) + k C.

   The weight of B in AB is e, the weight of C in AC is q. So e, q >= 0.
2. AC = (c3 - q c0) + (c0 - q c1)A + c1 A^2 + qC. So c3 >= q c0, c0 >= q c1, c1 >= 0.
3. *Case e < q.* The weight of B in BC is C(e) = c0 + c1 e - c3/(q - e) >= 0. With 2: q c0 <= c3 <= (q - e)(c0 + c1 e) <= q c0 - e^2 c0/q. If c0 = 0, then C = 0, no. So e = 0 and c3 = q c0. Now the weight of 0 in AB is b2, so b2 > 0. The weight of 0 in BC is b2(c1 - c0/q), so c0 = q c1 and c1 > 0. Then the weight of A in BC is -b2 c1/q < 0. No.
4. *Case e > q.* The weight of C in AB is k(q - e), so k <= 0. The double poles in BC give p = 0 and r = k, so k >= 0. So k = 0, and B and C can change names. That is case 3. QED

*Gap in step 1, closed by critic 1.* "Multiplying by x acts as a 2 x 2 matrix without negative entries" needs that B^2 and C^2 do not occur in AB and AC. At a place with residues b, c, the product AB has no double pole, so beta b^2 + gamma c^2 = 0. For a *real* place this gives beta = gamma = 0. For a *complex pair*, beta, gamma > 0 is possible at first, with c = +- i s b. Then BC gives b c = p b^2 + r c^2 with real p, r. With c = i s b this reads i s = p - r s^2, so s = 0. Then a residue is 0, and B or C is a linear function of A, against the basis. (Also: in case 3 the weight of A in BC has the part b1(c0 - q c1), which is 0 there; p = 0 in BC comes from the place e, where only B has a pole.)
*(N7 and N8: attacked by critic 1, complete; N8 after this repair.)*

**What a world for the rival must look like on a line with three simple places:** every kind has poles at two places or more, and the numbers kept on the average are all of one sign or contain a 0.

**Not covered by N7 and N8:** curves in several pieces, t0 at a corner, higher genus (N8), poles of higher order (N8), answers larger than the total.

---

# Fourth round, by hand, **not attacked, open**

## N9 (new, partial). The cases left: all of one sign, or a kind with 0

Setting of N7. phi_K = log K / D(K) on the points.

1. **All of one sign.** N7 step 2 works for every pair with D of the same sign. So the three kinds are ordered, phi_A <= phi_B <= phi_C at every point (A the quietest), and in a heap of two kinds the typical answer is of the quieter kind. *This does not decide anything yet.*
2. **Who pays for a zero.** If 0 is in X^p + Y^q with chance g > 0, then p log X + q log Y >= log g at every point. On the side of t0 where both charges fall, the points run until some kind reaches 0 or a pole. So at that end X and Y cannot both go to 0: one of them must blow up, or stay away from 0. In AB = 1/4 + A/4 + A^2/2 (A = x, B = (1 + 2x + 1/x)/4) the noisy B pays: it has a pole at x = 0, where A goes to 0. In F1 with t0 at infinity, D(K) = sum of the residues of K. The points are the real t outside all real places, through infinity. Its two ends are the largest and the smallest real place. I have not turned this into a proof for three kinds.
3. **A kind with 0, say D(C) = 0.** Step 3 says nothing, since p D(A) + r D(C) = 0 with p, r > 0 is impossible. Step 1 for heaps of A and C: the typical kind is never C (u D(C) = 0 would need p D(A) = 0), so it is A or B. If it is A, then u = p, and the inequality reads **C >= 1 at every point.** So t0 is a minimum of C along the points. I see no contradiction in that.
4. **Larger products** are settled by the lemma of critic 1 (critique_plan3.md), which the orchestrator checked; nothing to add.

So N9 does **not** decide F1.

---

# Fifth round, by hand, **not attacked**

## N9, continued: what I tried on the kept numbers, and where it stopped

1. **D(C) = 0.** Step 1 of N7 for heaps of A and C gives a typical kind Z that is A or B. If it is A, then C >= 1 at every point, with C = 1 at t0. In F1 this says Σ r_C,i p_i >= 0. I found no contradiction. If Z = B, the inequality mixes all three kinds, and I could not use it. **This step failed.**
2. **All of one sign.** The order phi_A <= phi_B <= phi_C (N9.1) holds, but I found no second inequality that goes against it. **This step failed too.**
3. So I left the kept numbers and looked at the signs of the *residues*. That works, see N10. N10 does not use D at all. It covers both open cases of N9 together, inside F1 and F2.

## N10 (new). If every kind cancels, every kind is positive at every point

**Lemma S.** Let every kind cancel with some value. Then at every point all kinds are > 0.

*Proof.* A point is a real place t of the curve, not a pole, where A, B, C >= 0. It gives numbers >= 0 to all values, and they multiply. Let 0 lie in A + y with chance g > 0. Then A(t) y(t) = g + (numbers >= 0) >= g, so A(t) > 0. The same holds for B and C. QED

**Consequence (two ways only).** Take a piece of the real curve between two poles. On it, "all kinds >= 0" and "all kinds > 0" are the same set, and it is both closed and open. So **either the whole piece is points, with all kinds > 0, or no place on it is a point:** at every place there some kind is < 0. The piece that holds t0 is all points.

**Lemma C (directions of poles).** Let r be the vector of residues (r_A, r_B, r_C) at a real simple pole. The double pole of KL gives r_K r_L = Σ_M w_M r_M^2 >= 0, where w_M is the weight of M^2 in KL. So all nonzero entries of r have one sign.

**Lemma L (a line piece).** Let the curve have a line as a piece, with one place at its end and the kinds linear on it: K = K(X) + l_K s. If every kind cancels, **then every kind is constant on the line.**

*Proof.*
1. The s^2 part of KL gives l_K l_L = Σ w_M l_M^2 >= 0. So all nonzero l_K have one sign. Go along the line in the direction where they grow.
2. Let K have l_K = 0, and let L have l_L ≠ 0. The s^2 part gives w_M = 0 wherever l_M ≠ 0. The s part gives K(X) l_L = Σ_M λ_M l_M, where λ_M is the weight of M in KL. So K(X) >= 0.
3. So far out in that direction all kinds are >= 0. That is a point. So the whole piece is points. But a kind with l_K ≠ 0 is negative far out in the other direction. So all l_K = 0. QED

**Theorem N10.** Assume weights >= 0, 1 and all powers a basis, and every kind cancels.
- **(a) F2: no world,** wherever t0 lies. By Lemma L all kinds are constant on the line. A combination that is 0 on the hyperbola is then 0 at the crossing, so 0 everywhere. On the hyperbola, 1, A, B, C lie in the span of 1/t, 1, t, which has only three dimensions. So they are dependent.
- **(b) F1 with one real place and a complex pair: no world.** The real line without the place 0 is one piece through t0 = infinity. So all of it is points. Near 0 a kind with residue r ≠ 0 behaves like r/t, so it is negative on one side. So all real residues are 0. Then 1, A, B, C lie in the three-dimensional space of functions with poles only at m ± i: dependent.
- **(c) F1 with three real places p1 < p2 < p3: no world with two cancelling pairs among AB, AC, BC.**
  1. The piece (p3, infinity, p1) holds t0, so it is all points. Near p3 from the right, a kind with r ≠ 0 has the sign of r. So r at p3 is >= 0 in each entry. In the same way, r at p1 is <= 0.
  2. Each place carries some pole: else 1, A, B, C lie in a three-dimensional space. So the pieces (p1, p2) and (p2, p3) have no points. Near p3 from the left, near p1 from the right, some kind goes to minus infinity.
  3. By Lemma C, r at p2 has one sign. If all three entries are ≠ 0, then on one side of p2 all three kinds go to plus infinity. That is a point inside a piece without points. So at least one entry is 0.
  4. *Two entries ≠ 0, say r_C = 0 at p2.* The double poles at p2 in AC and BC remove A^2 and B^2 there. Then the double poles of AC at p1 and p3 read r_C (r_A - γ r_C) = 0, where γ is the weight of C^2 in AC.
     - If C has poles at p1 and at p3, then r_A = γ r_C at both places. So A - γC has a pole at p2 only. In the same way B - γ'C has a pole at p2 only, with γ' from BC. Two such functions and 1 are dependent.
     - If C has a pole at only one place, N8 applies.
  5. *One entry ≠ 0, say only A has a pole at p2* (residue a).
     - The double pole of each product at p2 removes A^2 from all products. BC has no pole at p2, so A is not in BC.
     - The pole of AB at p2 gives B(p2) = weight of A in AB, which is >= 0. In the same way C(p2) = weight of A in AC, which is >= 0.
     - On the side of p2 where A goes to plus infinity, some kind must be < 0, by step 2. If B(p2) > 0, B is positive there.
     - If B has a simple zero at p2, then AB(p2) = a B'(p2). The right side of AB at p2 is g_AB + λ_C C(p2) + γ C(p2)^2 >= 0. So a B'(p2) > 0, and B is positive on that side too.
     - The same holds for C. So one of them, say B, has a *double* zero at p2. Then B = (t - p2)^2 / ((t - p1)(t - p3)). At p2, AB = 0 and BC = 0, while their right sides are at least g_AB and g_BC. So **neither AB nor BC cancels:** only AC is left. QED
- **Gap in (c) for the statement O, which allows cancelling at any size:** B = (t - p2)^2/((t - p1)(t - p3)) cannot cancel with any C^q: B^p C^q contains no A, and it is 0 at p2. But it might cancel with A^q for q >= 2p, since B^p A^q stays finite or blows up at p2. Not decided.

**What N10 means for the search of plan_v4.** If N10 holds, no start in F1 or F2 can end in a hit: no hit exists there. A candidate there would refute N10, or be a mistake of rounding. So the search can only test N10.

**Checks with tables we know.**
- The swallowing table (F2) has only one cancelling pair: C = s on the line is not constant. That fits Lemma L.
- The planted two-kind tables in F2 keep A and B constant on the line, and C cancels with nobody. That fits.
- T1a has residues -2/3 at 0 and +2/3 at 1. T1b in [tune.py](tune.py) has (-0.003, -0.058) at 0 and (0.997, 0.942) at 1. Both fit step c1: <= 0 at the smaller place, >= 0 at the larger one.
- Critic 1's near-hit has only one cancelling pair.

**Wider frame (observation, not checked against literature).**
- 1, A, B, C span all functions of size <= 1. So (A, B, C) puts the curve into space as a curve of degree 3, the twisted cubic or one of its degenerate forms. The three products are its three quadrics.
- F1 is the smooth cubic. F2 is a conic plus a line.
- *Not searched:* a chain of three lines, three lines through one point, cubics with a pole of higher order, and doubled lines.
- The two kinds of line curves fall to Lemma L: all their pieces are lines, so every kind is constant, so the kinds are dependent.

---

# Sixth round, by hand, **not attacked**: the curves that are left for three kinds

The setting of N10: weights >= 0, 1 and all powers are a basis, no answer is larger than the total, every kind cancels at some size.

## N11. No real line lies in the curve

A, B, C are the coordinates of space. So on any line in space they are linear: K = K(X) + l_K s. Let a real line lie in the curve (in the reduced curve, if the curve has double parts). Restricting to it keeps all products, and a real place of it with A, B, C >= 0 is a point. So Lemma L applies, and A, B, C are constant on the line. A line on which all three coordinates are constant is a single point. **So no world has a real line in its curve.**

- **Every curve with a line as a piece has a real one.**
  - Conic and line, whatever the conic is (hyperbola, ellipse, parabola) and wherever the two meet, also at infinity: the line is the only line, so it is real.
  - Three lines, in a chain or through one point: complex lines come in pairs, so at least one of the three is real.
  - A double line and a line, or a triple line: the lines under them are real.
- **So all these curves fall.** In particular, Lemma L does not need a crossing point at a finite place.

## N12. A line with a double and a simple pole

Put the double place at infinity and the simple one at 0. Then K = a_K + b_K t + c_K t^2 + d_K / t. Turning t into -t if needed, let t0 > 0.

1. The piece (0, infinity) holds t0, so it is all points. Far out it gives c_K >= 0. Near 0 from the right it gives d_K >= 0.
2. Some d_K > 0: otherwise 1, A, B, C lie in the span of 1, t, t^2. So near 0 from the left some kind goes to minus infinity, and the piece (-infinity, 0) has no point.
3. Some c_K > 0: otherwise 1, A, B, C lie in the span of 1, t, 1/t.
4. Let c_K > 0 and c_M = 0. The t^4 part of KM gives w_N = 0 for every N with c_N > 0. Then the t^3 part gives c_K b_M = 0, so b_M = 0. The t^2 part gives c_K a_M = (sum of λ_N c_N) >= 0, so a_M >= 0. So every kind M with c_M = 0 is a_M + d_M / t, with a_M, d_M >= 0.
5. Far out to the left, kinds with c > 0 go to plus infinity, and the others tend to a_M >= 0. If all these a_M are > 0, there is a point in (-infinity, 0), against step 2. So some kind, call it C, is C = d_C / t, and C(t0) = 1 gives d_C = t0.
6. Take A with c_A > 0. Then AC = t0 c_A t + t0 b_A + t0 a_A / t + t0 d_A / t^2.
   - In the right side of AC, A^2 and B^2 are absent wherever c > 0, by step 4.
   - The t^2 part forces λ_N = 0 for every N with c_N > 0.
   - What is left, the kinds with c = 0 and their squares, has no t part.
   - So t0 c_A = 0. No. QED

**No world.**

## What is left for three kinds

- **The list of curves.** The space of values up to size n has dimension 3n+1, for every n. So the curve is a curve of degree 3 and arithmetic genus 0 in space. This list of such curves is from memory: it should be checked against Piene and Schlessinger (1985) on the Hilbert scheme of twisted cubics.
  - The twisted cubic and its degenerate forms: smooth (places 1+1+1, 2+1 or 3), conic and line, three lines, a double line and a line, a triple line.
  - A plane cubic with one point apart, or with an embedded point.
- **The plane cubic with a point:** the proof of critic 1 in critique_plan4.md, part 5. It is not attacked.
  - For an embedded point of length 1, K e = K(P) e still holds, so the same proof seems to apply. I have not written it out.

**Idea for more kinds (one paragraph, not worked out).** With k kinds, the curve has degree k and genus 0 in k-space. Lemmas S, C and L carry over unchanged. So no real line can lie in it, and a smooth curve with only one real place falls as in N10 (b). With three or more real places, the inner places are the hard part. N10 (c) handled one such place by counting zero entries, and with more kinds there are more ways to place them. I expect the method to carry over, but I have not tried.
