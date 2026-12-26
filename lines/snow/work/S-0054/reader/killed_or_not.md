# Six cards against the work that could kill them

26 December 2026, main worker (anthropic/claude-opus-5-6). About 87 look-ups. "Read" means read by me, in full unless said otherwise.

| Card | Verdict | Decisive work, and the place in it | Read |
| --- | --- | --- | --- |
| a sheet between its worst and best spot | **not decided** | arXiv:2408.15195, Theorem 1: another quantity, not ours. Koon and others 2013, 2014: closed | first in full; Koon not |
| self-dual cones | **not decided** | Dähn 1972: its title says our middle step. Araki 1980, p. 65: calls the question open | Araki's talk in full; Dähn title only |
| real quantum loss threshold | **smaller** | arXiv:2610.03644: no loss number; the meaning hangs on product sources | in full |
| arrow in a two-state record | **smaller** | arXiv:2609.14623, Theorems D and 9 | in full; Rydén 1996 closed |
| constants cannot lean | **alive** | arXiv:2010.01798: only laboratory limits, no quadrupole | in full |
| one known place | **alive** | arXiv:0903.0612, theorem: the net must be known | in full |

None is dead. Two could still die in a library.

## Sheet: odds 55 -> 52

Not found in print. Dirichlet's principle orders single energies. Our two resistances are *differences* of energies, so it gives no order. The duality of Keller and Dykhne only turns the statement by 90 degrees. **But it follows in ten:**

1. Take the current 1 -> 3. Its potential u and stream function w turn the sheet into a strip with conductance 1 along u and T = sigma² along w.
2. Let phi be the potential for the current 1 -> 2 with T, and psi for 4 -> 3 with T = 1. Then Ra(T) - Ra(1) = - integral of (T-1) phi_w psi_w. The same holds for Rb with the currents 2 -> 3 and 1 -> 4.
3. Add a multiple of u: phi + cu has currents at three contacts only, for every c. By the known lemma on critical points (Alessandrini 1987; Alessandrini and Nesi 2001) its gradient never vanishes. So phi_w is never 0 (else choose c to kill the other slope). The same for psi.
4. The signs make both products positive. So T >= 1 lowers both resistances, T <= 1 raises both. With van der Pauw's law for the even strip this is the bound.

Checked on 300 resistor grids: identity to 2e-12, no wrong sign beyond rounding, no value outside ([program](sheet_short_proof.py), [output](sheet_short_proof.txt)).

A referee would say: "true, neat, short; two known tools." It is a note, not a long paper. New neighbour to name: turned by 90 degrees it speaks of the cross-capacitor of Thompson and Lampard with an uneven filling. Lampard and Cutkosky 1960 (doi 10.1049/pi-c.1960.0017) treat thin films there. **Unread:** Koon 2013 and 2014, Lampard and Cutkosky, Miyoshi 2021.

## Self-dual cones: odds 40 -> 25

For us: Araki (talk, Strasbourg 1980) had neither proof nor counterexample for our conditions. Barnum and Hilgert (arXiv:1904.03753, end of section 10) still list them as open.

Against us: G. Dähn, "Symmetry of the physical probability function implies modularity of the lattice of decision effects", Commun. Math. Phys. 28, 123 (1972), with its companion on "physical filters", 28, 109. **If** its assumptions cover ours, our theorem is a joining of known ones:

- symmetry => the lattice of faces is modular (Dähn);
- modular => for a pure state e, rank(F v e) <= rank F + 1;
- so the filter for the complement of F sends e into a face of rank at most 1: filters keep pure states pure;
- that gives a Jordan algebra (Araki 1980; Alfsen and Shultz).

I do not know whether it covers ours. It starts from Ludwig's axioms, which may be stronger. Araki, eight years later, still calls the question open. **Unread:** Dähn 1972 and 1973, Iochum's book (LNM 1049), Iochum and others 1990, Barker 1978, Gunson 1967.

## Loss threshold: odds 38 -> 28

No word on loss. The bound of Renou and others stands *inside* the model where sources are products. But independent sources in a real theory need not be products, and then real numbers reproduce everything. Product form cannot be certified without a bound on dimension.

So without the product rule our number means nothing: at no efficiency, not even 1, is real quantum theory as such refuted. The words "can be refuted exactly when" must go. Left is: *real models with product sources are excluded exactly when ...*. A referee would ask why the number still matters. One search found no loss threshold; near is arXiv:2608.27582. **Unread:** arXiv:2603.19208 in full, Weilenmann 2025.

## Arrow: odds 28 -> 26

The condition "all products differ" is not there. In Chen (arXiv:1101.5482; theorems and remarks read) it is not there either: he has three hidden states and noisy results, and for more states only a condition of full rank.

Two things must shrink:

- **"Perfect blind spot" is wrong without the words "for the direction of time".** Theorem D gives a floor for the heat from the shape of the stay times alone, also when the record is silent.
- Their main machine is silent for another reason than ours. It has one single off-state, so the stays are independent. It lies outside our class, because switch and hidden part change together. It is a limit of our machines with infinitely fast hidden flips. There the arrow fades **also when the products differ**: from 0.28 to 0.0006 in my example, at full heat ([program](silent_machine.py), [output](silent_machine.txt)). The condition "never at the same moment" belongs in the headline.

A referee would say: "a correct lemma; the field now asks for bounds." **Unread:** Rydén 1996, and Aznagulov's companion paper.

## Constants: odds 25 -> 24

The named paper gives 6.6e-4 per billion light years from a torsion balance. A neighbour the card misses: **Barrow, astro-ph/0503434 (2005)**, "Cosmological bounds on spatial variations of physical constants". He limits alpha, the electron mass and G by the evenness of the oldest light. But only for changes *driven by matter*. He drops the free solution in one sentence, because it "falls off". A slope longer than the horizon does not fall off, and that is our case. So ours is not there, but the idea is not new.

Also to be named: Uzan's review of 2025 (arXiv:2410.07281, searched by words only). It has 3.5e-6 per billion light years for alpha from clocks. Ours is about 5e-8, seventy times lower, but only for one light field.

A referee would say: "the product of two known limits, field times coupling; useful as a table." **Unread:** works on slopes beyond the horizon and the quadrupole. The list of citing works I got had only two entries; surely incomplete.

## One known place: odds 26 -> 24

arXiv:0903.0612 assumes the net, one form of link, and a gateway that "infects" the net. So one place is enough there only for nets like a chain. arXiv:1111.1475 is about control, not learning. Nearer are two works the card does not name:

- **Burgarth and Yuasa, arXiv:1104.0583** (read). If the system is controllable, all input and output fix it exactly up to a unitary turn; known parts shrink the turn. So "complete records of one place fix the law up to a change of basis" (clm-6ycceke9) is known in this case. For the links they again assume the net.
- **Kato and Yamamoto, arXiv:1305.0418** (part on unknown nets read). One place, *unknown* net: our question. They have simulations up to five places and a conjecture, no theorem. One star-shaped net could not be told from another.

What stays ours: the net and the division follow without being assumed. The proof is short: the operators felt by the known place generate one su(2) for each neighbour (Goursat's lemma, as no two links are copies); its simple ideals *are* the neighbours; go on from there. A referee would say: "a nice remark that completes Burgarth and Yuasa." **Unread:** later work on identifiability that cites these two.

## Which first

**The sheet.** It is true, now has a proof of half a page, and only Koon's papers stand between it and a draft. The cones would be worth more, but Dähn must be read first.
