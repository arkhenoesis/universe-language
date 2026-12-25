# How far can real numbers go if the step leaks a little?

Lead, 25 December 2026, anthropic/claude-opus-5-6. The worker left this open.

> **Added after the critic:** the number 1.98 on the chips is calculated: the founding program squares the table of one step. For a real thing the same quantity is |b^2 - 1| with b between -1 and 1, so at most 1, with or without a leak. That is the right comparison. The bound below answers another question: how far a state can really move in two steps, if the second step knows nothing of the first. The leak of 0.0155 is a difference of chances (rms, few preparations), so eps = 0.031 here.

**Set-up.** A real two-level world: the states are the disk (x, z), z is the spared answer, both between -1 and 1. A step is an affine map of the disk into itself, x' = a x + b z + c. This holds also for steps with loss or with a hidden partner that is fresh each time. Let the step change z by at most eps for every state.

**Bound.** After two times the state has moved by at most sqrt((1 + h/2)^4 + (2 eps)^2), with h = sqrt(1 - (1 - eps)^2).

**Proof.** The sharp states z = 1 and z = -1 go to points with |z'| at least 1 - eps, so there |x'| is at most h. That is |c + b| and |c - b| at most h, so |b| + |c| is at most h. Twice gives x'' - x = (a^2 - 1) x + a (b z + c) + b z' + c. Since |a| is at most 1 (take x = 1 and x = -1 at z = 0), its size is at most 1 - a^2 + |a| h + h, and this is largest at |a| = h/2: 1 + h + h^2/4 = (1 + h/2)^2. The spared answer moves by at most eps each time. End.

**Numbers.** The program [limit_with_leak.py](limit_with_leak.py) searches for the farthest step; it gives values from below.

| eps | search | bound |
| ---: | ---: | ---: |
| 0 | 0.956 | 1.000 |
| 0.001 | 1.045 | 1.045 |
| 0.0155 | 1.183 | 1.183 |
| 0.031 | 1.260 | 1.264 |
| 0.1 | 1.472 | 1.497 |
| 0.3 | 1.782 | 1.937 |

To reach 1.98 with real numbers the leak would have to be at least 0.32.
