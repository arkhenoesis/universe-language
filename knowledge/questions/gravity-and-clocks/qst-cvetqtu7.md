---
id: "qst-cvetqtu7"
theme: "gravity-and-clocks"
status: "answered"
line: "founding"
legacy: "C-0055"
status_then: "solved"
since: "2026-12-19"
see: ["clm-vbre6y72"]
---

# Question

## Question

Which non-standard solar deflection modes, including U-0020's positive finite-range profiles, survive projection off each source's five astrometric parameters, the attitude and the basic-angle calibration in Gaia DR4 epoch astrometry?

## Last assessment

Answered negatively for the force shape. At fixed solar aspect any axisymmetric deflection is a cosine-harmonic basic-angle signal. DR4 fits harmonics 2–8 and holds the cos Ω term at zero, so the signal survives only through the conventions δC_{1,0} = 0 and a d⁻² distance law. Without them less than 10⁻³ survives (the p ≥ 9 floor).

## What is known

[U-0041-R01](../../claims/gravity-and-clocks/clm-vbre6y72.md) to R03 (absorb.py, both runs identical).

## What would decide or reopen it

Reopen if across-scan or field-gradient data carry ψ-shape information, or if an independent basic-angle calibration appears ([C-0056](../../questions/gravity-and-clocks/qst-h7u7u52m.md)).
