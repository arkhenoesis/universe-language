# Critique of N10, N11, N12 and proof_odds.md (three kinds with odds)

Critic 1, 25 December 2026. Written by: unknown (in this session the system named the model first claude-opus-5-6, later claude-opus-5-5). By hand, with two light checks. Judged: `proof_odds.md`, N10 to N12 in `worker/hand_proofs.md`, the last two parts of `orchestrator/own_check.md`.

## Verdict: stands after these changes

I tried to break it and could not. Each step below was repeated by me, not taken from the text. The changes are about the frame and the wording, not about the cases.

1. **Add one condition: 0 + x = x surely.** The algebra needs a unit. It is used everywhere and is not written.
2. **"1 and all powers a basis" is not a condition.** It follows from the others: the values are a basis by construction, and K n = (K 1)^n because equal kinds add. Say so. Otherwise a reader thinks a case was left out.
3. **Write the frame as in part 1 below,** with "the element 1 is no zero divisor" as the reason. The plane cubic needs no geometry of the extra point (part 1, step 4).
4. **Say where cancelling is used:** only in Lemma S. So the theorem holds with the weaker condition "at every point every kind is > 0" (part 4).
5. **The lemma on larger products is not needed for the theorem.** It is needed only for the rule of a hit in the search. Remove it from "Proved by" or mark it so.
6. Cite Piene and Schlessinger (1985) only as a cross-check (part 1). Name the four outside facts (part 1).

## The statement I accept

> **Theorem (three kinds with odds).** Let values be 0 or (kind, whole size), with exactly three kinds. Let x + y be a finite list of values with real chances >= 0 that add up to 1. Let 0 + x = x surely, equal kinds add surely, and order and grouping be free (grouping keeps the chances). Let no answer be larger than the total. Then some kind cannot cancel: for some kind K, no value of kind K and no value y have 0 in their sum with positive chance.
>
> It holds as well if "every kind can cancel" is replaced by: at every point (a real place of the curve where A, B, C >= 0) all three kinds are > 0.
>
> Outside facts used: (i) a homogeneous ideal whose quotient has no zero divisor x0 is saturated, and its Hilbert function gives degree and arithmetic genus; (ii) an irreducible curve of degree 3 that spans space is a twisted cubic; (iii) a plane cubic has Hilbert function 3n for n >= 1; (iv) a real twisted cubic with a real point is the real projective line.

Not covered: four or more kinds; answers larger than the total; sizes that are not whole. Without "every kind can cancel" three kinds exist (the swallowing table).

## 1. The frame: right, with a shorter end

1. *Filtration.* F_n = span of values of size <= n has dimension 3n+1. Since no answer is larger than the total, F_1^n = F_n. So S = sum of F_n is generated in degree 1, and multiplication by x0 (the 1 of degree 1) is the inclusion F_n -> F_{n+1}: no zero divisor. So the ideal of the curve Z in space is saturated, and Z has Hilbert function exactly 3n+1 for all n: degree 3, arithmetic genus 0, spans space. **No piece and no embedded point lies at infinity alone,** since x0 is no zero divisor. Right.
2. *Pieces.* Conjugation keeps the pieces of the reduced curve and their multiplicities, and the degrees with multiplicity add up to 3, an odd number. If no piece has degree 3: conic and line (the line is the only line, so real), or lines only (multiplicities add to 3, conjugate lines have equal ones, so one line is real). Right.
3. *A piece of degree 3 that spans space* is a twisted cubic T. Its Hilbert function 3n+1 equals that of Z, and the ideal of Z lies in that of T. So Z = T. Right.
4. *A plane piece of degree 3* (W, with plane equation e). **Shorter than in own_check.md, and it covers both cases at once:** the kernel J of S -> S_W has dimension (3n+1) - 3n = 1 in each degree n >= 1. It holds e, and x0 e in degree 2. J is an ideal, so K e lies in J_2 = span(x0 e). So K e = λ_K e in the algebra, for each kind. Nothing about "apart" or "embedded" is needed.
5. Cross-check: Piene and Schlessinger (1985) say the curves with Hilbert polynomial 3n+1 form two parts: twisted cubics with their limits, and plane cubics with one more point; the two meet in plane cubics with an embedded point. This fits steps 2 to 4.

