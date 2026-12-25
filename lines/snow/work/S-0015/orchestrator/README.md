# The lead's follow-up of the sheets outside

25 December 2026, lead (anthropic/claude-opus-5-6). The critic's own solver left one sheet outside by 2e-5 and did not follow it up.

- **That sheet ("worse spot", 15)** was outside because the strip was cut too short: with ends at 4 or more and a finer grid it is inside ([follow_sheet.txt](follow_sheet.txt)). All sheets outside on the coarse grid came inside on finer ones, but one.
- **"Thin bridge", 16 went the wrong way:** 1.8 percent inside for a short strip, 6.8 percent *outside* for the longest strip and the finest grid. Cause: rounding. One of its two resistances is 5e-10, found as a difference of numbers that are far larger. Solved with residuals in long double ([precise.py](precise.py), [output](precise.txt)), the value is inside by 0.0185 (in ln v) for every length of the strip. The unrefined value is off by 0.086, which gives back the 6.8 percent.

So: no violation. The lesson for any program that looks for one: strong contrast with contacts far apart makes one resistance tiny, and then a *finer* grid can be *worse*. Two ways to notice it: the two reciprocal ways to find a resistance must agree, and the result must not depend on where a long strip is cut.
