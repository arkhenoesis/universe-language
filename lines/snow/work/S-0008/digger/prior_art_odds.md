# Three signs with chances: was it known?

25 December 2026, digger. For `../../../findings/with-odds-three-signs-cannot-all-cancel.md` and `../proof_odds.md`. Marks: [part] = the parts named were read, [extract] = a search summary only, [memory], [own] = my step, **not attacked**.

## Answer

1. **I did not find the statement,** neither proved nor disproved, and no theorem that gives it at once.
2. **The objects have names.** What we study is a commutative *discrete semiconvo* (arXiv:1707.09004), or a commutative *positively multiplicative* algebra with a countable basis (arXiv:2205.08889), whose basis is 1 and the powers of three elements.
3. **The usual theory excludes three at once, for a simpler reason** (section 1). So our theorem says something only where a value may have several opposites. Please say this in the finding.
4. **No known example with three kinds that all cancel when answers may be larger than the total.** So whether that condition is needed stays open.

## 1. With one opposite each: three is impossible in one line [own]

In the usual theory the basis carries a mirror * (an involution). The value 0 is among the answers of x + y exactly if y = x*. This is an axiom in every version I read: hypergroups with chances (arXiv:1707.09004, definition), generalized hypergroups (Obata and Wildberger, axiom A3); for C-algebras and table algebras [extract].

> Let equal kinds surely add. The mirror maps the basis onto itself and keeps products (all is commutative). Let A* = m steps of kind L, and L* = r steps of kind M. Then A = A** = rm steps of M. So M = A and rm = 1, so m = 1: the mirror exchanges kinds. If a kind were its own mirror, then A + A would have 0 among its answers. But A + A is surely 2 steps of A. So **kinds come in pairs, and their number is even.**

- No limit on the size of an answer is used, and no positive chances. It also excludes 5, 7, ...
- It is the same argument as for sets with one opposite each (S-0003).
- So "three" in our theorem is hard only because the single opposite is not assumed.

## 2. Near hits

| Work | What is alike | Which condition differs | Read |
| --- | --- | --- | --- |
| Obata, Wildberger, "Generalized hypergroups and orthogonal polynomials", Nagoya Math. J. 142 (1996) 67-93 | basis with 1, finite sums; signs of the weights even free | a mirror with exactly one opposite. Three is excluded by section 1 | [part: introduction, definition, first lemma] |
| Kumar, Ross, Singh, "Hypergroup deformations of semigroups", arXiv:1707.09004 | the same objects: finite chances, 0, free grouping, no mirror asked in the "semiconvo" | they keep a given addition with single answers and change only x + x for values with x + x = x. We have no such values, and we change the sums of unlike kinds | [part: definitions, main theorems] |
| Guilhot, Lecouvey, Tarrago, "Basics on positively multiplicative graphs and algebras", arXiv:2205.08889 | commutative algebra, countable basis with 1, weights >= 0, **no mirror asked** | nothing on powers of a few elements. Their section 7: basis elements of a special kind, those that move the positive cone onto itself, form a commutative group. That is near to "sure" cancelling; ours happens with a chance | [part: definitions, examples, start of section 7] |
| Kildetoft, Mazorchuk, "Special modules over positively based algebras", arXiv:1601.06975 | positive basis, no mirror | finite dimension only | [part: a word search in the text] |
| Schwartz, "Classification of one-dimensional hypergroups", Proc. AMS 103 (1988) 1073-1081 (a correction: 107, 285); Zeuner on the line and the circle | few "ends" for sums with chances on a line | continuous sizes, and the space is an interval or a circle from the start; the mirror is assumed. Stars are not treated in what I saw | [extract] |
| de la Iglesia, Juarez, "Birth-death chains on a spider", arXiv:2111.10450 | a star with several half lines and chances | one random walk on the star; no addition of all values. A word search found no product formula and no hypergroup | [abstract, word search] |
| Polynomial hypergroups, also in several variables (arXiv:2104.14322 [extract]) | products written with weights >= 0 | equal ones do **not** add surely (n + n has many answers), and each value is its own opposite | [extract] |
| Voit and others: hypergroups from graphs | chances from distances in a tree | kinds are not kept; one opposite each | [extract] |

Nothing at all came up for: Walsh Brownian motion with a product formula; hypergroups on a star; the twisted cubic with quadrics of weights >= 0; copies of the whole numbers glued at 0.

## 3. Is "no answer larger than the total" needed?

**Not known.** I found no example, and the usual theory cannot give one (section 1). Such an example must have values with several opposites. This is a gap in our knowledge, not a sign that the condition can be dropped.

## 4. Exact words for the finding

> **Known before.** Sums with chances are studied as hypergroups (Dunkl, Jewett, Spector) and, without the rule of a single opposite, as "semiconvos" (arXiv:1707.09004, read in part) or as positively multiplicative algebras (arXiv:2205.08889, read in part). In a hypergroup each value has exactly one opposite. If equal kinds surely add, the opposites then join the kinds in pairs, so their number is even and three is excluded at once, whatever the size of the answers. Our statement is about the case where a value may have several opposites. For that case we found no such statement in about 24 searches on 25 December 2026 (arXiv abstracts and open web pages). We also found no example with three cancelling kinds when answers may be larger than the total. Older work on hypergroups and algebras with a positive basis is badly covered by such searches.

The present sentence "so our case lies outside" is right, but too weak: the single opposite does not only leave our case out, it decides it.

## 5. Limits

- 24 queries: 10 on arXiv, 14 on the web. Four of the arXiv queries got no answer at first (table algebras, structure constants, signed hypergroups, discrete hypergroups with involution). **Asked again the same day: all four were answered, with 0 hits each.** A control with "table algebras" alone gave 20 hits, so the server did work; the seven newest titles are about finite ones or schemes and none is near. arXiv abstracts hold little of this older subject, so this adds only a little weight.
- Not opened: Ross, "Signed hypergroups, a survey"; the book of Bloom and Heyer; Arad and Blau on table algebras; Schwartz 1988; Zeuner; the theses on semihypergroups. MathSciNet and zbMATH were not searched.
- The best people to ask work on commutative hypergroups or on fusion rings. An expert may know the statement as an exercise on ordered algebras.
- I did not check the proof itself.
