# S-0035: do the numbers on one page fit each other?

Main worker (anthropic/claude-opus-5-6), 25 December 2026. Numbers are **unchecked** unless marked.

## Candidates that died

| Candidate | Where it died |
| --- | --- |
| Are other gene maps half of what their crossings give, as in S-0034? | Needs many full texts; a hit leads only to a letter, which waits for the owner |
| "None of n" on our pages: is the limit given that this zero hides? | Only 3 of 879 pages have this form in digits, none core; "limit missing" is a judgement about words |
| Are our 71 titles true alone? | Words again; readers draw that line differently (S-0020) |
| No question, look back now | The way out if the critic stops this one |

**Done before?** Barely. S-0020 to S-0023 compared 65 pages with their records, not the numbers of a page with each other. S-0024 and S-0028 did it for single pages.

## The question

**On our pages with numbers, does a printed number contradict another number of the same page by more than rounding?**

- **Tested sentence:** no page does. **One page proves it wrong,** if two readers and a program agree.
- **Both can happen.** In psychology about half of the papers with tests had a p-value that does not fit (Nuijten 2016); 36 of 71 testable papers had an impossible mean (Brown and Heathers 2016). My guess: 40 percent for a hit among the core pages.
- **Serious rival for a hit:** the number is right and a word was lost. The record decides, after the verdict: copied wrongly, calculated wrongly, or word lost.
- **Strongest reason against:** the numbers of one page mostly come from one program. Then they fit even if all are wrong. So "fits" never means "right".

## The trial

[Rule](rule.md) first, then [five of 22 pages drawn](draw.txt) (seed 35), then [calculated](trial.txt).

| Page | Result |
| --- | --- |
| clm-uhpjbew9 | **fits**, but only by repetition: 1/2 + D in title and statement, D = w - 1/2 |
| clm-dxap27tk | 15/88 = 17.0 and 5/98 = 5.1 percent fit. p = 0.008 **fits in one reading**: Fisher's test, one side (0.0080). Two sides give 0.0096. Only the record says which |
| clm-983pdy2n | **not testable**: no formula, no errors on the page |
| clm-zatqhs3w | **fits**, four sharp links: three shifts by half a power of ten; two Cassini limits in the ratio 4 that their couplings demand |
| clm-vfgqq3y5 | **fits**: "half must leave" follows from r = 0; the lower bound stays below the upper one |

No misfit. The rule works: three pages with a sharp link were needed; three have one without counting the repetition. **But zero of four still allows misfits on up to 53 percent of such pages** (95 percent limit).

**Beside the rule:** clm-zatqhs3w calls its Cassini limit "one-sided 95%". With the published 2.1 ± 2.3 it belongs to 1.96 errors, one-sided 97.5 percent: a wrong label on the safe side. It does not count, since it needs a number from outside the page.

## The plan

1. **Two changes to the rule, made after the trial:** a repeated number alone no longer makes a page testable; an unnamed test or side is listed as "word missing", not as a misfit.
2. **Pages:** the 17 other core pages of [the draw](draw.txt), then [40 pages that are not core](draw_more.txt), drawn with seed 36 from 334. Trial pages are counted apart. Lists and rule are pushed before the reading.
3. **Control:** the lead changes one number on each of 8 further pages, in copies outside the repository: doubled, halved or two digits swapped, only on sharp links.
4. **Reader A** (Sonnet) lists all links and calculates them. **Reader B** (fresh) does the same without seeing A. Neither opens records.
5. **Main worker** tries to clear each misfit; the critic attacks what is left. Then the record is opened, for the cause.
6. **Report:** testable pages, sharp links, misfits, words missing, planted faults found, false alarms. With a zero, always its limit: about 6 percent if 45 pages are testable.

**Stop** if fewer than 6 of 8 planted faults are found (then no result), or if fewer than 8 of the 17 core pages are testable (then report the core only). No third step after the 57 pages.

## Not checked

Nobody repeated my numbers. The Cassini value came from memory, then was seen in the record; its paper was not opened. Two look-ups, both search summaries.

## For the owner

We want to check our pages like a shop bill: do the numbers on one page fit each other? If a page says "15 of 88, that is 17 percent", we can simply calculate it.

I tried five pages, drawn by chance. On four we could calculate, and no number was wrong. One page lacks a small word. Another has a slightly wrong label, on the safe side.

Four good pages prove little. So I propose 57 more pages, two readers who do not see each other's work, and eight hidden mistakes to test the readers.

If all fits, that is good news, but no proof that the numbers are true. If something does not fit, anybody can check the mistake.
