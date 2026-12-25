# Audit of the seven stages (iteration 1, main worker)

*Corrections after critic 2: the closing line under theorem F holds only for balanced states of three or more kinds (for two kinds a known total makes every push needless). All three bounds of theorem A are known. See [the record](../record.md) and [the critique](../critic/critique.md).*

Notation: v = (v_1..v_n) are the amounts per sign, v_i >= 0, S = their sum, d_i = S - 2v_i.
Q(v) = (i, 2v_i - S) if that is positive for some i (then only for one), else 0. "Neutral" means Q(v) = 0.
x + y (on single signed items) is the pairwise rule: same signs add, different signs subtract and the larger sign stays.

**Short result.** I found no false numbered proposition. The mathematics is mostly right, mostly known, and mostly not about a third sign. There are two missing conditions, four places where "neutral" is asked for but not needed (2 R1, 2 R3, 3 C4, 6.4), and several checks that cannot fail. The pairwise addition itself was written down in 2010 as the addition on a "spider" (Basrak). What needs a third sign is one thing: **the end result depends on the order**. Section 3 says exactly how much.

## 1. Table

"Third sign?" asks whether the result changes when Q is replaced by an ordinary sensor.
- *No*: ordinary linear algebra or number theory. A sensor that reads a sum directly gives the same.
- *Level*: it needs a sensor that is silent below half of the total. n ordinary comparators max(0, 2v_i - S) carry the same information as Q. The third sign is only a name for the channel.
- *Yes*: it is about the pairwise rule with three or more signs.

| Stage | Statement in one line | Verdict | Third sign? | Note |
| --- | --- | --- | --- | --- |
| 1a | Multiplication is associative and distributes over addition | proved | no | adding a label is one-to-one, so it respects "same" and "different" |
| 1b | Addition is associative for two signs, not for n >= 3 | proved | **yes** | own count of failures: 0, 324, 1296, 3240, as stated. Known: Basrak 2010 |
| 1c | Associative with identity implies unique inverses | proved | no | standard |
| 1d | Complex addition cannot do pairwise cancelling of three signs | claimed, true | **yes** | proof and stronger form in 3.4 |
| 1e | Q(v+w) equals the pairwise rule for two single-sign inputs | proved | no | by definition |
| 1f | n strong probes give back all of v if n >= 3; n = 2 loses the common part | proved | no | holds for non-neutral v too. It is the inverse of J - 2I |
| 2 R1 | Two states look the same iff min(d_i, beta_i) agree | proved | level | **"neutral" is not needed**; the same proof works for all v |
| 2 R2 | J - 2I is invertible for n >= 3, inverse has row-sum norm 1 | proved | no | rank of a matrix |
| 2 R3 | Budget B finds every neutral state with S <= M iff B >= M | proved | level | S must be unknown apart from S <= M. "Neutral" not needed. Known S: see 3.5 |
| 2 R4 | Probing only the axes in A leaves n - abs(A) free directions | proved | no | (3,3,3) against (3,3,1,2) is right |
| 2 R5 | Throwing away after each step makes history matter; Q is the Frechet mean times mass | proved | **yes** (first half) | the second half says that Q is known geometry |
| 3 C1 | Doubly stochastic mixing keeps a state neutral | proved | level | majorization, as the author says |
| 3 C2 | Transfer cap alpha finds every neutral state iff alpha > a* = (n-2)/(2(n-1)) | proved | level | full classification in 3.6. The number 1/2 in the sensor makes a*, not the third sign |
| 3 C3 | Constructive protocol with at most 2n-1 readings | proved | level | margin, delta and noise bound checked; alpha = 1 goes through C4 |
| 3 C4 | Half transfer reads v_i directly | proved | no | **"neutral" not needed**. An ordinary sensor on box i reads v_i with no transfer |
| 4 R1 | Conservative pooling makes Q read a chosen sum | proved | no | the transfers undo Q exactly; the text rightly asks for no neutral state here |
| 4 R2 | Prime n: every proper mask is invertible; composite n: some are not | proved | no | own count by another route: 6, 26, 94, 60, 282, 1502 singular masks for n = 4, 6, 8, 9, 10, 12; none for primes to 13 |
| 4 R3 | One exact phase fixes a rational state up to a constant; separation bound; sparse recovery | proved (uses Tao) | no | the text itself says Q does not give a phase |
| 4 R4 | Difference sets give the best conditioned masks at fixed k | proved, **missing condition** | no | needs k > lambda, so D may not be all of Z_n (else division by zero) |
| 4, 5/7/11/13 | Examples | proved | no | that shared blocks at 11 help against errors is only claimed |
| 5 R1 | Windows with gcd g have rank n - g + 1 | proved | no | checked 2609 cases by another route |
| 5 R2 | Residue and non-residue masks together are flat for every odd prime | proved | no | |
| 5 R3 | 19 and 21 | proved | no | |
| 5 R4 | Facts on 360 | true, elementary | no | |
| 5 R5 | Windows 40, 45, 72 are all needed; 2, 3 are far better conditioned | proved; numbers confirmed (215.880 and 4.163) | no | |
| 6.2 | One row of the triple deck fixes a lambda = 1 set; prime uniqueness | proved | no | 60 sets with 0, 10 classes confirmed; all ten are multiples of one set |
| 6.3 | n = 24, 60, 360: same pair and triple decks, different sets | proved | no | own code agrees, also for n = 36, 48, 84 |
| 6.4 | Bridge to the pooled probes | proved | no | any sensor that reads the sum does the same. "Neutral" not needed |
| 6.5 | S4 and A5 commute less than cyclic groups | proved | no | (number of classes)/(order) |
| 7.2 | Unknown state and unknown sensor can give identical output | proved, **missing condition** | no | masks must be >= 0, else the states can be negative |
| 7.3 | Doubly stochastic controls can never separate them | proved | no | |
| 7.4 | One known directed transfer plus shifts recovers both, up to scale | proved | no | n = 2, one output and any 0 < lambda <= 1 tested. Cheaper rival in 3.7 |
| 7.5 | Cheaper version for cyclic masks | proved | no | |
| 7.6 | Weighted pooling | proved | no | |
| 7.7 | Noise bound | proved, sufficient only | no | both thresholds re-derived |
| all | Links to P54, P95, P96 and so on | only claimed | - | the author says so |

