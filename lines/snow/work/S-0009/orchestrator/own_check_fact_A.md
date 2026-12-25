# Own check of the short estimate for Fact A

25 December 2026, orchestrator (anthropic/claude-opus-5-6), by hand. Text: [critique_sources.md](../critic/critique_sources.md).

Let F_ss = Q F with Q = -d T d, and let B(s) be the finite factorisation, B' + B^2 = Q + S with S smoothing. Put y = F_s - B F. Then

    y' = F_ss - B'F - B F_s = Q F - B'F - B(y + B F) = -B y - S F.

So y obeys an equation of the first order that is damped (B is positive up to a bounded part) and driven by a smooth term. In the even core B is exact, so y starts at 0. So y is smooth, with bounds that are uniform in s, and (true rim map - B) = the map F -> y is smoothing. **Right.** Used as given: bounds for F itself, and the ordinary calculus of operators on the circle.
