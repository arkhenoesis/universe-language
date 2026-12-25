---
title: "Many point contacts anywhere on an uneven sheet without holes obey one law that is stronger than the law for each four of them"
type: "argument"
result: "positive"
ready: false
assumes: []
depends: []
corrects: []
answers: []
evidence: ["work/S-0009/proof.md", "work/S-0009/record.md", "work/S-0006/theorem.md", "work/S-0009/critic/attackK.md", "work/S-0009/critic/critique_proof.md", "work/S-0009/critic/critique_sources.md", "work/S-0009/critic/critique_digger_K.md", "work/S-0009/critic/identity3.py", "work/S-0009/critic/identity3.out", "work/S-0009/orchestrator/grow.py", "work/S-0009/orchestrator/beyond_quartets.py", "work/S-0009/orchestrator/beyond_quartets.txt", "work/S-0009/orchestrator/beyond_quartets_near.txt", "work/S-0009/orchestrator/ring_of_five.py", "work/S-0009/orchestrator/ring_of_five.txt", "work/S-0009/creative/inner_uneven.md", "work/S-0009/orchestrator/inner_contacts.md", "work/S-0009/critic/critique_inner_uneven.md", "work/S-0009/critic/check_inner_uneven.py", "work/S-0009/critic/check_inner_uneven.out", "work/S-0009/rebuilder/rebuild.md", "work/S-0009/rebuilder/control4.py", "work/S-0009/rebuilder/control4_exact.txt", "work/S-0009/digger/prior_art_K.md", "work/S-0009/digger/sources_A_B.md"]
plan: null
work: [{"part": "conjecture, proof", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "aimed test, writing", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "critics, repairs of the proof, example of five resistors", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "blind rebuild", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "search of the literature", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}]
---

## Statement

Let a flat sheet without holes have a sheet conductance of at least m > 0 at every spot (up to zero area), the same in all directions, bounded, also with jumps. Put n >= 2 small contacts at different points, on the rim or inside, and let d_ij be the resistance between contacts i and j. Form the table with entries exp(pi m d_ij) and 0 on the diagonal. In the limit of point contacts it has exactly one positive eigenvalue (the others are negative or 0), for every n, every such sheet and every position of the contacts. For four contacts on the rim this is the bound v >= m of van der Pauw's value. For five and more it is stronger than this bound for all quartets together (there are sheets whose quartets all pass for m = 1 and whose five-contact table does not). Proved by hand; not yet read by an outside expert.

## Scope

Point contacts, steady current, no magnetic field, one thin layer. For true points d_ij is infinite, but the infinite part belongs to each contact alone and does not change the signs of the eigenvalues. The law is one-sided. It is sufficient, not necessary: a poor spot inside can stay unseen, so a table that obeys the law does not prove a good sheet. A table that breaks it by more than the reading errors shows that at least one condition fails: some spot is below m, or there is a hole, or the sheet is not one thin layer, or there is a magnetic field, or a contact is not an ideal one. Reading errors matter: near the border small ones are enough to break the table. Ideal contacts may also be wide, if they do not touch: they count as metal in the sheet. Contacts inside make the law a weaker test: an even sheet lies on the border only through four or more contacts on the rim. Not covered: holes, a magnetic field, and conductance that depends on direction (checked for rim contacts only). A lead resistance that is the same in every reading drops out.

## Why

1. After smoothing, let the sheet grow from a small even piece inside to its full size, along the lines of a current from the inside to the whole rim. The first piece is a small disc, or, if there are contacts inside, a thin strip around all of them. They then stay fixed while the rim moves outwards.
2. For an even piece of conductance above 1 the law is seen directly: from Fourier coefficients for the rim, and from hyperbolic distances for contacts anywhere.
3. Follow the least value of the form that must not become negative. An exact formula gives its rate of change: the least value itself, plus a sum of the same form taken at new weights, plus a term proportional to the least value. The form at any weights is not below the least value times their size. So a negative least value can fall at most at a rate proportional to itself. It starts at 0 or above, so it never gets below 0.
4. In this proof the least value exists only if the conductance is above 1 on each growing rim. There the table behaves like distance to the power 2/conductance, and this power must stay below 2.
5. Jumps and conductance exactly 1 follow by a limit that is proved in our finding on four contacts.

Wrong if: one such sheet has a table with two positive eigenvalues. A test found such tables in sheets with a poor middle; in 72 of them, from 2 of 12 sheets, every four contacts looked good. The same test found none in 1200 tables on 12 good sheets. A second run nearer to the border found none in 1200 tables either, but its control did not reach the part that is new here. With contacts inside, by another method: none in 1468 tables on 12 good sheets, 113 in 718 on poor ones. A blind rebuild from the statement for rim contacts alone, with its own programs: none in 1500 good sheets (54 unresolved), 224 in 335 partly poor ones, 4 of them with every four contacts good.

## Known before

The two sides of the comparison are studied since 2025 as Lorentzian polynomials and triangular hyperfields (Baker, Huh, Kummer, Lorscheid, arXiv:2508.02907, not read, and arXiv:2607.15375, read in part). With their theorems the four-contact law gives a weaker form: for five contacts from conductance 1.262 m on. For trees, exp of the distance is known to have this property (appendix of arXiv:2607.15375; the root is Burger, Iozzi, Monod, arXiv:math/0404530). In about 25 searches on 25 December 2026 we found nobody who links a bound on the conductance with such a table. Of the papers near the four-contact law only the abstracts were read, so "new" is not claimed.

## Against it

The gain over quartets can be small. In a ring of five resistors (0.3, 0.3, 30, 30, 0.3), read as a sheet, quartets prove a spot of at most 1.036 and this law one of at most 0.951, while the true worst spot of such a sheet is near 0. The proof was written and read by the same model in different roles, not by an outside expert. It uses standard facts on operators on a circle.
