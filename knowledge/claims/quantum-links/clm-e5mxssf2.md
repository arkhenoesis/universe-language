---
id: "clm-e5mxssf2"
theme: "quantum-links"
type: "argument"
result: "positive"
line: "founding"
legacy: "U-0071-R01"
status_then: "established"
evidence_public: true
since: "2026-12-20"
assumes: []
depends: ["clm-8mjvjz5n", "clm-eymznxxk"]
related: ["clm-a3wt5qz3", "clm-fhjewmha"]
corrects: []
answers: []
same_as: []
contradicts: []
core: false
clear: true
work: [{"part": "all", "model": "anthropic/claude-opus-5-5", "effort": "unknown", "tool": "unknown"}]
work_is: "inferred"
kinds: ["anthropic"]
source: {"path": "research/U-0071/record.md", "sha256": "1d3421102fc1469bb2cef5a93e3b8b3534aa908dd0810d8fb4892367e088c05b"}
search: "source dependence partial independence trace distance D_Sep D_J partial transpose lossy certificate 7F 90 P_acc Weilenmann Gisin Sekatski"
---

# For any real model, 7F ≤ 90·P_acc + 18 + 36·D_J(τ_AC), and F ≤ 6√6·P_acc + 5(1 − P_acc) + 10·D_J(τ_AC)

## Statement

For any real-QT model in Batle et al.'s 3-6-3 scenario (arbitrary joint state of A,P,Q,C; perfect +-1 real measurements at A and C; any lossy central POVM), 7F &lt;= 90 P_acc + 18 + 36 D_J(tau_AC) and F &lt;= 6 sqrt6 P_acc + 5(1 - P_acc) + 10 D_J(tau_AC), where D_J is the trace distance of the end-party marginal to real states invariant under partial transpose (D_J &lt;= D_Sep of WGS). Key lemma: the certificate remainder satisfies (sum_eta T_eta)^{T_A} = -sum_eta T_eta, so it vanishes on every T_A-invariant real state, not only separable ones; ||sum T|| &lt;= 18.

## Scope

Batle 3-6-3 scenario; central loss only; own derivation on [U-0065-R01](../../claims/why-quantum/clm-8mjvjz5n.md)'s published certificate; numerical checks of identities and of 120 random dependent models; not independently reviewed.

## Behind it

Record [U-0071, U-0071-R01](https://github.com/A-R-K-H-E/origins/blob/6d27725c751e2a31547e59e2c26be8edc2fa1fec/research/U-0071/record.md) of the founding line. [Grade, state and checks](../../catalogue/quantum-links.md)