## 2. The plane cubic (my own proof, attacked by me once more)

It uses only K e = λ_K e with e = uA + vB + wC - k not 0, and compares the weights of A^2, B^2, C^2. Every case of the signs of (u, v, w) was gone through again: only one not 0; all of one sign; mixed (up to names and a common sign u < 0 < v, w >= 0). Each gives a contradiction. It does not use cancelling, t0, or where the extra point lies. Right.

## 3. The cases

| Step | What I checked | Result |
| --- | --- | --- |
| Lemma S | at a point all values are >= 0; K^n(t) y(t) >= g > 0 | right, also for cancelling at a larger size |
| Consequence | a piece = a connected part of the real points (no places at infinity in it); "all >= 0" is closed, "all > 0" is open | right. A piece that runs into a place at infinity stays a piece; isolated real points are pieces of their own and do no harm, since no step needs the piece of t0 to be a curve except on the twisted cubic, where every real point lies on the one real circle |
| Lemma C | double pole of KL; M alone has only simple poles | right |
| Lemma L, N11 | restriction to the reduced line keeps all products; steps 1 to 3; double structure under the line does not matter | right. If a constant kind has K(X) = 0, Lemma S is broken at once, also a contradiction |
| N10 (b) | the real circle minus one place is one piece | right |
| N10 (c) steps 1 to 5 | signs at p1 and p3; inner pieces without points; Lemma C at p2; r_C (r_A - γ r_C) = 0; residues and values at p2 | right. Step 4 also needs "C has no pole at all": then C = 1, dependent |
| Closing step (orchestrator) | C(p2) > 0 forces A = λ_B + γ_B B; C(p2) = 0; a C'(p2) = g_AC; first order a b = λ_C C'(p2) with b < 0 | right. Also: C cannot have a double zero at p2 too, since then C = B |
| Order 3 | whole real line one piece; odd degree is negative at one end | right |
| N12 (2+1) | I proved it on my own before reading N12, in the variable u = 1/t: the same chain t^4, t^3, t^2, and then a t term (u^-1) on one side only | right. The added case "no kind with c = 0" (own_check.md) is needed |

**Light checks** (not a proof):
- `check_double_place.py`: the 2+1 case as its own family. Control: goals from tables with negative weights were reached in 4 of 6 cases. Attack: all weights >= 0 and ways I, II, III: 450 starts, 0 reached, best margin -1.45e-3. Fits N12.
- `cancel_paths.py` (from my last critique): with weights >= 0, every kind cancels exactly in ways I, II, III. So the test run of the orchestrator searched all ways.

## 4. Is "every kind can cancel" used as stated?

Yes. It is used only in Lemma S, and there in the form "for each kind K, some value K n and some value y have 0 in their sum with positive chance". This is the same as "every value can cancel": if K n cancels with y, then by grouping K 1 cancels with some answer of K(n-1) + y, and K m cancels with m copies of the pair. N10 (c) step 5, last bullet, used "two pairs at size 1"; after the closing step this is no longer needed. State it so.

## 5. Counterexample from the swallowing table: not possible, and why

AB = (1 + A + B)/3, AC = C, BC = C. On the hyperbola C = 0; at its real places with A, B >= 0, C is 0 at a point. To make C cancel at any size, C must be > 0 at every point (Lemma S). On the curve of the swallowing table C = s on the line, so Lemma L forbids it. Any change that keeps the curve keeps the line. Any change to another curve falls under the cases above. I found no way around it.

## Limits

The four outside facts are textbook, but I checked (ii) to (iv) only from memory, (i) and the two parts of the Hilbert scheme against the paper's abstract and a survey. All roles were played by the same kind of model. Somebody who did not write any step should read part 1 once more.

Sources: Piene and Schlessinger, On the Hilbert scheme compactification of the space of twisted cubics, Amer. J. Math. 107 (1985); summary in arXiv:1904.01102 and arXiv:1403.6441.
