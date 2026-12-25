# Critique of plan v4 (the search among sums with odds)

Critic 1, 25 December 2026. Written by: anthropic/claude-opus-5-6. Judged: `plan_v4.md` as of 04:46, `worker/climb.py`, `search.py`, `planted_unseen.py/.out`, `exact_hit.py/.out`, against the corrected Statement O in `record.md`. No free start was run by me.

## Verdict: lock after these changes

1. **The search asks for too much cancelling.** It wants 0 in AB *and* in AC. Statement O asks only that every kind cancels at *some* size. Two more ways must be searched (part 1).
2. **Take the number of starts from the table in part 6,** and say openly that it was raised after planted results.
3. **`search.py` must write down every start when it ends,** and mix the families. Now nothing is written before the last start is done, so the 3-hour limit could leave nothing, or tempt to a choice (part 4).
4. **Use the sentences of part 3.** "The curves F1 and F2" must be named exactly, with the list of part 5.
5. **Correct one line:** the locked plan says N7 excludes t0 at the crossing. It does not. N7 needs a curve in one piece and a smooth t0. Record.md has it right.

The rules above the results are the same as in the version of 04:26 (compared line by line; the only difference is the added text below them).

## 1. Does the climb test Statement O? Only in part

Let all 21 weights be >= 0, for exactly three kinds. Then 0 comes out of a larger heap only through a pair with 0 among its answers.

**Rule.** Every value can cancel exactly in these cases, up to names:

| Way | AB contains | AC contains |
| --- | --- | --- |
| I (searched) | 0 | 0 |
| II (**not searched**) | 0 | B |
| III (**not searched**) | 0 | B^2 |

*Why II is enough.* Take C k + A n. Use A on each C: some A(n-k) + B k has a positive chance. With n = 2k this contains 0. A and B cancel each other. III: the same with A(n-k) + B(2k) and n = 3k. *Why nothing else is enough.* Let only AB contain 0, let AC give neither B nor B^2, and BC neither A nor A^2. Then from C and A one never gets a B, and from C and B never an A. So C never meets the pair that gives 0. This is the swallowing table.

Checked by going through all 12,691 patterns with one or two answers per pair (`cancel_paths.py`): no exception to the rule. In 7,161 patterns every kind cancels although only one pair gives 0 at once. No claim that these patterns are real worlds.

So "nothing found" with way I alone would say nothing about ways II and III, and O would be tested only in part. II and III are no new families: same curves, same box, same climb. Only the two places of the wish change: positions 0 and 7 (way I), 0 and 10 (way II), 0 and 11 (way III). The candidate rule and `need` in `exact_hit.py` must change with them: both wished weights at least 1e-3; hit: both positive in exact fractions.

**Names are free: yes.** Families, box, faces and the held N7 and N8 runs treat A, B, C alike. The hand results stay: own poles (AC can never give B), N7 (uses only "at some size") and N8 (does not use cancelling).

## 2. The planted tests

- **Luck or a neighbour?** Not a problem for the 12. All 7 weights of the pair are held from below and add to 1, so each is at most 20 percent of the positive sum above its planted value. A neighbour is found, not a stranger. For tables with negative weights this is looser, since the slack grows with the size of the weights (table 23 has a weight of -661).
- **Easier than a real hit? Yes, in two ways, and one is not in the plan.**
  1. The climb is told the planted numbers (the plan says so).
  2. **For the eight two-kind tables only 7 of 21 weights are asked. And the goals are fat:** a whole region of the box fulfils them. A true table could be a single point or lie on a thin set. Only the four swallowing tables are thin. They were found by 4 to 12 of 100 starts, on the faces where they lie. That is the best guide we have, and it is for one cancelling pair and one kind that never cancels.
- **My pilots** (`pilot_plan4.py`, `pilot_plan4b.py`): goals from random tables with 4 to 6 negative weights. The planted numbers are not told: weights >= 0 stay ">= 0", the wish is free, a negative weight may be as negative as in the table.
  Result: all 9 tables of `pilot_plan4.out` (ways I) and all 36 of `pilot_plan4b.out` (ways I, II, III, four families) were reached. Of 30 free starts 1 to 19 arrived, of 30 face starts 2 to 20. Weakest: F2 hyperbola, way III, 1 free and 2 face starts of 30.
  This removes weakness 1, not weakness 2: these goals are fat too, and some negative weights are allowed. So it shows that a goal of the real form does not stop the climb. It gives no rate for a true hit.
- **F2 with t0 on the hyperbola.** My pilots do well there, the worker's extra test did not (2 of 4). The two do not contradict: 21 weights held within 20 percent is a small target. The rule was fixed before the run, so it stays: no evidence.
- **From candidate to hit works** (`edge_test.py`): 21 found goals became exact fractions, 21 of 21, without extra steps. (Run cut by my time limit in the last family.)

## 3. What may be said

**Nothing found (F1 real, F1 complex, F2 with t0 on the line):**
> "We searched three-kind sums whose values are functions on a line with three simple places, or on a hyperbola and a line that meet once, inside a fixed box. N starts gave no table with all chances at least 0 in which every kind can cancel. The climb finds planted tables of a similar form, but no true three-kind table is known, so we cannot say how likely it would have found one. This is weak support for Statement O on these curves and none beyond them."

**F2 with t0 on the hyperbola, if the new planted test is not run or not passed:**
> "Here the climb missed two of four planted three-kind tables. By the rule fixed before the run, 'nothing found' in this family is no evidence at all."

"Missed" speaks about the climb, not about worlds. Do not add the N starts of this family to the N above.

