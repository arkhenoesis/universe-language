# Was the stable version studied? How small can the failure of free grouping be?

Digger, item J, 25 December 2026. About [proof.md](../proof.md) and the worker's measurements.
Marks: [full], [part] = the sections named were read, [abstract], [search extract], [memory].

**Failure** here means what the worker measures: the largest distance between (x+y)+z and x+(y+z) on the star of kinds, divided by the sum of the three sizes.

## Answer

1. **I did not find our stable version.** I found no bound on this failure for three or more kinds, and no work that asks for it in this form. Few searches; not a proof that it is new.
2. **The neighbours are large.** "Nearly associative" is well studied, but with another ruler: how MANY triples fail, or a failure below a FIXED size. Ours is the WORST triple, measured against its own size.
3. **One theorem comes close to ours and should be cited:** a tree with a branch point carries no group whose translations are continuous (section 1).
4. **Sums that are sets do not rescue three signs** as long as opposites are unique (section 3; short proof, mine).
5. **A small bound of my own** came out of the reading (section 2). Please attack it.

## 1. What exists

| Work | What is proved | Contains our theorem? | Bound on our failure? |
| --- | --- | --- | --- |
| "Trees as topological groups", Theorem treenogroup in arXiv:1910.04589 [part: that section, LaTeX] | A tree with more than one point and a group structure with continuous left and right translations is homeomorphic to the real line | **No, but close.** For real sizes a star with three legs is such a tree. It needs continuity, and needs neither "equal kinds add" nor "finitely many kinds". Ours needs those two and no continuity, and covers whole and rational sizes | No |
| Gowers and Long, arXiv:1904.08732 [part: abstract, introduction, main theorem] | Finite set, cancellation on both sides. If a fixed share of all triples is associative, a large part of the table agrees approximately with a metric group | No | No. Counts triples |
| Levi, master's thesis [second hand: Gowers and Long] | If nearly all triples are associative, the table agrees almost everywhere with a group | No | No. This is the "99 percent" result. I found no text under the names Elliott, Freiman, Ruzsa |
| Green, arXiv:2002.11667 [second hand: Gowers and Long] | In that result the metric group cannot be replaced by an exact group | No | No |
| Ergun and others, "Spot-checkers" [part: start of sec. 4] | A fast random test whether a finite table is close to a group table | No | No. Counts entries |
| Goldreich and Tauber 2023, ECCC 2023/214 [search extract] | Testing group tables. They say it is not clear whether "near associative" and "near cancellative" together give "near a group" | No | No |
| Drapal and others on distances of group tables; arXiv:1509.05660 [search extract] | How many entries two different group tables must differ in (a quarter is a common value for 2-groups) | No | No |
| Leitner and Vigolo, "An invitation to coarse groups", arXiv:2203.08591 [part: introduction] | Theory of operations that obey the group laws up to a bounded error | No statement on stars or trees found by word search | No. **Nearest language for our question.** Error is a fixed length, not a share of the size |
| Alsina and Ger 1988, doi 10.1155/S0161171288000511 [search extract] | Two associative copulas are near if their generators are near | No | No. Both are exactly associative |
| Kochanek, arXiv:2303.07869 [abstract, definitions] | Stability of T(xy) = Psi(T(x),T(y)) with Psi not quite associative; defines an "associative defect" | No | No. Linear maps on algebras |
| Hyers and Ulam, Cauchy's equation; quasi-morphisms [memory] | A map that is additive up to a constant is near an additive map | No | No. The target group is given; our operation is the unknown |

**Barycentres and medians on trees.** I found no paper that treats the mean on a star as an addition and measures its failure. One search, so weak evidence.

## 2. A lower bound (mine, not attacked)

**Claim.** Real sizes, a star with at least three legs, star distance. Assume:
- 0 changes nothing;
- each x has an opposite -x with (-x) + x = 0, and the size of -x is at most s times the size of x;
- **steady sum:** the distance from x+y to x+y' is at most L times the distance from y to y'.

Then the failure is at least **1 / (2 (L (1 + s) + 1))**. For L = 1 and s = 1 that is **1/6**.

