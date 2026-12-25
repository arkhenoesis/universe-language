# S-0017: the sieve

Main worker (anthropic/claude-opus-5-6), 25 December 2026. Numbers: `sieve_calc.py`, `blinding_power.py`; invented data only.

## The ten

| | Statement (who reads it how) | Died |
| --- | --- | --- |
| 1 | Sport: in the 200 m the wind gauge stands at the straight. A reading of 0.0 (officials: "no help") can hide a side wind that pushes on the bend. | **Search.** Effect large: side wind of 3 m/s gives 0.09 s gain or 0.15 s loss. In print: Mureika 2001. |
| 2 | Medicine: blinding index 0 in the placebo arm (trial authors: "this arm stayed blind") cannot tell blindness from discovery that is covered by a leaning to say "drug". | **Survives, weakly.** |
| 3 | Medical statistics: the consistency test of network meta-analysis (reviewers: "no sign of trouble") cannot see an error shared by all placebo trials. | **Search.** Exact and of any size: +0.3 in every placebo trial leaves the test at 6.31. This exact form was not found, but "no inconsistency is no proof" is a standard warning. |
| 4 | Population: a normal sex ratio at birth (statistical offices: "no selection") hides families that choose a girl after boys and a boy after girls. | **Search.** That balancing leaves the ratio alone is in print. If 1 percent of third births are chosen: 10 per 1000 between family types. |
| 5 | Sport: toss winners in cricket win half their games (fans: "the toss does not matter"), because captains choose wrongly as often as rightly. | **Search.** Core in print: Bhaskar 2009, poor choices after the toss. |
| 6 | Ecology: community temperature index unchanged ("no response to warming"); losses of cold and warm species cancel. | **Thinking.** Net change against turnover; known. |
| 7 | Climate: carbon budget imbalance near zero ("budget understood"); errors cancel. | **Thinking.** Compensating errors; known warning. |
| 8 | Engineering: equal cell voltages in an iron phosphate battery ("balanced"); the flat curve hides unequal charge. | **Thinking.** Known to every battery engineer. |
| 9 | Economics: small "errors and omissions" in the balance of payments ("little hidden capital flight"); matched false entries leave none. | **Thinking.** Double-entry warning. |
| 10 | Rehabilitation: both legs equally strong after a knee operation ("recovered"); both may be weak. | **Thinking.** Known warning. |

"Thinking": from memory.

## The survivor: number 2

**Statement.** Patients guess "drug" or "placebo". The Bang index of the placebo arm is right guesses minus wrong guesses, as a share. Let a share *u* of this arm have found out, and let the others say "drug" with chance *p*. The index is zero exactly if *u* = 1 - 1/(2*p*). So zero fits *u* = 0 (*p* = 50 percent), 23 percent (*p* = 65) and at most 50 percent (*p* = 100).

**Use.** The paper PMC3044082 sorts 63 trials into nine patterns; 15 (24 percent) are "drug arm unblinded, placebo arm random". In invented trials with 150 patients per arm, a fifth found out in *both* arms and *p* = 65 percent, 98 percent get this label. A back-pain review gives means of 0.26 and 0.01. If both arms found out equally, that is 13.5 percent, with *p* only 57 percent.

**How to make it speak.** Ask twice: early, before any effect, and at the end. If the share saying "drug" falls in the placebo arm, that arm learned something.

**Public data, not opened.** Printed tables of guesses per arm at two times, in trial papers and results at ClinicalTrials.gov. How many exist we do not know: the weakest point.

**What would prove us wrong.** In placebo arms with an index near zero, the share saying "drug" does not fall between early and late (upper limit below 5 points).

**Power, 60 patients per arm.** Discovery 5 to 15 percent, leaning drifting by 5 points: 8 trials 0.48, 15 trials 0.74, 30 trials 0.95. No discovery: 0.05.

**Strongest reasons against.**
1. Separating "knows" from "leans" is textbook in psychology (signal detection).
2. The cure is half in print: the sum of both indices, and since 2024 the plain difference between arms.
3. A falling share may be disappointment ("I am not better"), not discovery of side effects.

**Cheapest next step that could kill it.** Read in full Bang 2016 on random guess and wishful thinking, and Arandjelović 2012. If either says that zero can be a sum of both, it is dead. Then count, without reading values, the trials that asked twice. Fewer than 15: stop.

## Searches: 14 requests

- Ten searches, read as **search summary**: wind; blinding (four); network consistency (two); cricket (two); sex ratio.
- arXiv 1806.04408: **parts**; it treats another question.
- PMC3044082 and PMC12547027: **parts**, through a tool that answers questions about a page. By its answers neither states our sentence. One more request gave only a redirect.

We did not find the statement there: a thin basis.

## For the owner

In drug trials patients are asked: "Did you get the drug or the placebo?" If the placebo group guesses half right, half wrong, doctors say: "They did not know."

But two things can cancel: some patients found out. Others like to believe they got the drug. Together it looks like tossing a coin. If 65 of 100 unknowing patients say "drug", then 23 of 100 can have found out, and the number still shows zero.

A way to see it: ask early and again at the end.

This is the only survivor of ten, and it is not strong. The idea is old in psychology. We do not know whether enough trials asked twice. My advice: one small step, two papers and a count. If that fails, drop it.
