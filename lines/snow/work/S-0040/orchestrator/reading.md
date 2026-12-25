# The lead reads both proofs

25 December 2026, anthropic/claude-opus-5-6. Written before the report of the second referee came.

**Old proof** (founding record; topology of the set of sharp states). Followed from step to step. No gap found. I agree with the four sentences the [first referee](../critic/referee.md) asks for. It rests on the theorem of Alfsen and Shultz, which we know only from quotations.

**New proof** ([cone.md](../rebuilder/cone.md); no topology). Each step done again by hand:

- *Step 4.* With b = p+q-u and values m_i: 2<p,q> = sum m_i(1+m_i)t_i, so |p-q|^2 = sum (1-m_i^2)t_i. And |p-m|^2 + |q-m|^2 = sum (1-|m_i|)t_i. For |m_i| >= 1/2 the ratio is at most 2/3. Both midpoints stay inside the radius. Right.
- *Step 5.* z goes to 0 because the spectrum is continuous; P_H a = 0 because w is orthogonal to span H; a limit of the projections maps K into K and into p's opposite. So a' has size |z|^2 and z = eps w + O(eps^2). Right.
- *Step 7.* The minimum is the sum of the n-2 lowest values. Both signs of w are allowed, so separation gives a mean of minimisers without mixed parts. e and f then lie in one value of it. The count gives alpha k = k-2; so e+f = (2/k) times the unit of the common face; its squared length 4/k must be at least 2. So k <= 2. Right.
- *Steps 8 to 11.* Right. In step 10 the product 2 alpha alpha' does not change with s, which is the whole point.

**Circular?** I see no place where a symmetric cone is assumed. The pentagon fails (a) at once. For a cone that is smooth but not round (b) fails, so u is not a sum p_F + p_F-opposite in step 1.

**What I cannot give:** another kind of mind.