**Proof.** Take x of size 1 and R < 1/L. For y of size at most R the sum x+y stays within a distance below 1 of x, so it lies on the leg of x, which is a line. Take three points p1, p2, p3 of size R on three legs. Their images lie on a line, so one, say that of p2, lies between the other two or on one of them. The path from p1 to p3 through 0 is sent continuously to this line. So some y on the path has x+y = x+p2. But y is at least R away from p2. Let e be the failure. Adding -x from the left brings x+y back to y up to e(1+s+R), and x+p2 back to p2 up to the same amount. Both start from the same value. So R <= 2e(1+s+R). Let R go to 1/L.

**What it is worth.**
- It uses neither "equal kinds add" nor "finitely many kinds". It is the tree theorem of section 1 with a number.
- It is weak. On seven concrete rules with L = 1 a random search found failures of 0.65 or more ([script](scripts/three_legs_check.py), [output](scripts/three_legs_check.txt)). The worker's rules reach 0.50.
- It says nothing about rules that jump. The worker's searches allow jumps, so his numbers are not covered.
- It needs the star distance. If neighbouring kinds count as near (arrows with n directions), the failure can go to 0, as the worker sees.

**For whole sizes, a remark.** Different values are at least 1 apart. So a failure below 1/N means that all triples with total size up to N group exactly. The question is then how large a finite piece can be exact.

## 3. Letting the sum be a set

- **Viro, arXiv:1006.3034** [part: definitions and the tropical real numbers]: signs with sizes where the larger wins, and a + (-a) is the whole interval from -|a| to |a|. Grouping is free. Two signs. Equal values give a + a = a, so "equal kinds add" fails.
- **Bowler and Su, arXiv:2003.03751** [part: definitions, Theorem classgroups, the lemma behind it]: call a sum stringent if x + y is one value except when y = -x. Every such hypergroup is a ranked stack of pieces; each piece is the Krasner hypergroup, the sign hypergroup, or an ordinary group. The higher piece wins; opposites give 0 and everything below.

**Consequence 1 (mine, short).** Add our (0), (2), (5) and unique names to a stringent sum. In the first two pieces x + x contains x or 0, but (2) says it is twice x, so every piece is a group. A kind cannot spread over two pieces, since then the higher value would win and sizes would not add. So each piece is a world of our theorem and has exactly two kinds. **The kinds come in pairs: 2, 4, 6, ... Never three.** This contains our theorem as the case of one piece, but it uses our theorem.

**Consequence 2 (mine, short; whole or rational sizes).** Take any hypergroup in Viro's sense: free grouping, unique opposites, -(x+y) = (-y)+(-x). Many-valued sums are allowed between all different kinds. Let equal kinds add to one value. Then the opposite of (k, r) has a kind k' that does not depend on r; k'' = k; and k' is not k, because (k, r) + (k, s) is not 0. So the kinds pair off. **A finite number of kinds is even. Three signs are impossible here too.**

**What does allow three.** Give up unique opposites. Trivial example: equal kinds add, and two values of different kinds give the set of ALL values. Grouping is free for any number of kinds from two on, and everything can be cancelled. The price is that the sum says nothing. Whether a sharper set rule exists for three kinds is open for me. That would be a good question: how much must the sum leave open?

**Many-valued groups** (Buchstaber; order three: arXiv:2508.04454) [search extract]: finite lists of values instead of sets. Classified for three elements, not for kinds with sizes.

## 4. Our own claims

`crowd.py search` with: associative, associativity stability, free grouping, three signs, hyperfield, multivalued sum, quasigroup, approximate group, median. No related claim. The hits are about other subjects (sign recovery, clocks, records).

## 5. The two open texts from item I

- **Koon and others 2013:** OpenAlex and Semantic Scholar know only the DTU Orbit copy; a web search also names core.ac.uk/download/18495749.pdf. Both sites refused my automatic requests in item I, so I did not ask again. No arXiv copy found.
- **Tang 2026:** only Zenodo. No arXiv copy found.
- I did not use archive copies of these pages, because that would go around the refusal. A person with a browser can open them.
