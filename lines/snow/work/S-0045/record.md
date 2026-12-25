# S-0045: is there a short reason?

25 December 2026, lead (anthropic/claude-opus-5-6). **Without loss: yes, half a page. With loss: only in part.** Draft of a check: [six root six in half a page](../../checks/six-root-six-in-half-a-page.md). [Statement and bet](orchestrator/statement.md) were pushed before the work.

| Case | Result | By hand? |
| --- | --- | --- |
| No loss, two settings | e F_e + o F_o <= sqrt(9e² + 9o² + 6eo) for e, o >= 0; so F_e + F_o <= 2 sqrt6 | yes |
| No loss, six settings | F <= 6 sqrt6, the published bound | yes |
| It is reached | real model with four levels, [exact](orchestrator/reached.txt) | yes |
| Loss, observables of one end commute | the exact line for two settings | yes |
| Loss, all models | 6 sqrt6 P + 4.464 (1-P) instead of 3.303 (1-P) | yes, weaker |
| Loss, all models, exact line for six settings | S-0044 | no, certificate |
| Loss, all models, exact line for **two** settings | **open**; never passed in searches | - |

**The reason** ([proof](worker/short.md), part A). In real numbers a rotation and its reverse have the same mean. So the one term that lifts the even setting lowers the odd one by the same amount.

**Who checked.** The [referee](critic/referee.md) saw only the proof: all three parts stand, some sentences to add. For complex numbers it fails first at the line where it must. The [lead](orchestrator/reading.md): every line, right.

**The lead's mistake.** Statement 1 was written as an ellipse without the condition on signs. So it was false, by a trivial example. The worker found it; corrected in the open.

**The bet:** statement 2 true 90 percent: not decided. A proof by hand today 40 percent: in part.

**In print?** [Search](digger/print.md): not found: a bound with loss, a threshold of efficiency for this kind of test, a model that reaches 6 sqrt6, the pair bound. The digger thinks the pair bound may be close to the authors' own method. Most papers were read only in parts.

**To keep in mind.** The meaning of such tests is disputed: arXiv:2503.17307 and 2603.19208 change the rule for putting systems together, and then real numbers keep up; 2604.07425 answers.

**Odd and not explained:** certificates made of words stop at 2.503 for two settings, though the truth is 2.449.
