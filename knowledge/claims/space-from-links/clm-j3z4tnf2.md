---
id: "clm-j3z4tnf2"
theme: "space-from-links"
type: "simulation"
result: "undecided"
line: "founding"
legacy: "U-0094-R02"
status_then: "negative"
evidence_public: true
since: "2026-12-21"
assumes: []
depends: ["clm-ynk5rw6z"]
related: []
corrects: []
answers: []
same_as: []
contradicts: []
core: false
clear: false
work: [{"part": "all", "model": "anthropic/claude-opus-5-5", "effort": "unknown", "tool": "unknown"}]
work_is: "inferred"
kinds: ["anthropic"]
source: {"path": "research/U-0094/record.md", "sha256": "2b071d7902e7177600805d365c49eaba96d6df4784ec628c8d89674bc8dee8d7"}
search: "optimizer floor local minima non-convex control ring target adequacy LMS replication limitation n-trend"
---

# At n = 9 and 10 the errors are an optimizer floor; the n-trend is uninformative (negative)

## Statement

At n = 9 and 10 GUE and exactly ring-local control targets stop at the same stationary cost C about 3e-7 (gradient about 2e-11; continuation makes no progress), and the optimizer fails the preregistered adequacy test at n = 10; the growth of the residual with n is an optimizer floor, not evidence that approximate locality degrades, and LMS's falling cost is neither reproduced nor refuted.

## Scope

L-BFGS-B with preregistered iteration caps and two restarts.

## Behind it

Record [U-0094, U-0094-R02](https://github.com/A-R-K-H-E/origins/blob/6d27725c751e2a31547e59e2c26be8edc2fa1fec/research/U-0094/record.md) of the founding line. [Grade, state and checks](../../catalogue/space-from-links.md)
