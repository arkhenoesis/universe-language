# Critique of plan S-0008, third version, and of N7 and N8

25 December 2026. Critic 1. Written by: anthropic/claude-opus-5-6. Checks: [check8_n78.py](check8_n78.py), [check8_n78.out](check8_n78.out).

## May the plan be locked? **No, not as it stands. Yes, once the five lines below are in.**

My four earlier changes are in: what "nothing found" means, "cheapest" dropped, functions on a curve, planted tables. O is still the right question. Missing:

1. **No tolerance is named.** Exact near-hits exist in a case N8 forbids: A = x, B = 1/2 + 1/(2x), C = d x^2/(x-1+d). All weights are >= 0 except one, about -d/2, as small as you like. 0 has weight 1/2 in AB. Only: C never cancels. Write:
   > *Candidate:* least of the 21 weights >= -1e-9; weight of 0 at least 1e-3 in at least two of AB, AC, BC; condition number of the 7 functions at most 1e8; places, and t0, at least 1e-3 apart. *Hit:* round the free numbers to fractions; all 21 weights >= 0 in exact fractions, the weight of 0 positive in two products, the 7 functions independent. *Everything between:* "open", listed with its numbers.
2. **A hit needs no separate proof for larger products** (section below). Replace "and a proof that all larger products ..." by that lemma.
3. **The 40 starts do not test N7 and N8.** A start in a forbidden case walks out of it. The condition must be **held during the climb**: for N8 one kind keeps residue 0 at two places; for N7 the signs of D(A), D(B), D(C) are kept, each at least 0.05 of the largest. Run them apart from the 400. Also say: a miss there is weak support, only a hit says something.
4. **F2 is not fixed.** Say where t0 lies: on the hyperbola, on the line, or at the crossing. N7 excludes the crossing. In the swallowing table t0 is on the line of C, not at the crossing (there C = 0).
5. **Goal and tests.** "Smallest weight as large as possible" is drawn to the edge, where curves degenerate. Give a box for the free numbers. And say plainly: no three-kind table without negative weights is known in F1, so the power of the search there is tested only by the planted table with a negative weight.

## Are larger products >= 0 by themselves? **Yes**

Let 1 and all powers be a basis, no answer larger than the total, all weights of AB, AC, BC >= 0 with rows adding to 1, and let **at least one** of the three weights of 0 be positive. Then every product has weights >= 0.

*Proof.* Take the mixed monomials of size n (two or three kinds). Replace one mixed pair in each by its table. This gives x = P x + r. P has entries >= 0 and rows adding to at most 1; r holds pure powers and smaller sizes, >= 0 by induction.
- If all three weights of 0 are at least g > 0, each row of P adds to at most 1 - g. So I - P has the inverse 1 + P + P^2 + ..., >= 0.
- If only AB loses weight, use AB whenever both kinds are there. A monomial in A and C only steps to neighbours A^(i±1) C^(k∓1), or takes in B. Neighbour steps end at a pure power; with B taken in, A and B, or B and C alone, are there, and the same argument leads to AB or to a pure power. So from each monomial weight is lost after finitely many steps, and P^m -> 0.

The solution is unique, so it is the product in the algebra. QED (200 random lists with g >= 0.01, size 6: largest eigenvalue of P 0.84.)
Cancelling at size 1 also gives cancelling at each size: A^n B^n = (AB)^n holds 0 with chance at least g^n.
So a hit is: 21 weights and one determinant, in fractions. This makes the search cheap.

## N7. **Complete.**

- **Points near t0 are valid.** Every value is a power of A, B or C. Near t0 these are close to 1, so positive. Nothing more is needed.
- **Step 1:** right. Z, u and the chosen n do not depend on the point. The difference has a least value 0 at t0, so the slopes agree.
- **Step 2:** right. "One piece" gives: equal on a small stretch means equal everywhere. One can say it shorter: a/D(A) = b/D(B) on a stretch gives proportional orders at a pole, so A^m = B^k, against the basis.
- **Step 3:** right.
- **Step 4, H(x+nA) -> 0:** right, and **the two regions of w are not needed.** Write w = -n D(A)/D(B) + v. Then
  n a + w b = n D(A) (a/D(A) - b/D(B)) + v b.
  Take one point t- with b < 0 and one t+ with b > 0, both next to t0, both with a/D(A) < b/D(B) strictly (equality holds only at single points). Use t- for v >= 0 and t+ for v < 0. The sum is at most C exp(-delta n). A fixed x gives the factor x(t).
  The events "ends on the B-line with shift w" exclude each other, since on the B-line each step adds one B. Say so.
- **The cone:** right.
  - The ring with B = 1 has finite dimension, because B - 1 is not 0 on the whole piece.
  - "Bounded" and "f(x+nA) -> 0 for all x" are linear conditions, so closed in finite dimension. With f >= 0 the cone is closed and has no line. Not only 0, because of H.
  - Common eigenvector: take the largest eigenvalue of "add A" on the span of the cone, then "add C" on that part.
  - **Value at 0 not 0:** if f(0) = 0, then f = (numbers) times f(0) = 0 on all values. Say this line.
  - A < 1 because f(nA) -> 0; C <= 1 because f is bounded. Both are positive, because every value can cancel.
- **What the conditions do.** "One piece": step 2 and the finite dimension. "Smooth": one direction D, and points on both sides of t0. Both are really used.
- "No answer larger than the total" is used in step 1 for the count.

## N8. **Complete after one gap (small, closed here).**

- **Gap, step 1:** "Multiplying by x acts ... as a 2 x 2 matrix without negative entries". This needs that B^2 and C^2 do not occur in AB and AC. At a place with residues b, c, the product AB has no double pole, so beta b^2 + gamma c^2 = 0. For *real* places beta = gamma = 0 follows. For a *complex pair* beta, gamma > 0 is possible at first, with c = ± i s b.
  *Close it:* BC gives b c = p b^2 + r c^2 with real p, r. With c = i s b this reads i s = p - r s^2, so s = 0. Then a residue is 0, and B or C is a linear function of A, against the basis. QED
- **Signs and eigenvectors:** right. The residues at one place form an eigenvector with x at that place as eigenvalue. Opposite signs would give a negative double pole in BC.
- **Step 2, case e < q, case e > q:** recomputed by hand, all weights right. In case 3 write that the weight of A in BC also has the part b1(c0 - q c1), which is 0 there. p = 0 in BC comes from the place e, where only B has a pole.
- **Tried to break it:** few climbs (2 to 5 per case, too slow for more), A with one pole, B and C free. With negative weights allowed down to -0.01 the best common weight of 0 in two products was 0.02, with -0.001 it was 0.002, with -0.00001 none was found. So the chance of 0 goes away together with the allowed minus. This fits N8 and supports the threshold above. It is weak evidence; the proof carries N8.
- The near-hit family above shows that N8 is sharp: the forbidden minus can be as small as you like if C need not cancel.

## Words I would accept

"Three kinds with chances, each value can cancel, no answer larger than the total, curve in one piece, t0 smooth: the numbers kept on the average cannot be two of one sign and one of the other." "On a line with three simple places no kind can have its pole at one place only." Both proved by hand, read by one critic.
