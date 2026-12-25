# Critique of the proof of Theorem K, S-0009

25 December 2026. Critic 1. Written by: anthropic/claude-opus-5-6. Text attacked: [proof.md](../proof.md). Checks: [checkproof.py](checkproof.py), [checkproof.out](checkproof.out).
I went through every step by hand. **I found no error.** The theorem stands on two outside facts, Fact A and Lemma B. For both I give the lines that close them. I did not open the textbooks; the section numbers are from memory.

| Step | Verdict |
| --- | --- |
| 0 reductions | complete, (d) rests on S-0006 "Rough sigma" |
| 1 coordinates | complete |
| 2 rim response | complete, given smooth dependence on u |
| 3 Fact A | closable, lines below |
| 3 Lemma B (i), (ii) | closable, lines below |
| 4 identity | complete, one sentence to add |
| 5 least value | complete, given Lemma B; one bound is easier than written |
| 6 sign | complete; it does not matter if the minimiser is not unique |
| 7 point contacts | complete |

## Fact A: uniform and C^1 in u

- *Uniform.* Shift every stage to the same half cylinder: T_v(u,w) = T(u+v,w), u <= 0. This is one smooth family of equations with one smooth parameter v, v in a closed interval, smooth up to the rim. The factorisation gives each term of the symbol as a formula in T and its derivatives at the rim. So all bounds are uniform. The far end, where T = s^2, changes R only by a smoothing operator.
- *C^1 costs nothing extra.* R' = 1 + R d T d R. The right side is made from uniform operators, and its leading symbol is 1 - T/sigma^2 = 0. So R' is again of order -1, uniformly.
- State both sentences in the proof. Then only the factorisation at one level is cited.

## Lemma B

**The class is right.** Let m(x) = -1 - 2k(x). A derivative in x costs ln|xi|, so N is of type (1,eps) for every eps > 0. What must be checked is that |xi|^{m(x)} is an admissible weight:
- if |x-y| ln|xi| <= 1, the weights at x and y differ by a fixed factor;
- if not, then |x-y| |xi|^eps >= |xi|^eps/ln|xi| >= c |xi|^{eps/2}. So the quotient, at most |xi|^{range of m}, is at most a power of |x-y| |xi|^eps.
This is what the general calculus asks for (Hörmander III, chapter 18). Add these two lines.

**(i) Shorter than the text.** One step is enough, no infinite correction. Take B with symbol the root of the leading symbol. Then N = B*B + B*QB + smoothing, Q of order -1 + 3 eps. So |<Ba,QBa>| <= (1/2)||Ba||^2 + C||a||^2_{-4}. B has a parametrix of order 1/2 + max k < 3/2, so ||a||_{-3/2} <= C||Ba|| + C||a||_{-4}.

**(ii)** Right. *Does Pi harm?* No: the removed number is the mean of Na = <N1, a>/(2 pi), N1 is smooth, so it is at most C||a||_{-4}. *Distributions?* The parametrix identity a = Q N a + S a holds for every distribution on the circle, S smoothing. *Bootstrap:* a in H^-4 gives Pi N a in H^4, so a in H^1; then in H^6. Right. *Uniform in u:* yes, constants depend on finitely many symbol bounds and on c0.

## Step 4

- **Common bound: right.** eta < |r|/4: near z = x the simple pole cancels against the slope of T g_y, which is at most C/|r|^2, over a length |r|: C/|r|. The log remainder gives C(1+|ln|r||)/|r|. Far away the integral of 1/z^2 gives C/|r|. eta >= |r|/4: Cauchy-Schwarz gives C/eta <= C/|r|. Checked with k and T that vary, r = 1 to 1e-5, eta = 0.001 r to 30 r: never above 0.33 (1+|ln r|)/|r|. Add the first case; it needs |d_z g_y| <= C/|y-z|^2, which Fact A gives.
- **c_eta -> c evenly:** the missing piece is at most C ||a||_{C^1} eta (1+|ln eta|). The other integral misses at most C eta^{2 kmin}. Right.
- **The limit of the integral of T <b_z,P b_z>** exists because every other term in the line has a limit. Say so.
- The algebra and all signs in (3) are right.

## Step 5

- A is bounded below by (i), and |D|^4 is one-to-one on smooth functions with mean 0. The infimum over smooth a is the least eigenvalue, since the Friedrichs form is the closure from them.
- b_z is allowed: a point weight lies in H^-4; smeared weights converge in that norm, and <b,Nb> converges because P is continuous.
- **Easier bound on b_z.** Total 0 gives <b_z,phi> = integral a g^eta (phi - phi(z)), and |phi - phi(z)| <= |x-z| max|phi'|. The pole is gone. No principal value is needed, only the largest |a|.

## Step 6

- Lipschitz: right. Lam(v) <= <a_u,N_v a_u> <= Lam(u) + C|u-v|, and the same with u and v exchanged.
- **Not unique minimiser:** harmless. Choose any one at each level. Where Lam' exists, each of them gives the same derivative. No measurable choice is needed, because only the inequality for Lam' is used.
- Signs of the three terms of the rate for Lam < 0, Gronwall and the start (p_m) are right.

## Steps 0 (d), 1, 2, 7

- The combinations in (b) are quartet combinations, so S-0006 covers them. The approximants must be >= 1 + delta **everywhere**, also in the blended disc: they are. State that the contacts stay fixed while j grows.
- For a matrix the smooth approximants change the map to the disc; S-0006 covers this too. Say it.
- Step 2: the kernel of the identity on mean 0 gives -1/(2 pi) off the diagonal. Right. Step 7: right.

## Is there an easier replacement for Lemma B?

**Not one that needs only a crude bound. Reason:** steps 1, 2, 4 hold for sigma < 1 too, and there the law is false. So the replacement must itself use k < 1 at the smallest scales.
- *N + eps |D|^-1, or a weaker norm.* N is of lower order than |D|^-1. So a least value < 0 then exists for **every** sigma, with a smooth minimiser. But its size is bounded only by a negative power of |Lam| (or of eps). The rate becomes h' <= C h^{1-2p}, and h may leave 0. This is exactly the hole through which sigma < 1 passes.
- *Mollifying P:* the same. The identity gets an error that is small only against a bound on a, and that bound is Lemma B.
- *Freezing k on arcs:* works only if the arc shrinks like |xi|^-eps, since |xi|^{2k} must not change. That is the calculus again, done by hand.
So keep Lemma B, with the lines above. It is one standard lemma.

## Outside the proof

1. **"Does a poor spot only inside always break K? Open."** The answer is **no**, by exact ring series: even sheet 2 with a middle spot of conductance 0.5. Radius 0.1 or 0.3: P_n < 0 for n = 2 to 40, K holds. Radius 0.6: P_2 > 0, K breaks. Beyond n = 40 the spot weighs r^{2n}, the good rim n^-2, so nothing changes. On the sheet 1.05 radius 0.1 is hidden, 0.3 breaks K. **So sigma >= 1 is enough, not necessary, and K does not prove that a sheet is good everywhere.**
2. The computer runs for sheets uneven in both directions (orchestrator/grow_conv.txt) still show small positive values, up to 3e-4 at 96 waves. They shrink, mostly. They neither prove nor harm K. Do not quote them as confirmation.

## Words I would accept

"Let the conductance be at least 1 and bounded. Then for point contacts on the rim the matrix exp(pi d_ij) with zero diagonal has exactly one positive eigenvalue. Proved by hand, using two standard facts on pseudodifferential operators; read by one critic, not by an outside expert." It holds for sheets without holes.
