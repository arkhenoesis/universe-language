---
id: "clm-xvhazcxj"
theme: "method"
type: "simulation"
result: "negative"
line: "founding"
legacy: "U-0098-R01"
status_then: "negative"
evidence_public: true
since: "2026-12-21"
assumes: []
depends: []
related: ["clm-j3z4tnf2"]
corrects: []
answers: []
same_as: []
contradicts: []
core: false
clear: false
work: [{"part": "all", "model": "anthropic/claude-opus-5-5", "effort": "unknown", "tool": "unknown"}]
work_is: "inferred"
kinds: ["anthropic"]
source: {"path": "research/U-0098/record.md", "sha256": "fa6e3f36050ced1c86394c382c8a49d6298b00f6a613733934569e7f13c40e86"}
search: "optimizer gate C-0129 glassy landscape inverse spectral problem local minima basin hopping Levenberg-Marquardt ring grid 2-local spectrum fit control recovery D13 line B"
---

# The preregistered optimizer gate fails from n = 6; the landscape is glassy (negative)

## Statement

D13's preregistered protocol P* (least-squares multistart plus Metropolis basin hopping, up to 600 polishes) fails the control gate (Q_fit &lt; 0.01 spacings on exactly geometric 2-local controls) from n = 6: ring6 0.0082/0.0112 with C about 2e-7, ring7 0.13-0.14, ring8 0.26, 2x4 grid 0.20-0.21; it recovers ring5 and the 2x3 grid exactly. Pilots show a needle basin (LM recovers C 1e-30 from 3% perturbations of the true coefficients, never from 30%) and over 1,000 failed starts at ring6. [U-0094-R02](../../claims/space-from-links/clm-j3z4tnf2.md)'s stalls are local minima of a glassy landscape, not a precision floor.

## Scope

Ring and 2xc grid 2-local Pauli families, n &lt;= 8, two controls per family, fixed budgets; local methods only.

## Behind it

Record [U-0098, U-0098-R01](https://github.com/A-R-K-H-E/origins/blob/6d27725c751e2a31547e59e2c26be8edc2fa1fec/research/U-0098/record.md) of the founding line. [Grade, state and checks](../../catalogue/method.md)
