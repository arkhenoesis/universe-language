# S-0042: two claims by hand

25 December 2026, lead (anthropic/claude-opus-5-6). Written from the text of the two claim pages, without opening the old proofs. The more general claim is clm-n9n2s6rs; clm-8kajkv8d is its case N = 2, seen from the side of calibration.

**Setting.** Every complex system X gets one extra real two-level system, its branch. P+ and P- are the projectors on the two eigenvectors of Y; they are complex conjugates of each other, P+P- = 0. A complex state rho becomes (rho x P+ + rho* x P-)/2, which is real. A source that two stations share becomes S(rho) = (rho x P+P+ + rho* x P-P-)/2. An end measurement M becomes M x P+ + M* x P-.

**Central effect.** E'_b = 2^(N-1) (E_b x P+^N + E_b* x P-^N).

1. *Real:* the second term is the conjugate of the first.
2. *Valid:* the two terms live on orthogonal subspaces, so the norm of the sum over b is 2^(N-1) ||sum E_b||. With E'_b >= 0 this is at most 1 exactly if ||sum E_b|| <= 2^(1-N).
3. *Same numbers:* the N sources have 2^N branch patterns, each with weight 2^-N. Only "all +" and "all -" pass. They give 2^-N 2^(N-1) (p + p*) = p, since p is a real number. This holds for each b and each end result.
4. *Rejection too:* the ends alone give the same marginals as the complex model (each pattern gives p or p*). Marginal minus accepted parts is equal in both.
5. *Aligned:* after acceptance only "all +" and "all -" are left for the remote branches.
6. *Calibration, N = 2:* independent inputs give 2 (1/4)(p + p*) = p. So calibration with independent devices sees nothing. Inputs from one common device have patterns ++ and -- only, each 1/2: they give 2p. That is the signature.
7. *Distance:* after acceptance the mean of Y x Y on the two remote branches is +1. In every real separable state it is 0, because Y is imaginary and antisymmetric, so its mean in every real state of one side is 0. Y x Y has norm 1, so the trace distance is at least 1/2.

Both claims follow. Step 7 holds for remote parts of any size, since only the branches are used.
