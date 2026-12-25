# Van der Pauw between the smallest and largest local value (item H)

25 December 2026. For idea 1, Conjecture B, of `../creative/ideas6.md`. Marks: [full], [part], [abstract], [search extract], [memory].

**Statement asked about.** A sheet without holes, conductivity a plain number at each point but uneven, four point contacts on the rim. The van der Pauw value rho_vdP solves exp(-pi R1/rho) + exp(-pi R2/rho) = 1. Claim: smallest local sheet resistance <= rho_vdP <= largest.

## Verdict

**Not found: stated as a theorem, proved, or disproved.** Users take something like it for granted, because the method is described as a "weighted average". One special case is proved: one insulating hole. The case of a metal island and the case of several holes are named as open questions in 2022. A nearby stronger statement is named as an unproved conjecture in print and was listed as an open problem twelve days ago.

"Not found" rests on about ten searches and on the texts below. Several key papers I saw only as abstracts.

## Nearest statements

1. **One insulating hole, one side of the claim. Proved.** In an even sheet with one hole and four contacts on the outer rim: exp(-pi R1/rho) + exp(-pi R2/rho) <= 1. That is rho_vdP >= rho, the lower half of the claim when the "bad part" is one void.
   - Conjectured: Szymanski, Cieslinski, Lapinski, Phys. Lett. A 377, 651 (2013), arXiv:1301.1625, inequality (2) [part]. "Rigorous proof is not given".
   - Proved: Miyoshi, Crowdy, Nelson, Comput. Methods Funct. Theory 21, 707 (2021), inequality (3), proof in section 7 [part]; companion in Proc. R. Soc. A 477, 20200796 (2021) [abstract].
   - Second, simpler proof: Ausserlechner, J. Appl. Math. Phys. 10, 960 (2022), section 3 [part]. It pushes the contacts together step by step ("contraction") until the hole no longer matters. It uses the ring shape, so it does not carry over directly to an uneven sheet.
2. **Bigger hole, smaller sum. Open.** Same paper by Ausserlechner, text at figure 9: the sum falls steadily with the hole radius, "I have no rigorous proof of this conjecture". He also shows that **one** of the two resistances can fall when the hole grows. So any proof must use both together.
   - An open-problem list took this up: OpenRSI-Foundation/physics-commons, issue 893, 13 December 2026, accepted as PC-90050 [full]. It offers a checking program and a frozen Lean statement. It covers only the ring with a centred hole.
3. **Asked and left open** (Ausserlechner, conclusions): what if the hole is a conductor ("short instead of a void")? What if there is more than one hole? **These are two cases of Conjecture B.** He says a thesis may extend the proof to more holes. arXiv:1905.09775 on two holes [part] states the inequality only for one hole and gives measurements and simulations for two.
4. **Weak unevenness: weights.** Koon and Knickerbocker, Rev. Sci. Instrum. 63, 207 (1992) [abstract]: resistivity is a weighted average of local values; single measurements have places with negative weight; averaging over the two directions reduces or removes them for the square. Koon, Wang, Petersen, Hansen, J. Appl. Phys. 114, 163710 (2013) [abstract]: exact weights for weak changes of a sheet of any shape. If the weight is never negative, the claim holds to first order. Statement A in ideas6.md says just this for **every** four contacts. I did not find that general sign in an abstract; the 2013 paper is the place where it would be. **Read it before calling Statement A new.**
5. **Strong unevenness.** Koon, Rev. Sci. Instrum. 77, 094703 (2006) [abstract]: not linear; a full short acts about 3.1 times the linear value in a grid model, a cut less than linear. Same authors 2014, J. Appl. Phys. 116, 133706 [abstract]: correction for strong and finite spots, exact for a round spot in the centre of a round sheet. No bound in either abstract. Koon, Rev. Sci. Instrum. 60, 271 (1989) [abstract]: the error goes with the square of the field at the spot.
6. **Computer study.** Matsumura and Sato, J. Mod. Phys. 1, 340 (2010) [part]: square samples with many spots. Resistivity rises with worse spots and falls with better ones, as the claim says. No bound is stated. The strange values reported there concern the Hall effect and mobility.
   A Ukrainian paper (MFiNT 46, 517, 2024) says the method can give "non-physical results" in very uneven samples [search extract; file not served]. **Possible counter-evidence; not checked.** It may mean the Hall value or contacts that are not points.

## Neighbours that do not settle it

- **More conductor, less resistance** (Rayleigh; used by Tamburrino, Harrach and others for finding inclusions): it holds for the whole boundary map as an ordering of energies, and for the resistance between two contacts [memory; search extracts]. R1 and R2 are **differences** of such values. No order follows for them.
- **Four-sided figure with contacts covering two whole sides.** Its resistance does lie between smallest and largest local value times the even value. This follows in one line from the energy principle. The point-contact case does not reduce to it.
- **Stretching maps** (Beltrami equation; Astala and Paivarinta): conductivity between 1/K and K gives maps with bounded stretching. Known bounds for four points then have the form of a power K with constants, not the sharp value [memory]. So they give a weaker, two-sided statement.
- **Flat networks** (Curtis, Ingerman, Morrow) [memory]: they describe which boundary matrices occur, by signs of minors. They have no built-in "local sheet resistance", so no such bound is stated.
- **Single four-point reading** in ground surveys: the apparent value can leave the local range [memory; one search gave no source]. The claim needs the van der Pauw pair.
- **Rietveld, Bierwagen:** I found no bound attributed to them. Not read, so this says nothing.

## What to do with it

- The claim is worth stating as ours only with these neighbours: hole case known, metal island and several holes asked in 2022, monotone growth open.
- The even disc with a **round spot in the centre** has a simple series for every spot conductivity s: factor (1 + m r^2l)/(1 - m r^2l), m = (1 - s)/(1 + s); m = 1 is Ausserlechner's equation (6), m = -1 a perfect metal. My own step. I ran it (`scripts/ring_spot_check.py`: 250 random quartets each, five radii from 0.3 to 0.97, m = 1, 0.5, -0.5, -1): the sum was always below 1 for worse spots and above 1 for better ones, and it always moved one way as the spot grew. No failure. This covers metal islands, but only round and central ones (and what a conformal map makes of them).
- A path from the even sheet to the uneven one by small steps fails as a proof, because ideas6.md found that between two uneven networks a better link can lower L.
- Our own claims: one search for four contacts and sheet resistance gave no related claim.

## Correction, 25 December 2026 (item I)

- **Growing hole.** Above I call the steady fall with hole size open. Since 14 December 2026 there is a claimed proof with a Lean file for a round, centred hole (physics-commons issue 976; status there "AI-checked", expert review to come; not run by me).
- **MFiNT 46, 517.** Now read in part. "Non-physical results" is a reference to Koon and Knickerbocker 1992, not a finding of that paper. No counterexample.
- More in [prior_art_tools.md](prior_art_tools.md).
