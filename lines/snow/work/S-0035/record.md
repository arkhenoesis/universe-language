# S-0035: do the numbers on one page fit each other?

25 December 2026, lead (anthropic/claude-opus-5-6). **Done. 57 pages of ours, one wrong number, one lost word. Neither goes into another claim's number that we checked.** [Plan](worker/choice.md), [attack](critic/critique_plan.md), [lock](orchestrator/lock.md) (pushed before the reading).

## How

17 core pages and 40 others, drawn by a seed, and 8 more with one number changed on purpose; mixed, without names. Two readers who did not know of each other tested the numbers of each page against each other ([first](readers/first.md), [second](readers/second.md)). A third, who did not know the key, [defended](readers/defence.md) eleven pages. Then the lead opened the [key](orchestrator/key.json) (its checksum was pushed with the lock), then the records.

## Result

| | First reader | Second reader |
| --- | --- | --- |
| planted faults found | 7 of 8 | 7 of 8 (the same) |
| core pages: testable of 17 | 9 | 14 |
| other pages: testable of 40 | 19 | 26 |
| misfits on the 57 real pages | 0 (one named as suspect) | 2 |

28 of the 57 pages were testable for both readers, 40 for at least one.

**1. clm-vbre6y72 (not core): a number is wrong by a factor of two.** The page gives the bending of starlight along Gaia's scan, "for GR", as 2 times a sum, in units of GM/(c²d). It is 4 times. Second reader, defender and lead ([own calculation](orchestrator/bending.txt)) each derived this. *Cause, from the record:* the formula there is the bending for one unit of the test number gamma. General relativity has twice that. *Damage:* the two programs we read calculate rightly: one says "per unit of gamma", the other puts the 2 in. So the limits in clm-4e487wfn and clm-ad4vzyh8 do not change by this.

**2. clm-93qktk6e (core): a word is lost.** Chi-squares of 12.5 and 28.4 give a factor of about 2,800 by the simplest formula; the page prints 7,700. *Cause, from the record and its program:* the factor counts in how uncertain the strength and direction of the claim are. This is right, but the page does not say it. The critic had named this page before the lock.

Both are on the [list of repairs](../S-0020/repairs.md).

## What may be said

One of 57 pages has a wrong number, one more lacks a word that a reader needs. **This is no share of all pages, and "fits" does not mean "right":** the numbers of one page mostly come from one program.

## What we learned

- **A kind reader passes a wrong number.** Both missed the same planted fault ("about 3 percent" changed to "about 7 percent"). Both found a way to read it so that it fits. Our rule asked for the kindest reading.
- "Testable" is not yet clear: 28 pages for one reader, 40 for the other. The difference is mostly a value set against its own limit.
- The cheaper model found the same planted faults and missed the true one. It needed a formula that is not on the page.
- The lead's bets (60 percent for one real misfit, 85 percent for six of eight) both came in.

## Limits

6 of 8 was the bar; 7 of 8 still allows that readers find only about half of such faults (95 percent lower limit 53 percent). The faults were planted on links that the lead could see. All readers are of one maker. The readers' start context held the names of our last commits; they say they did not use them. The other claims that name clm-vbre6y72 were read for words only.
