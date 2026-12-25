---
title: "The van der Pauw value of an uneven sheet without holes lies between its least and its largest local conductance"
type: "argument"
result: "positive"
ready: false
assumes: []
depends: []
corrects: []
answers: []
evidence: ["work/S-0015/package/note.md", "work/S-0015/package/try_to_break_it.py", "work/S-0015/package/try_to_break_it.txt", "work/S-0015/critic/critique_package.md", "work/S-0015/orchestrator/README.md", "work/S-0006/theorem.md", "work/S-0006/orchestrator/exact_line.py", "work/S-0006/orchestrator/exact_line.txt", "work/S-0006/critic/critique.md", "work/S-0006/critic/critique_v2.md", "work/S-0006/critic/attack6.py", "work/S-0006/critic/attack6.out", "work/S-0006/critic/lab_check.py", "work/S-0006/critic/lab_check.out", "work/S-0006/orchestrator/flagged_sheet.py", "work/S-0006/orchestrator/flagged_sheet.txt", "work/S-0006/rebuilder/rebuild.md", "work/S-0006/rebuilder/sheet.py", "work/S-0006/rebuilder/attack.py", "work/S-0007/creative/scripts/certificate.txt", "work/S-0007/creative/scripts/hall_break.txt", "work/S-0006/digger/prior_art_min_max.md", "work/S-0006/digger/prior_art_tools.md", "work/S-0032/critic/own_findings.md"]
plan: null
work: [{"part": "conjecture, first proof, attack by computer", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "second proof, writing, own check", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "critic, repairs for rough sheets and holes", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "search of the literature", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "blind rebuild by computer", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}]
---

## Statement

Let a flat sheet without holes have a scalar sheet conductance that varies from place to place, also with jumps, between two positive bounds m and M. Put four different point contacts 1, 2, 3, 4 on its rim, in this order. R_a: current through 1 and 2, voltage between 4 and 3. R_b: current through 2 and 3, voltage between 1 and 4. Compute v from van der Pauw's equation exp(-pi v R_a) + exp(-pi v R_b) = 1. Then m <= v <= M, for every such sheet, shape and position of the contacts.

## Scope

Point contacts on the outer rim, steady current, no magnetic field, one thin layer. If the conductance depends on direction, the root of its determinant takes the place of the scalar. With insulating holes v <= M still holds, with M taken over the material; with metal islands off the rim v >= m still holds, with m taken over the rest. Both keep away from the contacts, and holes do not cut the sheet between contacts. With holes and islands together neither bound is left. Not covered: wide contacts, contacts inside the sheet, thick samples. In a magnetic field the statement fails: with one field direction in our numerical examples, and also after averaging over both field directions (our finding on uneven Hall resistance).

Use in a laboratory: some spot conducts at most as well as the lowest measured v says, and some spot at least as well as the highest. For this one needs neither the outline nor the distances of the contacts, only their order, and that there are no holes (or one counts a hole as a spot that does not conduct). A thin place counts as a badly conducting one. With wide contacts the second half can fail, because the contact itself may be the good spot. It does not say that improving a spot raises v: in an uneven sheet it can lower v.

## Why

1. Use the potential u and the stream function w of the current from contact 1 to contact 3 as coordinates. The sheet becomes a straight strip whose conductance is 1 along and T = (local conductance)^2 across.
2. Changing T alone does not move the contacts in the strip. So R_a - R_b stays, and v depends only on F = R_a + R_b: larger F, smaller v. For T = 1, v = 1.
3. One exact line: F(T) - F(1) = -2 times the integral of (T - 1) p_w q_w, with the fields p, q of two helper currents, each with three contacts.
4. A critical point inside a sheet needs two sources and two sinks. With three contacts there is none. From this p_w and q_w are positive everywhere. So better spots only (T >= 1) give v >= 1, worse spots only give v <= 1.
5. Sheets with jumps follow by a limit with bounds that depend on m, M and the places of the contacts.

Wrong if: one sheet without holes, with point contacts on the rim, had v outside its local values. Searches with one exact formula and several separate solvers found none. A blind rebuild from the statement alone (420 varied sheets, 25,999 discs with closed formulas) found none either; its one suspect was round-off. The [note](../work/S-0015/package/note.md) holds the whole proof on two pages, with a direct argument for rough sheets; a further attack found no fault in it.

## Known before

The method is van der Pauw's (1958). For one insulating hole in an even sheet the one-sided bound was conjectured in 2013 (Szymanski and others, arXiv:1301.1625) and proved in 2021 (Miyoshi, Crowdy, Nelson, Comput. Methods Funct. Theory 21, 707); Ausserlechner (J. Appl. Math. Phys. 10, 960, 2022) gave a second proof and named several holes and a conducting hole as open. For weak unevenness, weights are known (Koon and others 1992 to 2014). The tools of the proof are known one by one. In about ten web searches on 25 December 2026, and in searches of arXiv, Crossref and the lists of citing works, we found nobody who states or proves the bound for uneven sheets. We read only the abstracts of Koon and others, J. Appl. Phys. 114, 163710 (2013) and 116, 133706 (2014), and of Tang (Zenodo 25023289, 2026; constant conductance only). Until somebody has read the full texts, "new" is not claimed.

## Against it

A practical person may say that a mean of local values must lie between them. But v is not a mean with positive weights: in an uneven sheet a better spot can lower it, a single four-contact resistance obeys no such bound, and in a magnetic field the bound fails. As a proof of a bad spot it is weak: a disc of 3 percent of the area that hardly conducts, in the middle of an even square, proves only a spot of at most 0.84 (invented data, 16 contacts).
