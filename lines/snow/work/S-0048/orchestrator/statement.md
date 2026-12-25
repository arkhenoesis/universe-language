# S-0048: does the arrow show which way hidden heat flows? Written before the calculation

25 December 2026, lead (anthropic/claude-opus-5-6). Claim clm-ue63838s, a conjecture from three simulations.

**Model.** A visible thing q is 0 or 1. Hidden defects f_1 ... f_N are 0 or 1 each. If q and f_k differ, they swap at rate g_k. q also flips by its own bath: up at rate G p, down at rate G (1-p). Each f_k flips by an outside bath: up at rate R_k r_k, down at rate R_k (1-r_k). Time runs on without steps; reading is perfect.

**Arrow.** D = corr(stay in 1, next stay in 0) - corr(stay in 0, next stay in 1), in two forms: of the lengths, and of their logarithms (as on the page).

**Conjecture.** If all r_k = r: D > 0 when r < p (hidden bath colder: energy runs from the visible thing through the defects), D < 0 when r > p, D = 0 when r = p.

**How.** D is worked out exactly with matrices, no simulation. First one defect, then two and three, rates over four decades, 20,000 random cases each. A case counts against the conjecture if D has the wrong sign and |D| > 1e-7, and a second way of calculation agrees.

**The bet of the lead:** one defect: true 70 percent. Two or more: true 45 percent.
