# Defence of eleven pages

| Page | Link | Verdict | Why |
| --- | --- | --- | --- |
| 09 | printed | STANDS | 13.00 to 13.01; 17 needs f = 0.125 |
| 10 | none | OPEN | c_N is not defined; c_N ~ 1/f_N^2 gives fourfold |
| 12 | printed | STANDS | gives 2 beta - 1.5; needs -3, not -4 |
| 18 | implied | OPEN | misses by 0.000008; "independent" is not said |
| 22 | printed | STANDS | 0.26; at most 0.37 |
| 24 | printed | STANDS | 0.1447; the page's own values tend there |
| 28 | implied | OPEN | plain formula: 2,700 to 2,980; a wider claim could give 7,700 |
| 29 | printed | STANDS | 0.549, and it can be reached |
| 31 | printed | STANDS | 11; one letter per case |
| 37 | implied | STANDS | 4, not 2, for GR |
| 54 | printed | STANDS | 43 to 48 percent |

Program: `check.py`, output `check.out`. Inputs at the ends of their rounding intervals.

**09.** 1 + 1/f = 7, 1 + 3/f = 19, 1/f^2 = 36: none gives 17. "About 17" is 15.3 to 18.7. The title survives as a weaker statement; the sentence with f does not.

**10.** If c_N goes as 1/f_N^2, growth is exactly 4, and "4^N" agrees. If c_N = 1 + 2/f_N, growth is 1.84 to 1.95, but that formula is not on this page. So no misfit is shown. Missing words: how c_N follows from f_N.

**12.** The gap is 1/2 for every beta and gamma. With -4, eta is -1 in general relativity, against the page's meaning of eta. Only two meanings of gamma in one line would save it.

**18.** Outside formula: root of the sum of squares, sure for independent errors. Middle 0.0172, lowest 0.016508; the printed 0.016 reaches to 0.0165. A correlation of 0.14 (middle) or 0.001 (ends) gives the printed number; so does cutting off instead of rounding. Both numbers concern one survey, so a shared part is possible. Missing words: how the errors were joined.

**22.** x from 0.85 to 0.95 gives 0.37 to 0.14. One minus the factor is 0.74. The value 0.62 belongs to x = 0.70.

**24.** The page's formula gives 0.0589, 0.0884, 0.1353 for 3, 4, 12 axes, as printed, and 0.1445 for 100. In bits the limit is 0.209. Only the limit is wrong.

**28.** Outside formula: exp(half the chi-square difference), sure for two claims without free parts and with the same errors. The printed 7,700 needs a difference of 17.9, not 15.9. Other choices:

- The dipole's own uncertainty is counted in the errors. Then a further factor appears (root of the ratio of determinants). It must be 2.57 to 2.87, about 10 percent more variance per value. Possible.
- One Akaike penalty gives 7,708, but this is no Bayes factor, and the page names no free parameter.

Missing words: whether the dipole is taken as exact, and how the factor was made. A reader cannot know. The simplest reading does not fit.

**29.** In bits 0.79; twice the value 1.10; 0.75 needs m = 1.15. The three boxes fix the meaning of m: they have m = 2/3 and reach the bound, 0.231. Four equal boxes with rates 3, 1/3, 1/3, 1/3 have m = 1 and cost exactly 0.549.

**31.** Title and statement say ten. "One letter per case" forbids overlap.

**37.** Outside formula: bending seen at distance d from the Sun, (2GM/(c^2 d)) cot(chi/2), chi being the angle from the Sun. It is sure: summing the pull along the path gives the same, and near the Sun it becomes 4GM/(c^2 b). Its part along the scan is exactly 4 GM/(c^2 d) times the sum. The printed 2 comes from half the bending (Newton, gamma = 0), but the page says "For GR"; or from the unit 2GM/(c^2 d), but the page prints GM/c²d. The factor 2 sin(pΓ/2) comes later and cannot hold it. The page does not define d; I took the distance to the Sun. The correlation 0.910 fits and does not depend on this factor.

**54.** The page says "two parts", so the whole is 0.0128. A quarter needs a raw part near 0.0174. Shares of squares give 41 percent.
