---
id: "clm-8mjvjz5n"
theme: "why-quantum"
type: "argument"
result: "positive"
line: "founding"
legacy: "U-0065-R01"
status_then: "established"
evidence_public: true
since: "2026-12-20"
assumes: []
depends: ["clm-bjrrxt29", "clm-eymznxxk"]
related: ["clm-hhdag5qn"]
corrects: []
answers: []
same_as: []
contradicts: []
core: false
clear: true
work: [{"part": "all", "model": "anthropic/claude-opus-5-5", "effort": "unknown", "tool": "unknown"}]
work_is: "inferred"
kinds: ["anthropic"]
source: {"path": "research/U-0065/record.md", "sha256": "e99396a248e7131a78180218a2362bf9c8c9174f71b776aff800e999cec07481"}
search: "lossy sum of squares bound 7F 90 P_acc 18 Batle certificate loss-aware real quantum theory detection efficiency proof 0.7071 acceptance witness"
---

# For real quantum models with independent sources and lossy central measurements, 7F ≤ 90·P_acc + 18; complex data violate this exactly when η² > ½

## Statement

For real quantum models with independent sources (shared randomness allowed), any dimension, perfect +-1 measurements at A and C, and any central POVM with a failure outcome, Batle et al.'s score F on Bell outcomes satisfies 7F &lt;= 90 P_acc + 18, and also F &lt;= 6 sqrt6 P_acc + 5 (1 - P_acc). Proof: their sum-of-squares certificate at x = 3, t = 1/sqrt2 has b-independent remainder T with norm at most 3, cancelling for real separable states; bound it on failure events. Complex data (18 eta^2, eta^2) violate the first bound iff eta^2 > 1/2. It is tight at the R1 point (1/2, 9).

## Scope

Batle et al.'s 3-6-3 scenario; central-station loss only; own derivation on a published certificate, verified numerically; not independently reviewed.

## Behind it

Record [U-0065, U-0065-R01](https://github.com/A-R-K-H-E/origins/blob/6d27725c751e2a31547e59e2c26be8edc2fa1fec/research/U-0065/record.md) of the founding line. [Grade, state and checks](../../catalogue/why-quantum.md)
