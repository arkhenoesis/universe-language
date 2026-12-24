---
id: "clm-fyk3tgve"
theme: "method"
type: "simulation"
result: "negative"
line: "founding"
legacy: "U-0089-R03"
status_then: "conditional"
evidence_public: true
since: "2026-12-20"
assumes: ["asm-9qhmgs25"]
depends: ["clm-9bmcfgw9"]
related: []
corrects: []
answers: []
same_as: []
contradicts: []
core: false
clear: true
work: [{"part": "all", "model": "anthropic/claude-opus-5-5", "effort": "unknown", "tool": "unknown"}]
work_is: "inferred"
kinds: ["anthropic"]
source: {"path": "research/U-0089/record.md", "sha256": "04a1a8d404a48a2f0ef310ea89e5fdd06eed58ce8d3de1fa8f5543fc8411dab9"}
search: "look-elsewhere effect free wall position overfitting calibrated test null distribution power wall preferred by chance"
---

# A free wall position fits noise well enough to beat a true gradient (post hoc calibration)

## Statement

Post hoc: with a free wall position (about 290 scanned), the wall beats a true gradient in 74.7% of King-like samples (median chi-square gain 2.35 against a noise-free cost of 5.1). Calibrated against the gradient-true null (3000 seeds), D = chi2(gradient) - chi2(wall) must exceed 8.35, 12.04 and 15.20 for 95%, 99% and 99.87%; a true wall at the same detection level passes them with power 0.38, 0.15 and 0.05. Any reported wall preference needs such a calibration.

## Scope

Post hoc simulation; 300 absorbers; King-like detection level; about 290 scanned wall positions; fixed axis.

## Behind it

Record [U-0089, U-0089-R03](https://github.com/A-R-K-H-E/origins/blob/6d27725c751e2a31547e59e2c26be8edc2fa1fec/research/U-0089/record.md) of the founding line. [Grade, state and checks](../../catalogue/method.md)