### What the checkers in the archive really test

All seven run and give the recorded output (I had read them first). The large totals say little:

- Stage 4: 119,630 of 148,837 are `prime_phase_nonzero`. It only asks whether a non-constant list is non-constant. No phase is ever computed. `rational_phase_inverse` (406) also never touches a phase. `missing_measurement_recovery` (484) is the identity sum y = kS.
- Stage 5: 76,180 of 83,251 are `graph consistency`, true for any data made from a real v.
- Stage 3: 164,296 of 215,422 are "total kept" and "only the target shows", true by construction. The 6,824 extreme controls are a real and complete test for the tested n, because the reading is convex in the control.
- Stage 2: `response_formula` compares two spellings of one identity. The transcript tests are real tests.
- Stages 6 and 7 mostly test the claims.
- Nowhere was Q compared with an ordinary sensor. That is the main gap.

## 2. What the third sign does

1. In stages 4 to 7 nothing. The controls are built so that Q returns an ordinary sum. After that Q is gone.
2. In stages 2 and 3 only the silence below one half matters. Replace Q by a detector max(0, w_i - hS), 1/n <= h < 1, on states with all v_i <= hS. The same proof gives the threshold (nh - 1)/(n - 1). For h = 1/2 this is a*. So a* belongs to majority detectors in general.
3. With an unrectified contrast 2v_i - S, or a sensor on one box, there is no threshold and no hidden neutral state. Q is a worse sensor than the ordinary one; the protocols repair the loss.
4. "n = 2 is singular, n >= 3 is not" is the rank of J - 2I. It counts channels.
5. What is left is the pairwise rule with the memory thrown away (1b, 1d, 2 R5).

