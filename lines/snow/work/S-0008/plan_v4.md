# Plan S-0008, version 4: a stronger climb

**State: written 25 December 2026, not locked. No free start of the search has been run.** The locked plan stays as it is: [plan_locked.md](plan_locked.md).

## What changed and why

- **Why.** Nine planted tests were run before any free start: seven passed, two failed ([planted_tests.out](worker/planted_tests.out)).
  - T2c failed: the old climb (Nelder-Mead) found the swallowing table in 0 of 20 starts. It did not come back even from distance 0.001 ([planted_diagnose.out](worker/planted_diagnose.out)). So it had no power.
  - T3a failed because the test was wrong. It allowed only the outer weight of 0 to be negative. With own poles at x < m < y the weights of 0 obey (y - x) g_xy = (m - x) g_xm + (y - m) g_my. So that table cannot exist.
- **When.** The change came after planted tests and before any free start. It is the last change. If the planted tests fail again, there is no search.
- **What is the same:** question, statement O, rival R, families, box, number of starts, rules for candidate and hit, 3-hour limit.
- **What is new:** the climb, starts on faces, the wish for the weight of 0 during the climb, T3a, the seeds, one test on unseen tables with a pass mark, "a step outside the box is refused" (the locked plan said that leaving the box ends a climb).

## The search

- **Climb** ([worker/climb.py](worker/climb.py)). Find the largest s so that every one of the 21 weights is >= s and the weight of 0 is >= wish + s in AB and in AC. The names A, B, C are free, so two fixed pairs are enough. The weights come from the exact formulas (residues, no sample points), in floating point. They agree with the older engine to 2e-13 on 800 random tables.
- **Step.** All weights are replaced by straight lines near the point. A linear program gives the best step inside a small cube. The cube grows after a good step and shrinks after a bad one. At most 150 steps. A climb ends at s >= -1e-10, or when it is stuck (less than 2 percent gain in 15 steps, or a cube below 1e-9).
- **A step outside the box is refused,** also a step to a condition number above 1e8.
- **Wish.** For each start and pair drawn between 0.001 and 0.32, evenly on a log scale. With the wish always at 0.001 most climbs stuck near tables where kinds become equal. Cost: a start with a large wish passes by worlds that cancel less often than that.
- **Faces.** Every second start lies on a random face, so exactly half. A face means: chosen numbers are 0.
  - F1 real: each residue is 0 or free by a coin. F1 complex: a kind may lose the real place or the pair.
  - F2: a kind may be constant on the hyperbola or on the line. With t0 on the line, "constant on the hyperbola" is the value 0 there.
  - The climb first stays on the face. If it fails, it goes on freely from there. Free and face starts are counted apart.
- **Starts and new seeds** ([worker/search.py](worker/search.py)):

| Family | Starts | Free / face | Seed |
| --- | --- | --- | --- |
| F1, three real places | 200 | 100 / 100 | 191 |
| F1, one real place and a pair | 200 | 100 / 100 | 192 |
| F2, t0 on the hyperbola | 100 | 50 / 50 | 193 |
| F2, t0 on the line | 100 | 50 / 50 | 194 |
| N8 held (real, complex) | 10 + 10 | condition kept, no faces | 195, 196 |
| N7 held (real, complex) | 10 + 10 | condition kept, no faces | 197, 198 |

  Seeds 81 to 85 of the locked plan are not used.

## Planted tests

**Known tables, used for tuning.** The nine old tests with the new climb and the real rule: [planted_known.out](worker/planted_known.out). T3a now reads: own poles, any *one* of the 21 weights may be negative, all others >= 0, weight of 0 at least 0.001 in two pairs. All nine pass.

**Unseen tables, one single run** ([worker/planted_unseen.py](worker/planted_unseen.py), tables from seed 90). Written at 04:26, before this run:

- Twelve random tables in the box: four of the swallowing kind (F2, t0 on the line); four with two kinds, moved by a random map of the line into F1 with three real places; four with two kinds, moved by a random map into F2 with t0 on the hyperbola. In the last eight a third kind is there, and its products are left free. So the climb works in all 9 or 10 numbers of the real search.
- Starts: uniform in the box or on a random face, never placed near the table. As many as planned for the family: 200 or 100.
- *Found:* the climb ends at a table where every weight of the planted pairs is at least 80 percent of the planted one, and planted zeros are not below -1e-9. As the weights add to 1, this is the planted table or a close neighbour.
- **Pass mark: at least 10 of 12, and at least 3 of 4 in each family.** If not, no search.
- *Extra, without a pass mark:* twelve random three-kind tables with negative weights, four each in F1 real, F1 complex and F2 hyperbola. F1 complex has no other test: two kinds cannot have a pair of complex poles, since that needs 4pq > 1 with p + q <= 1. If fewer than 3 of 4 are found in a family, "nothing found" there counts as no evidence.

### Result of the unseen test (added after the run; nothing above was changed)

Output: [planted_unseen.out](worker/planted_unseen.out). **12 of 12 found, 4 of 4 in each family. Passed.** The climb was not changed afterwards.

| Tables | Found | Free starts that arrive | Face starts that arrive | Weakest table |
| --- | --- | --- | --- | --- |
| Swallowing, F2, t0 on the line | 4 of 4 | 13 of 200 | 21 of 200 | 4 of 100 starts |
| Two kinds, F1 real | 4 of 4 | 80 of 400 | 224 of 400 | 65 of 200 |
| Two kinds, F2, t0 on the hyperbola | 4 of 4 | 10 of 200 | 36 of 200 | 8 of 100 |
| *Extra:* three kinds, F1 real | 4 of 4 | 22 of 400 | 25 of 400 | 1 of 200 |
| *Extra:* three kinds, F1 complex | 4 of 4 | 17 of 400 | 13 of 400 | 4 of 200 |
| *Extra:* three kinds, F2, t0 on the hyperbola | **2 of 4** | 1 of 200 | 1 of 200 | 0 of 100 |

## What the power is, and what it is not

These lines stand beside any "nothing found".

- **F2 with t0 on the hyperbola: "nothing found" counts as no evidence.** This follows from the rule fixed before the run. Only a hit says something there.
- F1, real and complex: all eight extra tables were found, but one of them by only 1 of 200 starts. Such a table is missed in about 1 of 3 searches.
- **The unseen test is easier than the search in one way.** There the climb is told 80 percent of the planted weights. In the search it knows only ">= 0" and a wish for the weight of 0. With this real rule the power is known in one case only: the swallowing table in F2, one cancelling pair, 2 of 50 free and 8 of 50 face starts (T2c). For three kinds with two cancelling pairs no table is known, so no rate can be given.
- The planted two-kind and swallowing tables lie on faces, so face starts look good there. For the extra tables, which lie on no face, face starts are not better than free ones.
- F1 complex was tested only with the extra tables.
- **Not coded yet:** the last step from candidate to hit (rounding to fractions, exact check). It is needed only if a candidate appears. `search.py --check` built all 640 starts and climbed none; all lie in the box.

Time expected: about 640 starts of 0.5 to 2 seconds, so some 10 to 15 minutes on 2 cores. The limit stays 3 hours.

## What counts

Word for word as in the locked plan: candidate, hit, "open", what "nothing found" means, what refutes, and the stopping rule. No new family and no new climb after this.
