# S-0021: attack on clm-mkm5h8km, "What can be undone is set by the missing copies"

Worker, 25 December 2026, anthropic/claude-opus-5-6. [Criteria](criteria.md), [program](missing.py), [output](missing.out).

## Result: NARROWER THAN STATED, a small fault, on the page only

The product rule needs copies that are **not linked among themselves**. The title and the second sentence held. The proof in the founding record is right: it starts from unlinked copies.

## The attack

State: a·(fact 0, others E0) + b·(fact 1, others E1). The holder may do one step if the fact is 0 and another if it is 1. By Uhlmann's theorem the largest restorable share of the starting coherence is

**F = root fidelity of the two states of the missing part, taken as a whole.**

Unlinked pure copies: F is the product of the overlaps. Linked copies: it is not. F is never above the smallest single value.

| Case (pure joint state) | Missing | Product rule | True share |
| --- | --- | --- | --- |
| first note right in 90%, then copied perfectly, 10 notes | 10 | 0.006 | **0.6** |
| copies linked from the start, the fact turns only a sign, 2 copies | 2 | 1 | **0** |
| the same | 1 | 1 | 1 |

- **Row 1 is the plain case.** Copies of a poor note say nothing new.
- **"Product 0, but all restorable" cannot happen:** one single value 0 makes F zero. So "one perfect missing copy makes it zero" holds, linked or not.
- **None missing:** all comes back, for every pure joint state.

**Test:** explicit steps reached F in 4500 random cases. A blind search in small cases reached F and never passed it. The rule failed in 0 of 1500 unlinked cases and in 862 of 1500 linked ones.

**Best defence of the page.** Read strictly, "overlap" needs a pure state for each copy. Then the copies are unlinked by themselves, and the rule holds. I do not count this as enough: the page never says it, and copies of a note are ordinary copies. A strict reader may say HELD.

**A wording that would hold:** "... times the fidelity (square root form) of the two states of all missing copies taken together. If the copies are not linked among themselves, this is the product of their overlaps."

## Do we have it already?

- **Programme:** yes, but in no claim that I found. An older note of programme D (FME-268) proves the general form and has row 2. A later founding record (U-0183) uses it and says that the rule is for copies that do not mix.
- **Print:** yes. arXiv:2611.26368, equations 5.2 and 5.10 (read in parts). An earlier form: arXiv:1502.07030, equations 5 and 6 (parts). Related: arXiv:1601.05829 (nearly full). Five look-ups.

## What rests on it

| Claim | Reached? |
| --- | --- |
| clm-bfsd2cvf (final for whom; core) | conclusion no: it needs only the second sentence. Its page says "a missing copy", without "perfect"; row 1 shows why the word matters |
| clm-td5uzca5 (99 copies; core) | no: none is missing; its loss for each copy is a separate assumption |
| clm-hf789bd9 (ten holders) | no, same reason |
| clm-vfgqq3y5, clm-r2thzhvt (related) | no: the first uses the general form, the second is measured |

The theme page gives only the second sentence. It is right.

## Certainty

The mathematics: very sure (proof, program, print). The verdict "narrower" and not "held": about 75 percent, since it hangs on the word "overlap".

## Not checked, and slips

- I opened the record right after the criteria, before the program. So my derivation is not independent.
- The criteria allow any step that keeps the two chances. That is too wide: throwing the system away and making a new one passes.
- More than two alternatives; lucky single outcomes; the chip and cat numbers.

## For the owner

Somebody tosses a quantum coin, and notes are made of the result. Can it be undone? Our claim says: multiply how much each missing note tells.

That is right if each note was made by itself. It is wrong if the notes hang together. Ten copies of one poor note tell no more than the one poor note. Our rule counts them ten times.

The main message stands: if one perfect note is missing, nothing can be undone. If none is missing, everything can. No other claim falls.

The old proof was right. The page lost a condition, as in S-0019. One added sentence is enough. The right rule is known, in print and in our older notes. So this is a repair of words, not a discovery.