### Known under other names

- **Basrak 2010** (J. Appl. Prob. 47, 1136-1149, doi 10.1239/jap/1294170525), equation (4): exactly this addition on a k-spider, with the remark that it is commutative, not associative for k >= 3, and has k - 1 inverses. His Lemma 1 contains our key inequality (stated for three rays). His S_n is the running pairwise sum, and S_n/n is Sturm's *inductive mean*. For independent random items he proves S_n/n -> Q(mean), and three regimes: majority (normal fluctuations), boundary (size of order sqrt n), neutral (size stays bounded in probability).
- **Majority vote** (Boyer and Moore) and **Misra-Gries summaries with one counter**: the state (candidate, count) with the merge "add, then subtract the second largest" is this addition. Agarwal et al., *Mergeable Summaries*, Lemma 2.1 and Theorem 2.2, give the bounds of 3.1 for every merge tree (put k = 1).
- **Pair annihilation of many species**, A_i + A_j -> 0 for different i, j, in physics. I saw only search results for this one.

## 3. Exact statements, with proofs

Let phi_i(x) = r if x = (i, r), = -r if x has another sign, and phi_i(0) = 0.

**Lemma (known, see above).** phi_i(x + y) >= phi_i(x) + phi_i(y). Equality holds except when x and y have two different signs, both not i. Then the left side is -abs(r - s) and the right side is -(r + s).

### 3.1 Which end results are possible?

**Theorem A.** Let items with totals v be combined pairwise in any order and any grouping.
(a) Every end result (i, r) with r > 0 satisfies

    2v_i - S  <=  r  <=  min( v_i , min over j != i of (S - 2v_j) ).

The result 0 needs v neutral.
(b) If items may be cut into pieces, every one of these results occurs, and 0 occurs for every neutral v. One running total is enough; no tree is needed.
(c) If all items have size 1, exactly those r with r = S (mod 2) occur, and 0 occurs iff v is neutral and S is even.

*Proof.* (a) By the lemma phi_j(end) >= 2v_j - S for each j. For j = i this is the lower bound. For j != i it reads -r >= 2v_j - S. For the end result 0 it gives 2v_j <= S for all j. The size of a sign-i result never exceeds the amount of sign i put in, so r <= v_i.
(b) Put T = S - v_i, M = the largest v_j with j != i, c = (r - v_i + T)/2. The three bounds say 0 <= c, c <= T/2 and c <= T - M. So the numbers min(v_j, c), j != i, add up to at least 2c: if none is cut this is T >= 2c; if one is cut it is c + T - M >= 2c; if two are cut it is at least 2c. Choose amounts w_j <= min(v_j, c) with sum 2c. Lay them on a line of length 2c, sign after sign, and match each point t < c with t + c. The two signs differ because no block is longer than c. Cancel these pairs one after the other; the running total returns to 0 each time. Add all of sign i, then the rest T - 2c, which is v_i - r < v_i. The end is (i, r). For 0, do the same with all of v and c = S/2.
(c) With unit items c is a whole number exactly when r = S (mod 2), and the matching works unit by unit. The parity of the size is kept by every step. QED

Remarks.
- n = 2: the interval is one point. That is ordinary signed addition.
- n = 3: r <= v_i follows from the other bounds (their mean is v_i). For n >= 4 it does not: v = (1,1,1,1) gives S - 2v_j = 2 > 1.
- If some sign has more than half, only that sign can win, in any order. If none has, every sign with a positive upper bound can win.
- **Q(v) is the end result of smallest size** (for divisible items). So throwing memory away can only exaggerate, never understate. This gives Q a meaning without choosing it by hand.
- Test: all 631 count vectors with n <= 5 and small S (at most 8 to 10 unit items), all trees and all running totals: exactly the claimed set. 1500 random lists of whole items stay inside the set; 437 of them leave gaps in it.

