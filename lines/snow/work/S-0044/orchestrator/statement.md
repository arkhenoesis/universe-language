# S-0044: the conjecture to prove or to break, written before the work

25 December 2026, lead (anthropic/claude-opus-5-6). Claim clm-bjrrxt29 (used by 32) and the page that calls its sentence a conjecture.

**Setting (arXiv:2405.03013, "3-6-3").** Two independent sources: the first feeds A and B, the second B and C; shared classical randomness is allowed. A has settings x = 1,2,3 and C has z = 1,2,3, all with results +-1. B has six settings, the permutations h of {1,2,3}, each with four outcomes b = 0,1,2,3 **and a fifth outcome "failed"**. Score

F = sum over h, b, z of sgn(h) (-1)^(d_zb + d_0b) <A_h(z) B_bh C_z>,

where d is 1 if both indices are equal, else 0; failed events count 0. P is the mean over the six settings of the chance that B did not fail.

**Known.** All operators real, any dimension: F <= 6 sqrt 6 if B never fails (the paper). 7F <= 90 P + 18 (ours, proved twice). Reached: (P, F) = (1/2, 9) and (1, 6 sqrt 6), and by shared randomness the line between them.

**Conjecture.** For all real models with independent sources, in every dimension,

F <= 6 sqrt 6 P + (18 - 6 sqrt 6)(1 - P).

If true, the line between the two reached points is the exact limit for 1/2 <= P <= 1. So far computer searches never passed it.

**How it is checked.** One helper tries to prove it, one tries to break it by computer; neither knows of the other. The lead repeats the decisive step.

**What counts.** A real model above the line by more than 1e-6, checked by a second program: the conjecture falls, and the page must say so. A proof in every dimension: it becomes a theorem. Neither: the page stays as it is, and we write how far we came. **The bet of the lead:** true 65 percent; a proof found today 30 percent.
