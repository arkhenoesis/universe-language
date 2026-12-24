---
id: "clm-wcxd5ffa"
theme: "why-quantum"
type: "simulation"
result: "negative"
line: "founding"
legacy: "U-0063-R01"
status_then: "negative"
evidence_public: true
since: "2026-12-20"
assumes: []
depends: ["clm-eymznxxk", "clm-up3w52xf"]
related: ["clm-n9n2s6rs"]
corrects: []
answers: []
same_as: []
contradicts: []
core: false
clear: false
work: [{"part": "all", "model": "anthropic/claude-opus-5-5", "effort": "unknown", "tool": "unknown"}]
work_is: "inferred"
kinds: ["anthropic"]
source: {"path": "research/U-0063/record.md", "sha256": "9dbbd47e3732335660d831117b8709e5c7329413d6d1de7fc37950e5fc29b6e1"}
search: "loss-adapted witness cutting plane convex hull real network set failure statistics seesaw nonconvex"
---

# A fit residual does not give a witness, and an L∞ cutting plane does not find one in 200 rounds even where one provably exists

## Statement

The residual of U-0061's best real fit at eta^2 = 0.6 is not a witness: a real seesaw reaches 0.792 against the complex value 0.705. A cutting plane (LP over 1080 boxed coefficients alternated with a dimension-4 real seesaw) did not converge in about 200 rounds at eta^2 = 0.6, 0.8165 or 1.0. LP margins fell to 1.61, 4.91 and 7.52, and after round 2 no proposed witness survived the seesaw, even at eta = 1 where Batle et al.'s witness proves separation.

## Scope

Batle et al.'s scenario with failures recorded; real local dimension 4; L-infinity box; about 200 rounds; single stopped run.

## Behind it

Record [U-0063, U-0063-R01](https://github.com/A-R-K-H-E/origins/blob/6d27725c751e2a31547e59e2c26be8edc2fa1fec/research/U-0063/record.md) of the founding line. [Grade, state and checks](../../catalogue/why-quantum.md)
