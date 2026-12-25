---
title: "In a magnetic field an uneven Hall resistance can make a sheet look better than its best spot, also after averaging over both field directions"
type: "argument"
result: "positive"
ready: false
assumes: []
depends: []
corrects: []
answers: []
evidence: ["work/S-0007/record.md", "work/S-0007/worker/hand_proofs.md", "work/S-0007/critic/critique.md", "work/S-0007/critic/attack7.py", "work/S-0007/critic/attack7.out", "work/S-0007/orchestrator/hall_check.py", "work/S-0007/orchestrator/hall_check.txt", "work/S-0007/orchestrator/hall_strip.py", "work/S-0007/orchestrator/hall_strip.txt", "work/S-0007/orchestrator/average_of_values.py", "work/S-0007/orchestrator/average_of_values.txt", "work/S-0007/critic/critique_conclusion.md", "work/S-0007/critic/density_only.py", "work/S-0007/critic/density_only.out", "work/S-0007/digger/prior_art_field.md"]
plan: null
work: [{"part": "conjecture that was broken", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "counterexample, search of the literature", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "hand proofs", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "critic", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "writing, repeats with an own solver", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}]
---

## Statement

Measure the two van der Pauw resistances of a flat sheet in a magnetic field with point contacts on the rim, average each over both field directions, and solve van der Pauw's equation for v. For every outline without holes, every four points on its rim, and every bound on |rho_xy|, however small, there is a sheet with rho_xx = 1 at every spot and an uneven Hall resistance rho_xy within this bound for which v > 1: it looks better than it is at any spot. For small rho_xy the excess is small, of second order. In a square with contacts in the corners and rho_xy = -4, +4, -4, +4 in the four corner squares of side 3/8 (0 elsewhere), v is about 2.1.

## Scope

Models with point contacts and sharp borders; no measurement. In the model only the Hall part varies. In a sheet with one sort of carriers this needs density and mobility that vary in opposite ways. If only the density varies, one pattern we tried passes the best spot only in strong fields (mobility times field about 7 or more). Swapping current and voltage leads is the same as reversing the field, so it does not help either. If one value is computed for each field direction and the two values are averaged, the square gives the same v. The standard measurement without a field is not touched. A sheet can also look worse than expected: in a long strip with rho_xy = +t and -t in its two halves, 0 < t < 1, 1/v passes 1 + t^2 if the strip is long enough for the given t, but only if the resistances are averaged before the equation is solved.

## Why

1. Computer: five programs, written separately but all by the same model, give v = 1.130 for corner squares with 1 in place of 4, three of them on three finer and finer grids (work/S-0007/orchestrator/hall_check.txt, work/S-0007/critic/attack7.out, work/S-0007/critic/density_only.out, work/S-0007/digger/prior_art_field.md). An even sheet gives 1.
2. By hand, for every quartet: put small half discs with rho_xy of signs + - + - at the four contacts. The first change of 1/v is of second order in rho_xy. After scaling it is a fixed 4 x 4 table of signs with eigenvalues 2, 2, 2, -2, and + - + - is the direction of -2 (work/S-0007/worker/hand_proofs.md, part A; closing lines in work/S-0007/critic/critique.md).

Wrong if: a solver with finer grids gave v <= 1 for the square. 900 random sheets had shown no failure; the bad patterns are few and were found with the lowest eigenvector of the second-order form.

## Known before

That van der Pauw's calculation is not valid in a field is said in a maker's manual (Lake Shore, 7500/9500 Series Hall System, appendix A; seen once, not found again). That swapping leads equals reversing the field: Sample and others 1987 (abstract read). In a few searches on 25 December 2026 we found no statement that averaging fails in this way, and no bound that it should obey. Two works are near. Hu, Parish and Rosenbaum (arXiv:0705.0393, read in part): uneven thick samples show a negative magnetoresistance from bent current paths, with the field along the current and readings averaged over both field directions; our field is at right angles to the sheet. Koon, Wang, Petersen and Hansen (J. Appl. Phys. 116, 133706, 2014, abstract only) give the sensitivity to local faults in a field, with a correction for strong ones; our effect may follow from them. We do not call it new.

## Against it

A practical person may say that nobody trusts this calculation in a field. True for careful people. But in the square all readings at one field agree with each other, so the usual checks are silent. What shows is a change with the field: the sheet seems to conduct better in a field than without.
