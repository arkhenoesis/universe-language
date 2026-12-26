---
title: "Resistances between many rim contacts of any sheet obey one sign law"
stage: "searched"
kind: "short-note"
theme: "method"
claims: []
sources: ["snow: findings/many-contacts-on-a-sheet-obey-one-law", "snow: work/S-0009"]
potential: 2
novelty: 3
soundness: 3
readiness: 3
odds: 35
weeks: 5
waits_for: ["unread-works", "outside-reader", "text", "yes"]
overlaps: ["a-sheet-between-its-worst-and-best-spot"]
agreed: []
links: ["https://arxiv.org/abs/2607.15375", "https://arxiv.org/abs/2508.02907"]
judged: {"model": "anthropic/claude-opus-5-6", "date": "2026-12-26"}
---

# Resistances between many rim contacts of any sheet obey one sign law

## In short

Put n small contacts anywhere on a flat conducting sheet without holes. Let the sheet conduct at least m per square at every spot, however uneven it is. Write d for the resistance between two contacts and form the table with entries exp(π m d), zero on the diagonal. In the limit of point contacts this table has exactly one positive eigenvalue; all others are negative or zero. For four contacts on the rim this gives back the van der Pauw bound. For five and more it says more than all groups of four together: there are bad sheets that pass every test with four contacts and fail this one. The law works one way: a broken law proves a fault, a kept law does not prove a good sheet.

**Why this rank:** a neat law with a proof, but for few readers, and a neighbouring group is active.

## Why it matters

It joins a laboratory rule of 1958 to a young field of mathematics about tables with one positive eigenvalue (Lorentzian polynomials). It gives a test for unevenness that uses all contacts together.

## Who would read it

Mathematicians in discrete and complex analysis; a few people who map conductivity with many contacts. Journals: Computational Methods and Function Theory, Linear Algebra and its Applications, SIAM Journal on Applied Mathematics.

## What speaks against it

The strongest objection: *for even sheets with contacts on the rim it is the rule of cross ratios of points on a line, which every geometer knows.* The new part would be the uneven sheet and the link. In July 2026 a group put out work on such tables (arXiv:2607.15375). With their theorems a weaker form already follows (for five contacts from a conductance 1.262 times larger on); the full form may follow too. Near the border small reading errors break the table, so the practical use is not shown.

## Is it in print

**Day:** 26 December 2026, search made in the research line, not repeated here. **Words:** many contacts, van der Pauw, one positive eigenvalue, Lorentzian, electrical networks on a disc, cross ratio.

Nearest works: [arXiv:2607.15375](https://arxiv.org/abs/2607.15375) and [arXiv:2508.02907](https://arxiv.org/abs/2508.02907) on Lorentzian tables and their shapes (the first read in part, the second not); Miyoshi, Crowdy and Nelson 2021 (Comput. Methods Funct. Theory 21, 707) on multiply connected sheets; Ausserlechner 2022 on many contacts.

**Not read in full:** the paper of Ausserlechner and the older mathematics of circular planar networks (Curtis, Ingerman, Morrow).

## What is missing

1. **Could kill it:** look whether the full law is a corollary in arXiv:2607.15375 or in the theory of circular planar networks. 2 days.
2. Polish the hand proof (follow the least eigenvalue while the sheet grows) for outside readers. 1 week.
3. Show one worked case with reading errors: when does the five-contact test find a fault that four contacts miss? 3 days.
4. Text of six pages. 1 week.

The steps add up to about 3 weeks; the card says 5, rounded up, with some room for corrections.

## Where it comes from

Grew out of the four-contact bound in the research line when somebody asked about more contacts.