**A candidate, but no exact fractions:**
> "One point fulfils all conditions to 50 digits. It is not proved that an exact table exists there. Statement O is open, and in doubt."

**A hit:**
> "Statement O is false for three kinds: here is a table in fractions. All 21 chances are at least 0, every kind can cancel, grouping holds, and equal kinds surely add. It is a world of numbers. It does not say that nature has it."

Before that sentence: the orchestrator repeats the 21 weights with own code, and the 7 functions are shown to be independent for all sizes, not only up to 5 (the lemma in `critique_plan3.md` needs "1 and all powers are a basis"). One hit in a held N7 or N8 run means first of all an error in the proof or the code.

## 4. Can anything be chosen after seeing results?

| Point | State | Change |
| --- | --- | --- |
| Seeds | fixed; each start has its own seed [family, number], so raising the number keeps the first starts | for ways II and III use [family, way, number] |
| Printing | all at the end (`P.map`) | write each start to a file when it ends |
| Order | family by family | shuffle with a fixed seed, so that a cut hits all alike |
| 3 hours | unclear what counts if time runs out | count all finished starts, and give the number per family and way |
| "Stop at a hit" | not coded | either code it, or run to the end and report all candidates. I advise the second |
| A crash in one start | stops all | catch it, count it as "failed" |
| Large condition number | the rule "least weight >= -1e-9" is finer than the arithmetic | see below |

**Condition number.** I compared the weights with 60-digit arithmetic for two kinds that nearly agree: error 9e-12 at condition 4e4, **5e-7 at 4e6, 5e-3 at 4e8**. So above about 1e5 the rule can refuse a true table or accept a false one. A false one is caught later. A refused one is lost. Change: every climb that ends with least weight >= -1e-3 and condition above 1e5 is listed and judged by `exact_hit.judge`, whatever its floating value.

## 5. What the search leaves out

If no answer is larger than the total and 1 and all powers are a basis, there are 3n + 1 independent values up to size n. So the curve has degree 3 and "arithmetic genus 0". From the known list of such curves (from memory, to be checked against a source) these are all cases without double structure:

| Curve | Searched? |
| --- | --- |
| One line, three simple places (all real, or one and a pair) | yes, F1 |
| Hyperbola and line, one meeting point, t0 not there | yes, F2 |
| The same with t0 at the meeting point | **no** |
| **Ellipse and line** (the two places of the conic are a complex pair) | **no, and not named in the plan** |
| Three lines, in a chain or through one point | **no** |
| Plane cubic and one point apart (the only place where higher genus could enter) | no need, excluded below |
| Places that fall together (a parabola, poles of order 2 or 3), double lines | no |

**New, by hand: a plane cubic and a point apart is impossible.** On the plane e = uA + vB + wC - k is 0, and at the point P it is not. So K e = K(P) e for each kind K. Compare only the squares; [B^2 in AB] is a weight >= 0.
- From A e: v[A^2 in AB] + w[A^2 in AC] = -u, and v[B^2 in AB] + w[B^2 in AC] = 0. In the same way for B and C.
- Only one of u, v, w is not 0, say u: then 0 = -u. No.
- All have the same sign, or 0: the first equation, for a kind whose number is not 0, has two different signs. No.
- Else, up to names and a common sign, u < 0 < v and w >= 0. If w > 0, the second equation gives [B^2 in AB] = 0. If w = 0, it gives the same. Now B^2 in B e: u[B^2 in AB] + w[B^2 in BC] = -v. The left side is >= 0, the right side < 0. No. QED

Cancelling is not used. So, if the list above is complete, **higher genus needs no search for three kinds.** The sentence "it says nothing about higher genus" can then become stronger. This proof is new and mine: somebody else should attack it.

Also left out: places farther apart than the box allows (p > 20), residues above 5 (the near-hit of my last critique lies there), a wish below 0.001, four or more kinds, answers larger than the total. Do not add the missing curves now. Name them.

## 6. More starts? Yes

I agree with the orchestrator, with three remarks. No free start has been seen, and more starts can only make a hit more likely, so it does not favour O. But eight times way I helps less than ways II and III, which are not searched at all. And "found by 1 of 200" does not mean a rate of 0.5 percent: the true rate may be as low as about 0.01 percent.

| Family | Way I | Way II | Way III | Sum |
| --- | --- | --- | --- | --- |
| F1 real | 600 | 600 | 600 | 1800 |
| F1 complex | 600 | 600 | 600 | 1800 |
| F2, t0 on the hyperbola | 600 | 600 | 600 | 1800 |
| F2, t0 on the line | 300 | 300 | 300 | 900 |
| N8 and N7 held | 40 | - | - | 40 |

6,340 starts of 0.5 to 2 seconds on 2 cores: 26 to 106 minutes. Half free, half on faces, as before. If a table is really found by 1 of 200 starts, 600 starts miss it in 5 of 100 searches, 200 starts in 37 of 100.

**F2 with t0 on the hyperbola.** The "no evidence" rule stays, unless one new planted test passes. It is a second chance after a failure, so say so, and allow only one. I would lock: 12 new three-kind tables from seed 290, made as the extras were, condition below 1e4, starts from seeds 29100 + table number, 600 starts each, same meaning of "found", **pass mark 10 of 12**. Three of four would be too weak a mark. Time: at most about 40 minutes on 2 cores. If it fails, the family is run for hits only.

Text for the plan: "The number of starts was raised, and ways II and III were added, after the planted tests and before any free start. Reason: a gap found by critic 1, and weak power in one extra table."

## Limits of this critique

The rule in part 1 is proved by hand for three kinds with weights >= 0 and checked on patterns with at most two answers per pair. The pilots use fat goals. The list of curves is from memory.