### 3.2 Whole items: three signs make it hard

**Theorem B.** Given whole-number items of three signs, written in binary, it is NP-complete to decide whether some order ends at 0. This holds for trees and for one running total. With two signs the answer is one subtraction.

*Proof.* A tree is a short certificate. For hardness take a PARTITION list a_1..a_m with sum A. Give all a's sign 1 and add one item of size K = A + 1 of sign 2 and one of sign 3. If a subset P has sum A/2: start with K of sign 2, subtract P, add K of sign 3 (leaving size A/2 of sign 3), subtract the rest: 0. Conversely let a tree end at 0. Before the two big items meet, each has met only a's, that is two signs, so ordinary arithmetic holds: sizes K - p and K - q, where p and q are sums of disjoint sets of a's. They meet and leave abs(p - q). The remaining a's, with sum A - p - q, face at most one other sign, so 0 at the end means abs(p - q) = A - p - q. Hence the larger of p and q is A/2. QED

This is hardness in the weak sense: it needs large numbers. For a fixed number of signs and small numbers I have no hardness, and no fast method either. Test: 400 random lists agree (76 yes, 324 no).

### 3.3 Running total and mean

**Fact C (Basrak).** The running pairwise total of m items is m times their inductive mean on the star with n rays. Checked on 2000 random lists with separate geodesic code.

**Proposition D.** Repeat one fixed list with totals v N times in the same order. The running total has size N max(0, 2 max v - S) + e with 0 <= e <= 2S. So size/N tends to the size of Q(v) with error at most 2S/N. Order matters only by a bounded amount. In 3000 random lists over 24 rounds e was never above S/2; I have not proved that better constant.

*Proof.* Let h be the size at the start of a round. If h >= S and the sign is i, the total stays on ray i all through the round and changes by exactly 2v_i - S. If h < S, it ends below 2S. Neutral case: h never grows once it is >= S, so h <= 2S. Majority sign k with D = 2v_k - S > 0: the lemma gives phi_k >= ND, so the sign is k after every round; and h grows by exactly D once h >= S, so h <= 2S + ND. QED

Limit: this is for one short list repeated. If the order is chosen on the scale of the whole list (all of one sign first), Theorem A holds and the spread is as large as S.

### 3.4 No faithful numbers for three signs

**Proposition E.** Let n >= 3 and let f map the items into any group with f(x + y) = f(x)f(y). With real sizes f is trivial. With whole sizes f knows only whether the size is odd or even.

*Proof.* f(i,r) and f(j,r) are inverse for i != j. With three signs f(i,r) equals its own inverse and is the same for all signs. So f(i,2r) = f(i,r)^2 = 1. For real sizes every size is a 2r. For whole sizes f(i,r) = f(i,1)^r. QED

So no kind of number that adds up associatively can carry three pairwise-cancelling signs. The full vector v can, but it is richer than the item.

### 3.5 Stage 2 with known total

**Theorem F.** Let S > 0 be known, all probes of total at most B allowed.
- Neutral states, n = 2: B = 0 is enough. **n = 3: all are identified iff B >= S/2. n >= 4: iff B >= S.**
- All states (neutral or not), n >= 3: iff B >= S. For n = 2 B = 0 is enough.
- One state v, for B < S: put c = (S - B)/2, let I be the signs with v_i <= c and L their sum. v is identified iff abs(I) <= 1, or L = 0, or L = c abs(I).

*Proof.* By R1 (valid for all states) we learn min(d_i, B). With S known this is v_i itself if v_i > c, else only "v_i <= c". So I and L are known, and the free states are all choices of the low amounts in [0, c] with sum L. That is one point exactly in the listed cases. Changing the low amounts keeps a neutral state neutral, since c <= S/2. For n = 3, neutral and ambiguous: if abs(I) = 2 the third amount is at most S/2, so L >= S/2, and L < 2c = S - B, so B < S/2. If abs(I) = 3 then S < 3c, so B < S/3. For B < S/2 the state with low amounts (S/4, S/4) and third amount S/2 is ambiguous. For n >= 4 take (S/2, S/2 - L, L, 0, ..) with small L > 0, for non-neutral n = 3 take (S - L, L, 0). QED

