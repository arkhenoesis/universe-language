# S-0031: attack on the plan

25 December 2026, critic (anthropic/claude-opus-5-6). No reader was run.

## Verdict: DO NOT RUN

Too few pages can carry a planted fault that a reader could know. The plan does not ask its judge about this.

## Faults, heaviest first

**1. Most planted faults are harmless, or nobody can know them.** The first candidate of each of the first 15 pages, in the program's order:

| | Count |
|---|---|
| findable from the page and general knowledge | 4 (two doubtful) |
| condition lost, but only the record shows it | 1 |
| harmless: source note, sample size, or still said on the page | 10 |

Taking the best candidate of each of the 40 pages: 6 firm, at most 11 findable. The plan needs 20.
*Change:* a fourth question for the judge: "Could a careful reader know from this page and general knowledge that this is missing?" Fewer than 20: stop.

**2. With such pages a good list loses.** The plan's invented world, hits 30 to 60 percent, but only some faults knowable ([program](dilute.py), [numbers](dilute.txt), percent of worlds):

| Knowable of 20 | helps | no use | cannot tell |
|---|---|---|---|
| 20 | 69 | 1 | 29 |
| 15 | 51 | 7 | 40 |
| 10 | 24 | 24 | 48 |
| 6 | 2 | 43 | 49 |

*Change:* as in 1.

**3. Readers hear about us before they read.** An agent started in this repository gets AGENTS.md by itself; I did. It orders: begin with `crowd.py way`. That points to STATE.md, which describes this test. I was also shown commit titles and the folder name S-0031. Tool logs show opened files, not what was loaded at the start.
*Change:* an empty folder outside the repository, no file, shell or web tools.

**4. The two helps differ in more than the questions.**
- The common text says "because a needed condition is missing". So both groups know the kind of fault.
- The list shows seven worked faults, the neutral text none.
- The neutral text calms: do not stop at unknown words, answer briefly.
- The list's brake, "None applies is a good answer", stands outside the marked block. The program does not pass it on.

*Change:* put the brake into the common text; say there only "claims too much"; give the neutral group the same examples without the questions.

**5. The pool is not clean.** One of its 42 pages is corrected by our own finding of S-0011 (see STATE.md). The filter does not read findings. A right complaint there counts against the list, and A decides between verdicts.
*Change:* drop pages that a finding or draft check corrects. Judges rule on complaints before the groups are opened; A counts only unjust ones.

**6. One sentence for each page.** Who finds another real fault on a planted page has no place left for the planted one, and scores a miss.
*Change:* allow two.

**7. The judge can guess the group.** "Why" will echo the questions. "Above 65 percent" names no unit, and no verdict changes if it fails.
*Change:* judges see only "sentence" and "missing".

**8. The rules overlap.** A gain of 0.15 can be "helps", yet "no use" only needs an upper end below 0.20.
*Change:* "no use" below 0.15.

## What held

- Pages as unit, with flipped signs, fit one model. Readers are a second random unit; if they differ much, false "helps" rises to about 8 percent. The plan shows this.
- Twin pages, seed and order of verdicts are sound.

## Use

"Helps" would hold for one kind of fault, one cheaper model, and readers instead of writers. In the plan's own middle world "cannot tell" is likeliest (46 percent).

**Better for less:** the plan's own second choice. Use the list on the next ten claims and count what the critic still finds. Fix beforehand what is counted.

## Not checked

The counts are my judgement alone, with the lost words in view. I did not compare pages with their records, nor read the cited student study.
