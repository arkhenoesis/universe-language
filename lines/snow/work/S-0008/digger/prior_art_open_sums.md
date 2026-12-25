# S-0008, digger: sums that are sets, and a third kind

*Corrections by the orchestrator after the attack of [critic 2](../critic/critique_digger.md); the text below is left as it was attacked. All proofs and numbers hold.*
- *Answer 4 needs all its conditions: "With three interchangeable kinds, whole sizes, free order, no answer larger than the total, and cancelling at equal sizes, every pair of sizes of equal parity must be able to cancel (computer, totals up to 8)."*
- *Answer 2 and 3a: "if kinds and sizes multiply".*
- *3e does not need "opposition is a relation between kinds"; a shorter proof is in the critique. From it follows by hand: with exactly three kinds the difference of two sizes that can cancel has no bound (0 in a_r + b_s gives 0 in a_nr + b_ns). Whole, rational and real sizes.*
- *"For four or more kinds open" is too wide: four kinds as two stacked pairs do cancel at equal sizes only.*
- *Kim: only version 1 is on arXiv. The 6859 triples include those with 0; without 0 it is 2268 of 5832.*
- *3e and 3f are for exactly three kinds.*

Marks: [full] read in full, [part] read the parts named, [extract] only what a search showed, [mine] own derivation, not attacked, [program] checked by a script in `scripts/`, only for whole sizes up to the bound named.

## Answer

