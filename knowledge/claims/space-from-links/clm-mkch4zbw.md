---
id: "clm-mkch4zbw"
theme: "space-from-links"
type: "simulation"
result: "undecided"
line: "founding"
legacy: "U-0095-R03"
status_then: "empirical"
evidence_public: true
since: "2026-12-21"
assumes: []
depends: ["clm-fgapbphr"]
related: ["clm-97taffqz", "clm-x67hxsyh"]
corrects: []
answers: []
same_as: []
contradicts: []
core: false
clear: false
work: [{"part": "all", "model": "anthropic/claude-opus-5-5", "effort": "unknown", "tool": "unknown"}]
work_is: "inferred"
kinds: ["anthropic"]
source: {"path": "research/U-0095/record.md", "sha256": "f422e64313979035529428d60e47f38d48eb6e20fa7aafde8b0de6c960f35fa9"}
search: "conditioning spectral Jacobian smallest singular value counting threshold ill-conditioned identifiability D12 ring control global branch near-isospectral 2x3 grid K8"
---

# Preregistered conditioning test: σ⁺ collapses at the counting threshold; distant branches above it

## Statement

Preregistered test on D12's ring control: R = sigma+ L_orb / sqrt(C) = 1.90 at n = 8 (inconclusive), with the smallest non-orbit singular value of the spectral Jacobian sigma+ = 2.6e-4 where non-orbit parameters (253) nearly equal eigenvalues (256); at n = 9, 10 sigma+ is about 8e-3 and R about 13, so the near-isospectral alternatives are distant branches (no preregistered weight). Post hoc scan: the 2x3 grid at count ratio 1 has sigma+ = 8.5e-4 against 1.5e-2 to 2.6e-2 for rings and grids below the threshold. Exact local uniqueness begins exactly where conditioning is worst.

## Scope

One ring draw per n and one draw per geometric class; linearization heuristic; L_orb a lower bound; threshold law a conjecture from two cases.

## Behind it

Record [U-0095, U-0095-R03](https://github.com/A-R-K-H-E/origins/blob/6d27725c751e2a31547e59e2c26be8edc2fa1fec/research/U-0095/record.md) of the founding line. [Grade, state and checks](../../catalogue/space-from-links.md)
