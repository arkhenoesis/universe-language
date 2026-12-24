---
id: "qst-8wneahkf"
theme: "view-from-inside"
status: "open"
line: "founding"
legacy: "C-0131"
status_then: "open"
since: "2026-12-21"
see: ["clm-3bsauhgj", "clm-mkch4zbw"]
---

# Question

## Question

Is inverse-spectral conditioning always worst at the counting threshold where exact local uniqueness begins (non-orbit parameters about equal to the number of eigenvalues), and does approximate non-uniqueness of local presentations peak there? Seen in K8 (sigma+ 2.6e-4) and the 2x3 grid (8.5e-4) against about 1e-2 elsewhere.

## Last assessment

D13 adds held-out cases: the 2x3 grid at count ratio 1 is solved exactly from random starts despite [U-0095-R03](../../claims/space-from-links/clm-mkch4zbw.md)'s worst conditioning, and local search fails from ratio 0.86 down. So poor conditioning at the threshold does not block search; failure starts below it.

## What is known

[U-0098-R02](../../claims/method/clm-3bsauhgj.md). [U-0095-R03](../../claims/space-from-links/clm-mkch4zbw.md).

## What would decide or reopen it

As before, plus the [C-0133](../../questions/space-from-links/qst-jdfe44qs.md) families near ratio 1 with their smallest non-orbit singular values.