So knowing the total helps only for exactly three signs, and there it halves the cost.

### 3.6 Stage 3, full picture

**Theorem G.** Cap alpha with 0 < alpha < 1/2. A nonzero state v, neutral or not, is silent under every allowed control iff max v <= c S, with c = (1 - 2 alpha)/(2(1 - alpha)). Every other state is identified exactly, S included. For alpha >= 1/2 every state is identified. (alpha = 0 is no control at all: neutral states are silent, others show only 2v_i - S.)
Therefore: S unknown: all neutral states are found iff alpha > a* (stage 3). **S known, n >= 3: iff alpha >= a*.** Knowing the total changes only the boundary point.

*Proof.* The largest reachable amount in box i is v_i + alpha(S - v_i). It exceeds S/2 iff v_i > cS. If this holds for some i, small reductions of single transfers stay visible and give all other v_j, then v_i (C3). At alpha = a* we have c = 1/n, so only the uniform state is silent, and S names it. Below a* c > 1/n, so for n >= 3 many states with the same S are silent. QED

### 3.7 Stage 7, a cheaper rival

If any transfer is allowed, not only shifts and one directed step: collect everything in box j and read H e_j (H = M A), for each j: n readings. Take j, l with different columns. Collect everything in j except source k, which goes to l: the reading is H e_j + p_k (H e_l - H e_j) and gives p_k; n - 1 of these suffice. So 2n - 1 readings replace n + n^2. This is a larger set of controls, so it does not contradict stage 7, which claims no minimum.

## 4. Strongest version that remains

> Let three or more kinds cancel in pairs, and let only the rest be remembered. Then the end result depends on the order, inside an exactly known interval whose lower end is the memory-keeping answer Q. A majority wins in every order. Without a majority, order can choose the winner. With divisible items all possible ends are easy to list; with whole items, asking for a perfect cancellation is NP-complete from three kinds on. For two kinds none of this exists.

What is known in it: the rule, the inequality, the random-order limit (Basrak; Boyer and Moore; Agarwal et al.). What I did not find elsewhere: that the interval is filled exactly (A), the NP-completeness (B), and the known-total cases (F, G). I searched little: four web searches and two papers read in part. So "we found no earlier work" is the most one can say; the digger should look under *Misra-Gries*, *majority*, *inductive mean*, *order of merging*, *species annihilation*.

Strongest reason against caring: (A) is a short matching argument on top of known bounds, and (B) uses large numbers. Nothing here says that nature has a third sign. It does say what to look for: systems where different kinds cancel in pairs *and forget*. There the winner without a majority should depend on the order, within the bounds of (A).

## 5. Open, in order of value

1. Whole items, three signs, small numbers: is there a fast method, or is it hard too?
2. Neutral v, random order: how often does each sign win? Theorem A gives the range, not the chances.
3. Best constant in Proposition D (seen: S/2, proved: 2S).
4. Theorem A for other rules, for example three kinds that cancel only as a triple.

## 6. Files

`scripts/reach.py` (3.1 to 3.3, 1b), `scripts/thresholds.py` (stages 1 to 3, 3.5, 3.6), `scripts/linear_stages.py` (stages 4 to 7, 3.7), `scripts/extras.py` (detector of any level; known total for all states), `scripts/theorem_g.py` (3.6 for non-neutral states). Outputs lie beside them as `*.out`. Exact fractions, except the conditioning numbers and the phase bound. All run in seconds, `thresholds.py` in half a minute.

One test failed on the way: a first version of `extras.py` lowered transfers in steps of 1/16, and one of 42 cases was then not identified. With the same cases and a step of 1/4096 none fails. Theorem G is about all transfers up to the cap, so a coarse finite set of probes can miss states close to the threshold. That is a practical limit of stage 3 as well.
