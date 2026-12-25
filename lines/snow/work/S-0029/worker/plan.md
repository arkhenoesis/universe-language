# S-0029, plan: can counted ice judge the half-life of argon-39?

Main worker, anthropic/claude-opus-5-6, 25 December 2026. Not locked. Invented ice only: [feasible.py](feasible.py), [output](feasible.txt).

## 1. Question

Does argon-39 in ice with independently counted ages fit a half-life of 268 (± 8) years, of 302 (± 8 ± 6), or can it not tell? Or "neither".

## 2. Which tables may enter

A gatekeeper, who does not calculate, writes down before anybody sees an activity:

1. Age from counted layers or dated ash. Nothing tuned with argon.
2. Is it the age of the **ice** or of the **air**? Air is younger, by about 210 years at Summit. Not said: take the gap from a firn study of the site. None: out.
3. Five or more samples, two older than 600 years, each with its error.
4. Percent modern, or argon ages with the half-life used. Then activity = 0.5^(argon age / that half-life).
5. The modern reference: which air, which year, corrected for bombs or not.
6. Rejected samples are listed, with a reason other than "too much argon-39". Krypton-85 is a good one.

Only ages, relative errors and these answers go on. The program then gives the expected fit error. Above **0.50 of the gap** between the two rates: stop, "cannot tell".

**Flow models:** samples with modelled ages are left out if marked; if not marked, the table is out. **No table passes:** "no table can judge"; nothing is opened.

## 3. Calculation

ln(activity) = start − ln2 × age of the air / half-life. Only the half-life is asked for; the rest is roughly known:

| Unknown | Fixed choice | From |
| --- | --- | --- |
| Start | 90 ± 7 % of modern (100 ± 5 if already corrected) | bomb and nuclear part: "less than 15%" (Gu 2021), "roughly 20%" (arXiv 2512.18433) |
| Past air | ± 5 %, memory 400 years | our choice; models give up to 17 % in 2,500 years (Gu) |
| Count | ± 2 %, shared | Greenland layer counts |
| Age gap | ± 20 years, shared | our choice |

Errors follow from the counted age, never from the measured value. Samples with an expected error above 25 % are left out. If points scatter more than their errors, the fit error is raised.

One main analysis. Side analyses: (a) start free; (b) rejected samples put back.

## 4. Decision

Distance = (fitted rate − printed rate) / (both errors together).

- **"268":** at least 2 from 302, less than 2 from 268, and (a) lies nearer to 268.
- **"302":** the mirror image.
- **"Neither":** at least 2 from both. **Else, or if (b) lies nearer to the other value: "cannot tell".**

"268" means "of these two, this one": a true 250 is also called "268" in 67 % of worlds.

## 5. Rivals

Half-life read from eight invented samples, 100 to 1,000 years, error 7 %:

| Rival | 268 true | 302 true | Pushes to |
| --- | --- | --- | --- |
| none | 267 | 302 | - |
| 10 % of years missed | 243 | **274** | 268 |
| old air lower, 17 % per 1,000 years | 251 | **281** | 268 |
| start 80 % of modern | 260 | 292 | 268 |
| "too much argon" thrown out | - | **275** | 268 |
| 10 % too many years counted | **298** | 335 | 302 |
| old air higher, 17 % per 1,000 years | **287** | 326 | 302 |
| modern air leaked in, 3 % | **304** | 337 | 302 |
| age of ice taken for air, 200 years | 328 | 370 | beyond 302 |
| made in the ice, 0.5 % | 274 | 308 | 302, weakly |

Tuning with argon also pushes to 268. Argon-39 made in trapped argon is small: at most 1.2 % of modern at sea level. Dust and underground: not calculated.

**I fear the start most.** Older work may have used modern air, bomb argon included, as 100 %. If the true start is 80 %, such a fit reads a true 302 as 259, nearer to 268 in 92 % of worlds. With 90 %: 280, and 59 %. So "the old half-life fits" can be printed in good faith in a world of 302. Which reference the old authors used, I do not know.

Two faults can cancel and look fine.

## 6. Feasibility

Whole rule, 100 to 1,000 years; right / wrong / cannot tell, in percent:

| Samples | Error | 268 true | 302 true |
| --- | --- | --- | --- |
| 5 | 7 % | 29 / 1 / 70 | 35 / 1 / 64 |
| 8 | 3 % | 41 / 1 / 58 | 47 / 1 / 53 |
| 8 | 7 % | 36 / 1 / 63 | 42 / 1 / 58 |
| 8 | 15 % | 25 / 1 / 75 | 28 / 1 / 71 |
| 20 | 3 % | 52 / 0 / 47 | 56 / 0 / 43 |

Ages only to 500 years: right in 7 to 29 %. Wrong answers are rare **only while the rivals stay inside section 3**; outside it, up to 59 %.

The old air is the wall. With it known exactly, 12 samples at 3 % are right in 76 to 79 %, instead of 46 to 52 %.

S-0028 hoped for 3 to 7 standard errors with a known start. It left out the errors of the printed values.

## 7. Not blind, meaning, in print

- **Not blind:** the Greenland authors say the old half-life fits the known ages. Tibet's argon ages lie above the count; the Alpine authors find 302 closer to carbon-14.
- **It would mean:** ice prefers one value, under stated air and start. **Not:** a new half-life. That is a laboratory matter; ice is a faulty witness.
- **In print:** S-0028 found no test of 302 against counted ice in 18 look-ups.
- **Who cares:** people who date ice and water with argon-39.

## 8. Against it, and verdict

**Against:** the likely answer is "cannot tell", in about six of ten worlds with good data, more with poor data. A "268" would repeat what is printed, and the most feared rivals produce just that.

**Verdict: not worth it as a judge.** Close at the gate, tables unopened. Section 5 remains: agreement with 268 is weak evidence against 302 unless the start is known. Cheap next: a gatekeeper reads only which modern reference the 1980 paper used. Reopen if past air becomes much better known.

## Look-ups (six)

Semantic Scholar: refused (429). Layer counts, Gu 2021, age gap at Summit: search summaries. arXiv 1902.09072 and 2512.18433: abstracts, through a reading helper. No measured argon value in ice was seen.

## For the owner

Argon in old ice fades like a slow clock. Laboratories disagree how slowly: 268 or 302 years. Can ice with counted yearly layers decide?

We tried it with invented ice. Even with good data the answer is mostly "cannot tell". Nobody knows well enough how much of this argon was in the air long ago. And today's air holds extra argon from bomb tests. Whoever forgets that can find 268 although 302 is true.

So I advise: do not open the tables. One useful sentence stays: "The old number fits the ice" does not yet speak against the new one.
