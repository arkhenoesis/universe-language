# S-0035: attack on the plan

25 December 2026, critic (anthropic/claude-opus-5-6). No records opened.

## Verdict: GO WITH CHANGES

Reading is cheap and the question can lose. But the rule is too open.

## 1. Ten pages (seed 351, [program](draw_ten.py))

By chance no core page.

| Sharp link | Pages |
|---|---|
| yes (2) | tw5zhaub (6.4 and 1.3 TeV: Planck mass, full and reduced); hf789bd9 (1.1 + 1.645 x 0.4 = 1.8) |
| only with a formula or number not printed (3) | 2bb69sah, vbre6y72, hmmwgm7j |
| no (5) | eehfpgrz, mjdq7u2u, 22grcasj, fxaxkwaj, 54b94a5h |

No misfit. Beside the rule: hf789bd9 says "no sign", but 1.1 +- 0.4 is 2.75 errors from zero. A word is missing.

So I also read all 17 core pages ([numbers](links.txt)).

- **Firmly sharp: 7** (ahgnp3jg, 5etcvs9c, 7r3kva29, gm7mcakq, bz62s7n6, bw79ry4v, 4zc8zrh9). All fit.
- **Depends on the reading: 6** (exavkdwc, j9hfj6gk, td5uzca5, rg3ge7rj, 93qktk6e, v5u7qxug).

So the reading of the rule decides the stop (8 of 17), not the pages.

**One candidate misfit: clm-93qktk6e.** Chi-square 12.5 against 28.4 gives a factor of about 2,840 (at most 2,980). The page prints 7,700. Harmless reading: errors of the dipole itself were included. The page does not say so.

**Expect 15 to 33 testable pages, not 45.** With zero misfits the limit is then 17 to 9 percent, not 6.

## 2. The rule: shortest repairs

1. **Formula not printed** (the main hole). Allow it if textbooks have it and the page names its quantities. Count "printed" and "implied" links apart. A misfit on an implied link is only a candidate.
2. **Confidence:** try one side and two sides. One fits: "fits in one reading".
3. **Sharp:** for a number with a large fixed part (28.30 MeV; 1 + 0.00023) double the difference, not the number.
4. **Rounding:** put all inputs at the ends of their intervals. The trial program mostly used middle values.
5. **"Of the order of":** a factor of 3 each way.
6. **Planck mass, natural units:** both usual readings allowed.

## 3. Planted faults

- "Doubled or halved on a sharp link" is easy by definition. Real faults can be smaller. Use four of factor 1.2 to 1.5 and four of 2 to 3, all outside rounding.
- List all sharp links on reserve pages; a seed picks link, number and size.
- Change the number everywhere it is repeated. Drop absurd results.
- Push a checksum of the fault list first. A hit must name the right link.
- Whose hits count? Report each reader alone; the stop rule applies to "at least one reader".
- 6 of 8 is weak: the 95 percent lower limit is 40 percent. Say this.
- **False alarm:** a misfit on an unchanged link that is cleared from the page alone. Count per reader. Whoever clears must not know which misfits are planted. So it cannot be the lead.
- Name files 01 to 65: claim names lead to the originals and show which pages are extra.
- Agents started here see AGENTS.md and commit titles by themselves. Start readers in the outside folder.

## 4. Worth

| Misfits | Sentence allowed |
|---|---|
| 0 | "On n testable pages no contradiction; up to 9 to 17 percent could have one. Not: the numbers are right." |
| 1 | "One page needs repair." No rate. |
| 5 | "5 of n; check the other pages too." |

Useful if something is found; weak as a rate.

## 5. A program instead?

[First](scan.py) and [second](scan2.py) pass over 879 pages: 92 pages have "a of b", only 3 with a percentage close by. At most 18 pages have a link the programs can test. Seven alarms, six false.

**One candidate, outside the 57: clm-qq447zj3.** 384 +- 139 and 358 +- 55 combine, weighted by errors, to 361.5 +- 51.1. The page prints 365 +- 51. The program caught it by luck, through another number. It is already corrected for another reason.

Programs cannot replace readers here.

## Not checked

Whether findings of lines correct any of the 57 pages (the filter reads claims only, as in S-0031). My sorting into sharp or not is one opinion. I must not be a reader now.
