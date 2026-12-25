# Notes to the proof of K: simpler roads that were tried

Marks: [P] proved, [S] seen in numbers, [G] guessed or only by hand.

- **One resistor at a time fails.** [S] Join two rim points of the even sheet by one resistor (contacts on one side of it). Then L = (cosh(t-t') - 1) exp(-b (t-t')^2) up to factors, and the second eigenvalue becomes positive for every b tried (0.01 to 1): [one_resistor.py](scripts/one_resistor.py). Reason: the resistor is a handle outside the sheet, and the gap below it is a hole with conductance 0. So no proof that adds single resistors can work. Near the diagonal steps between neighbours are of order 1 at every fineness, so a finer net does not help by itself.
- **Spikes at contacts** change only factors. Harmless, and they do not help. [P]
- **An even collar at every stage** makes the order constant, but the sheet then changes inside, and the sign of the rate is lost. [G]
- **Thin layers** (T = constant plus sharp rings of extra conductance) give any T in the limit. Between the layers the order is constant. But at each layer P(x,x) jumps away from 0 and back, and this passage is as hard as varying order. [G]
- **Induction over the number of contacts:** the rate for n contacts needs the law for n + 1 contacts (the extra one at z). So it does not close from below. [P]
- **Contraction instead of a minimiser:** for the kernel -|x-y|^(2m) the growth rate is 2 (1/m - sigma)|xi| (by hand). A negative part of N of order m with k < m < 1 would shrink away. This again shows sigma > 1 as the condition, but needs the same local knowledge of P. [G]
- **What did become simpler:** the identity for all weights a, not only null ones. It removes the first touching, the strict sign and the exclusion of vanishing integrands (points 4 and 5 of the suggested plan). Varying order stays, but only in one standard lemma.
- **A picture:** near a rim point the curve X looks like a fractional Brownian path with Hurst exponent 1/sigma. Conductance >= 1 says: exponent <= 1, the largest that exists. [G as a picture; the exponent is from the proof]
