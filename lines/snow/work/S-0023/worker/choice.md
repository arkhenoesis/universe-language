# S-0023: choice of the main worker

25 December 2026, anthropic/claude-opus-5-6. Invented data only; a toy with Saturn, ranges from the Earth, six start values free. Orbits, noise and dates from memory.

## Candidates

| | Statement | Who cares | Where it died |
| --- | --- | --- | --- |
| a1 | A far planet hides in the fitted mass of the belt beyond Neptune | planet hunters | Calculation ([silent](silent.txt)): up to 40 degrees from the ecliptic, a planet that leaves 3 sigma moves the belt mass by at most 0.003 Earth masses. Only near the pole it hides: its pull is a belt with opposite sign. Partly in print (Gomes and others 2023) |
| a2 | A new force hides in straight lines of isotope shifts | atomic physics | Thinking: as I remember, that field already counts the fitted shapes. Not searched |
| b | Cassini's whole pass changes the shares in clm-pcztkm8w and clm-da46chmv | only we | Lives, small ([one_term](one_term.txt)): two terms leave 0.02 to 0.07 at 1 au, or 0.04 to 0.21 with 12 orbit terms; the page says 0.177. |
| c | clm-5mchabqp bounds one light-only term "for every range" | only we | Lives as a repair: at a range of one Sun radius the page's response is 0.385, the whole pass gives 0.00 to 0.28. From 0.3 au on it holds within 2 percent |
| **d** | **A belt weighed with a lopsided list of bodies comes out too light** | makers of planet tables | **alive** |

## Choice: d

One team printed two belt masses, in Earth masses: 0.061 ± 0.001 (INPOP19a) and 0.0259 ± 0.0007 (INPOP21a, 500 single bodies). They lie 29 joint errors apart. By a search summary, the team names two causes: another way to describe the bodies, and other orbits.

**Statement to test:** if the 500 bodies are lopsided in longitude (two-fold part about 0.1) and the real belt is smooth, the fit must shrink their total, because their extra pull is not in the ranges. This alone can turn 0.06 into about 0.025.

**Toy** ([lumps](lumps.txt)): smooth belt of 0.060. The formal error, 0.0015, came out near the printed one without tuning.

| Two-fold part of the list | Fitted total, median (5 to 95 percent) |
| --- | --- |
| 0.04 (chance alone, 500 equal bodies) | 0.051 (0.025 to 0.064) |
| 0.06 | 0.041 (0.015 to 0.062) |
| 0.11 | 0.023 (0.005 to 0.051) |

Lists can be lopsided because telescopes search some parts of the sky more. The real belt seems smooth (Gomes: swings of about 0.001).

**Serious rival:** the ring had the wrong shape and the newer number is better, or other changes did it.

**What would prove us wrong; both can win.** Take the 500 bodies, or many draws by the team's rule. The toy then predicts the ratio of the two masses without range data. Printed: 0.42. A predicted ratio above 0.8 refutes us. A very wide spread says nothing.

**Data (not opened):** public list of small-body orbits; printed masses and scatter of Saturn's ranges.

**Strongest reason against:** lists that shrink the mass this far fit badly. In the toy mostly 22 or more sigma are left, and Saturn's scatter doubles. The team would have seen that, unless other free numbers swallow it. Also, the team already says that the description matters; we could add only which part.

**Cheapest killing step:** read the INPOP21a report. Do the 500 have equal masses, and how were they chosen? Did Saturn's scatter grow? Is lopsidedness already named? "No growth" or "already named" closes it. The server gave an error (502), not a refusal.

**Verdict:** good enough for the gate, not for a plan. If the report cannot be read, stop, and do b and c as a small repair.

## Look-ups (10)

- Search summaries (4): belt and planet; Gomes 2023; INPOP19a (also the source of both INPOP masses); Fienga 2020.
- Parts: Gomes, arXiv 2212.09594. Abstract: Pitjeva and Pitjev, arXiv 1810.09771 (0.0197 ± 0.0030).
- Not read: INPOP21a (error 502); Fienga 2020, Rome server (refused, 403, left alone); two wrong addresses.

**The exact sentence of d was not searched;** the look-ups were used up. Our own claims: nothing found.

## For the owner

Beyond Neptune lies a belt of small icy bodies. Nobody can put it on a scale. Its weight is worked out from tiny pulls on Saturn.

One team gave two weights. The second is less than half of the first. Both came with a very small error.

We ask why. For the second weight the team used 500 single bodies. If those stand more on some sides than on others, the calculation may make them too light.

In our toy with invented numbers this can happen. But such a list would also fit Saturn badly, and the team should have noticed. So the idea may die soon.

First we read the team's report. Nothing is shown yet.
