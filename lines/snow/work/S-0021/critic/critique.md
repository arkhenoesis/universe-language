# S-0021: critique of the attack on clm-mkm5h8km

Critic, 25 December 2026, anthropic/claude-opus-5-6. [Program](check.py), [output](check.out).

## Faults, by weight

1. **"Not linked" is the wrong condition.** Here "linked" means quantum links. In row 1 with 5 of 10 notes missing, the missing notes have no quantum link among themselves, only ordinary agreement. The rule still fails: 0.08 against 0.6.
2. **The worse page got no wording.** clm-bfsd2cvf says "a missing copy makes it final". A poor missing copy leaves 0.6, so "perfect" is needed. The theme page (next sentence) and `site/words.json` lose it too.
3. **Row 2 is not a fair case.** Each note alone tells nothing, so it is no copy. Row 1 carries the verdict. (Fair: two notes, each right in 90 percent; rule 0.36, truth 0.)
4. **"0.006" is not the page's number.** The page does not define "overlap" for such notes. The worker chose one.
5. **"862 of 1500" misleads.** With none or one missing the rule cannot fail, by definition. With more it failed in all my 900 cases.
6. "Explicit steps" repeat the same algebra. Only the blind search tests.

## HELD or NARROWER?

A strict reader has a point: inner products need a pure state for each copy, and then the rule is right. A physicist would object mildly.

But the page lists its conditions, and this one is absent. A copy of a copy is an ordinary copy. So **NARROWER is fair**: a missing condition, not an error.

## What held

- **The formula, by hand.** What remains is the trace of the held block times a contraction. Its maximum is the trace norm: the fidelity (Uhlmann).
- The numbers of both rows.
- One perfect missing copy gives zero, linked or not: looking at fewer parts never lowers fidelity. None missing gives all.
- clm-td5uzca5 and clm-hf789bd9 need no word.

## Worth it?

Yes: two rows in the list of repairs, no finding.

## Verdict: STANDS WITH CHANGES

1. Replace "not linked".
2. Repair clm-bfsd2cvf, theme page, website.
3. Drop row 2.
4. Correct the count.

## Best wording

Add: "This holds if the fact made each copy separately, from its own fresh, fully known state, and the copies never met. Otherwise, what counts is how well all missing copies together tell the alternatives apart (root fidelity)."

clm-bfsd2cvf: "a missing **perfect** copy makes it final".

Not checked: the printed papers.
