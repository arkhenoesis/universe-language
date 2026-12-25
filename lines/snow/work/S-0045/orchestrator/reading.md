# The lead reads the short proof

25 December 2026, anthropic/claude-opus-5-6. Written before the referee's report. Every line of [short.md](../worker/short.md) done again by hand.

**Part A (no loss): right.** The four patterns give x1 + a or -x1 + b with a = |x2-x3|, b = |x2+x3|, a² + b² = 4, so u² + v² = 2. The vector G has length at most 1 because products of positive parts are not negative. The two scores then need sqrt(1+U+2k) + sqrt(2-U) and, with -k, the same. Why -k: x2x3 = ZW for the even and Z^-1 W for the odd setting; Z is a real rotation, so turning a trace over (transposition) changes Z^n into Z^-n and nothing else; and y1 = -x1. The squares add up to 6.

**Why it works, in one sentence:** what helps the even setting hurts the odd one by the same amount, because real numbers cannot tell a rotation from its reverse.

**Six settings:** each even and each odd setting differ by one swap, so each of the nine pairs has this form after renaming B's outcomes. Sum over nine pairs, divide by 3: 6 sqrt6.

**Part B (loss, one end with commuting observables): right.** The relative signs have product -1, so their sum is 1 or -3. With 3r² = 2 the identity in step 5 checks by expanding.

**Part C (loss, all models, weaker constant): right.** The key inequality ends in (v - sqrt(3/2))² >= 0; the factor in front is 32/3 in my count, not 8/3, which changes nothing. d = 0.744.

**Weaker than S-0044 in one point:** part C gives 6 sqrt6 P + 4.464 (1-P), the certificate 3.303.