1. **Kim's three signs are not the pleccative rule, and they do not answer the question.** Free grouping fails there, sometimes completely.
2. **"Quotients of the plane" do not give three kinds with ordinary sizes.** A quotient by symmetries always groups freely, but each value then has exactly one opposite. A quotient by a free cut into three sectors keeps ordinary sizes, but groups only weakly.
3. I found no source that asks how open a sum must be for three kinds, and none with the rules that work (every value up to the total; the worker's "rest of one partner"). My search was not complete.
4. New here: with three interchangeable kinds and whole sizes, **all sizes of equal parity must be able to cancel**, tested up to total 8. So "they cancel" then says almost nothing about the sizes.

## 1. Kim, arXiv:2602.21207

LaTeX, version 2 [part: introduction, the definitions, the main statements, the conclusion; most routine proofs skipped].

- Values: 0 and (sign, size), sign one of +, -, L, size a positive real number.
- + and - behave as usual, with one answer. (+,a) + (L,b) = (L,a+b), the same for -.
- (L,a) + (L,b) = {(L,a+b), (+,|a-b|), (-,|a-b|)} for a not b, and {(L,2a), 0} for a = b.
- So + is opposite to -, and L is opposite to itself. Each value has exactly one opposite. Equal kinds do **not** add to one value for L.
- Compare pleccative: there two different kinds always cancel, and the answer is single. Here only + and - do.
- "Almost associative" stands only in the abstract; the paper gives no definition. What it shows: the real line groups freely, and every failure involves L. For (+,a), (-,b), (L,c) the two groupings give (L, c+|a-b|) and (L, a+b+c). The gap is 2 min(a,b).
- [program] `kim_check`: sizes up to 6, 6859 triples: 2268 differ, 864 have nothing in common. Failing types: +-L, +LL, -LL, LLL. So it is not even weakly associative. The signs without sizes do group freely (64 of 64), as the paper says.
- Purpose: to record how much was cancelled. An associative helper keeps the pair (real sum, cancelled amount). The paper proves that no associative helper with a fixed way back can always return an answer allowed by both groupings.
- It cites Marty, Krasner, Viro, Vougiouklis, Connes-Consani, Baker-Bowler, Jun, Lorscheid, Maxwell-Smith, Massouros, Linzi, Loho. It mentions nothing about three kinds that all cancel each other.

## 2. Prior art

| Construction | Groups freely? | Opposites | Three kinds with sizes? |
| --- | --- | --- | --- |
| Group cut by its symmetries (orbits). arXiv:2304.09273, example "group action" [part]; also arXiv:2607.21844 [part] | always | exactly one each | only if equal kinds may give many answers |
| Krasner: field by a multiplicative subgroup, in Viro, arXiv:1006.3034, sec. 4.11 [part] | always | exactly one | not from the complex numbers, see 3a |
| Triangle rule (Viro 5.1) [part]: sizes from the difference to the sum | yes | itself | one kind |
| Phases (Viro 7.4) [part]: complex numbers by positive numbers | yes | one | a circle of kinds, no sizes |
| Group cut in **any** way: Vougiouklis, Ratio Mathematica 33 (2017) 181-201 [part] | only weakly: the two groupings share an answer | several possible | yes, any number |
| Hypergroups with chances (Dunkl, Jewett, Spector), definition in arXiv:1407.4462, H1-H4 [part] | yes | exactly one, **by definition** | the usual theory leaves our case out |

- The nearest known relative of a parity rule: Viro notes that the triangle rule with equal parity lists the parts of a product of two representations of sl2.
- Several opposites are allowed in "regular" and "feebly canonical" hypergroups [extract]. I found no example with kinds and sizes.
- Lorentz orbits are classified in physics papers [extract]. I found nobody who reads them as a third kind (3c).

## 3. Own derivations

**a. Complex numbers by a multiplicative subgroup [mine].** Suppose the quotient is (finite set of kinds) x (positive numbers) as a group. The complex numbers without 0 are divisible (every element has an n-th root). So is each quotient. A finite group with more than one element is not divisible. So only one kind is possible.

**b. Orbits [mine, uses S-0003].** They have unique opposites. If equal kinds also add to one value, the number of kinds is even (S-0003, whole and rational sizes). So never three.

**c. A natural three with free grouping [mine].** Space-time with at least two space directions, modulo turns and boosts: future with mass m, past with mass m, spacelike with length m. Three kinds with sizes, plus two light cones without size, and 0. Price: equal kinds are not single. Future m + future n gives every mass from m+n upward. Spacelike is its own opposite, like Kim's L.

**d. Three sectors of the plane [program].** `sector_rule`: kind = sector, size = triangle norm, the place along the edge is forgotten. Equal kinds add to one value. Unequal sizes cancel, with ratio between 1/2 and 2. On a grid, 3750 of 5832 triples group differently, but none have nothing in common. So this is the tempting "third sign in the plane", and it is **not** freely grouping.

**e. Equal sizes only: impossible for three kinds [mine; program agrees].** Assume equal kinds add to one value, free order and grouping, opposition is a relation between kinds, and opposites have equal sizes.
Some kind c then has two opposite kinds a and b. Now c_r + b_r contains 0, so a_r + (c_r + b_r) contains a_r. So a_r + c_r contains some x with a_r in x + b_r. This x is not 0, because a_r is not b_r.
If x is a_t or b_t, add c_t: 0 is in a_r + c_(r+t). If x is c_t, add a_t: 0 is in a_(r+t) + c_r. Both cancel unequal sizes. Contradiction.
Holds for real sizes too. For four or more kinds, x may be of a fourth kind; that case is open.

**f. How much must cancel? [program]** Whole sizes, no answer above the total. "Impossible" is a proof for this sort of world; "possible" only means up to the bound.

- *Any two kinds cancel at equal sizes, kinds may differ:* cancelling with ratio at most 2, or difference at most 1, is impossible (totals up to 4). "No answer smaller than the difference" is impossible too.
- *Only a,c and b,c must cancel:* difference at most 1 is impossible at 4, at most 2 is impossible at 6.
- *Interchangeable kinds:* 0 is forced in a_r + b_s for (3,1), (4,2), (5,1), (5,3), (6,2), (7,1). With r = s given, these are all pairs of equal parity with total up to 8. Unequal parity is never forced (tested up to 7).
- *Not forced for kinds that may differ:* one single ordered pair (3,1) or (4,2) can be free, up to total 6.
- Guess, not proved: the parity statement holds for all whole sizes. For real sizes it does **not** follow from the tables, because answers off the grid are then allowed.

**g. Rules that work, any number of kinds.** Equal kinds add.

- *Every value up to the total:* a_r + b_s = 0 and all a_t, b_t with t up to r+s. By hand for real sizes [mine]; [program] to total 9.
- *The same with parity:* only t of the parity of r+s, and 0 only for even r+s. It keeps one more fact, the parity. [program] to total 9.
- *Rest of one partner* (the worker's rule): repeated with my own test, no failure for 3 and 4 kinds, to total 9. The same rule with parity **fails**. So the smaller rule and the parity cannot simply be combined.

## 4. Our claims

`crowd.py search` for set-valued or incomplete sums, coarse descriptions, lumping, quotients, intervals, hidden phases: no claim on set-valued sums or on lumping. Distant only: clm-j4wpmzvz, clm-psvb97km, clm-2atghf6k, clm-verz8zqu, clm-fzg2km6p.

## 5. Limits

- Not read in the original: Marty 1934, Krasner 1983, Vougiouklis 1990, Dunkl, Jewett, Spector.
- "Not found" means: not found in a handful of searches.
- Nobody has attacked section 3.
