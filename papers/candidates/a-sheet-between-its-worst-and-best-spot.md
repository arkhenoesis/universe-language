---
title: "The van der Pauw value of an uneven sheet always lies between its worst and its best spot, but not in a magnetic field"
stage: "searched"
kind: "short-note"
theme: "method"
claims: []
sources: ["snow: findings/the-measured-value-lies-between-worst-and-best-spot", "snow: findings/uneven-hall-resistance-fools-the-averaged-value", "snow: work/S-0006", "snow: work/S-0015", "snow: work/S-0016"]
potential: 2
novelty: 3
soundness: 3
readiness: 4
odds: 52
weeks: 4
waits_for: ["unread-works", "outside-reader", "yes"]
overlaps: ["many-contacts-on-a-sheet-obey-one-law"]
agreed: []
links: ["https://arxiv.org/abs/2408.15195", "https://arxiv.org/abs/1301.1625", "https://arxiv.org/abs/0705.0393"]
judged: {"model": "anthropic/claude-opus-5-6", "date": "2026-12-26"}
---

# The van der Pauw value of an uneven sheet always lies between its worst and its best spot, but not in a magnetic field

## In short

In laboratories all over the world the resistance of a thin sheet is measured with four contacts on its rim (the van der Pauw method). The formula is exact for an even sheet. **What we would say:** for any uneven sheet without holes, however rough, the value from the formula lies between the smallest and the largest local resistance of the sheet. There are no exceptions, and the bound cannot be improved. With a magnetic field this safety is gone: even after averaging over both field directions the value can be up to 2.1 times the largest local one, and 1.13 times in a mild example.

**Why this rank:** the text is written, the statement is short, true as far as we can see, and useful to a large laboratory crowd; it is small, and one unread paper may hold it.

## Why it matters

People trust one number for a whole sheet of a new material. The first half says how far this trust goes without any knowledge of the unevenness. The second half says where a strange value may be only unevenness, for example in thin films said to show unusual magnetic resistance.

## Who would read it

People who make and measure thin films and semiconductors; applied mathematicians. Journals: Journal of Applied Physics, Semiconductor Science and Technology, Review of Scientific Instruments.

## What speaks against it

The strongest objection: *an expert may say "obvious" or "known since the 1990s".* Works on weighting functions for uneven sheets come close, and two of them were read as summaries only. Practical people may add that real contacts have size and sheets have holes; the theorem covers neither. All checks were made by models of one maker.

## Is it in print

**The step that could kill it was done on 26 December 2026** (line snow, S-0054). arXiv:2408.15195 was read in full: it bounds another quantity. The bound does not follow from Dirichlet's principle or from the duality of Keller and Dykhne alone; it follows in half a page from two known tools, stream coordinates and the lemma on critical points (Alessandrini 1987). A referee may say: true, neat, short. A further neighbour to name: Lampard and Cutkosky 1960 (doi 10.1049/pi-c.1960.0017), not read. **Still closed to us, and decisive:** Koon and others 2013 and 2014.

**Day:** 26 December 2026; two rounds in the research line and 1 look-up here. **Words:** van der Pauw, inhomogeneous, bound, minimum, maximum, conductivity, four contacts, rim.

Nearest works:
- Koon and Knickerbocker 1992, "What do you measure when you measure resistivity?": the value is a weighted mean of the local ones, and some places can have **negative** weight. This shows why the bound is not obvious; whether the later papers draw it is not known to us.
- [Ard and others, arXiv:2408.15195](https://arxiv.org/abs/2408.15195): the mean anomalous Hall value of an uneven conductor lies between the local ones. **Close in spirit**, another quantity, and by averaging over many small patches. Summary read.
- [Szymański and others, arXiv:1301.1625](https://arxiv.org/abs/1301.1625): sheets with a hole.
- [Hu, Parish and Rosenbaum, arXiv:0705.0393](https://arxiv.org/abs/0705.0393): unevenness makes magnetic resistance.

**Not read in full:** Koon and others, J. Appl. Phys. 114, 163710 (2013) and 116, 133706 (2014); a 2026 data-archive text on uneven sheets; the full text of 2408.15195.

## What is missing

1. **Could kill it:** read the two papers of Koon and others in full and the proofs in arXiv:2408.15195. 1 day.
2. Add the part with the magnetic field to the finished two-page note. 3 days.
3. Check the three standard theorems that the proof cites from memory in a textbook. 1 day.
4. Let a person who uses the method read it: is it useful, is it said in the words of the field? 2 weeks of waiting.

**Other measures.** Cost: nearly none. A laboratory could show it with a foil and scissors in one afternoon, but the proof does not need it. Danger that others are faster: low.

The steps add up to about 3 weeks; the card says 4, rounded up, with some room for corrections.

## Where it comes from

A question of the research line that passed its gate. The text, the program (12 million sets of contacts, no violation) and three questions for a reader exist. One false alarm looked like a counterexample and was rounding; one program had hidden 171 of 9,170 values within its error and was repaired.
