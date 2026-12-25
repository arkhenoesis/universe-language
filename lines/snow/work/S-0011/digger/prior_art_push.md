**Partly known.** Known: a record can be blind while the answer to a push shows the drive; and a push can be blind too, if the pushed steps carry no net flow. Not found: the exact statement for the switch with a hidden bit, and an engine that hides from both.

25 December 2026, digger. For `../question.md`. Marks: [part] = the parts named were read in the LaTeX or HTML, [abstract], [title], [extract] = a search summary only, [own] = my step, **not attacked**. 25 queries at arXiv, 4 on the web, 5 look-ups at Crossref, 12 in the DataCite register. No data downloaded or opened.

## 1. What our own claims settle

| Claim | Settles | Leaves open |
| --- | --- | --- |
| clm-bgghce3k | the record of the blind switch reads the same backwards | any push. And see section 3: "no longer record shows it" is true for the arrow, not for every test on the record |
| clm-a93ck8bq | a record without an arrow can always be made by a machine without drive, *if hidden parts may be mirrored by time reversal* | what is left when hidden parts are not mirrored |
| clm-ymvqdxzj, qst-dzfgu7br (answered) | a push that comes back to its start and yields work decides. One hair bundle, one printed figure | small push; a case where the record itself is blind |
| clm-7bba8rtp | misreading hides an arrow and never invents one | the same for a push: here a wrong idea of the push *can* invent a misfit [own] |
| clm-7s9sqd2y | the sign of the arrow does not give the direction of heat | whether the sign of the misfit does. The first look (too weak and too strong) speaks against it |
| clm-6a8bfeqa | the full condition for a perfectly random record, found in a few steps of algebra | the same kind of algebra gives the condition for the push (section 3) |
| clm-3r59u4yk, clm-9pvxypg4 | hidden parts that hide perfectly from the record | natural next candidates for a push |

`crowd.py search` with six wordings found no claim on the answer to a *small* push behind a blind record. The question is open with us.

## 2. In print

**The record is blind, the push shows it.**
- **Netz, arXiv:2310.08886 (2023)** [part: abstract, response, end]. Nearest in spirit. For a quantity with bell-shaped (Gaussian) ups and downs, one record can *never* tell drive from balance, however it is treated. He says that one must watch more than one quantity, or measure the ups and downs **and the answer to a push**. That is our question with the same answer, for smooth motion instead of a switch.
- Crisanti, Puglisi, Villamaina, arXiv:1202.0508 [part: abstract, setting]. Two coupled parts with two temperatures. Seen through one part, the heat production vanishes for linear forces, while the push rule is broken.
- Wang, Kawaguchi, Sasa, arXiv:1601.04463 and 1610.00120 [part; abstract]. Heat hidden in fast parts can be measured from the breaking of the push rule of a slow part, over all frequencies.
- Harada and Sasa 2005 [title]: heat from the breaking of the rule. Martin, Hudspeth, Jülicher 2001 [abstract]: hair bundle, own motion against answer. Ariga and others, arXiv:1704.05302 [abstract]: kinesin; the misfit does **not** account for all the fuel, so much heat stays hidden from the push.

**The push is blind too.**
- **Altaner, Polettini, Esposito, arXiv:1604.08832 (2016)** [part]. They ask whether the rule holding is a sure sign of balance. Answer: no. If the push acts only on steps that each carry no net flow, the rule holds although other parts are driven. The *sum* being zero is not enough. In our blind switch the sum is zero but each path carries a flow, so their exemption does not cover it.
- Polettini and Esposito, arXiv:1803.03552 [part: abstract, start]. A watcher who sees only some currents: at standstill a weaker, symmetrised rule holds.

**The record has more to tell than its arrow.**
- **Tu 2008** (as quoted by Skinner and Dunkel): in balance, the law of the stay times of a two-valued record can only fall.
- Skinner and Dunkel, arXiv:2105.08681 [part]. A lower bound for the heat from the stay times of a two-valued record, also when it has no arrow.
- Amann, Schmiedl, Seifert, arXiv:1001.0528 [part]. Three states seen as two: a large region where the record *proves* the drive, and a region where in principle it cannot. They propose four states, our case, as future work.
- Martínez and others, arXiv:1809.02084 [part]: drive from waiting times without a visible current. It needs at least three visible classes. Van der Meer, Ertel, Seifert, arXiv:2203.12020 [part: word search]: inference from visible steps.

**Not seen by me:** a paper that puts the arrow, the stay times and a small push side by side for one switch and asks what hides from all three. Not searched further: Harunari and others (2022), Baiesi and Maes, and the newer work on bounds for answers far from balance.

## 3. A side step that may save work [own, numbers in [scripts/push_side_step.py](scripts/push_side_step.py), [out](scripts/push_side_step.txt)]

Let J_h be the net flow upwards on the path with hidden state h. Let a be the part of the push that goes into the up rate (1 - a into the down rate). E(h,x) is the mean of the switch a time t after it was at h, x. Then, with the rest law put in:

**misfit(t) = - sum over h of J_h [ a E(h,0) + (1-a) E(h,1) ].**

1. **Question 1, two hidden states: no hider, if the hidden bit matters at all.** The misfit starts at zero with slope -J [ a(u0-u1) - (1-a)(d0-d1) ]. In the blind family u0 d0 = u1 d1, so if u0 > u1 then d0 < d1: both parts have the same sign and cannot cancel, for any a from 0 to 1. So a push followed in time always shows it at once. Only the steady push can pass through "right". If u0 = u1 and d0 = d1, the bit has no influence on the switch; an engine there hides from everything, trivially. *Assumed: the push acts equally in both hidden states.*
2. **Question 2, three hidden states: a hider exists.** If every J_h is zero, the misfit is zero at all times, also if the push acts differently in each hidden state. Example: a driven ring of three hidden states that only speeds the switch up or slows it down (up rate A s, down rate B s, s = 1, 1, 4). Heat 2.6 per unit of time, misfit below 1e-9, arrow in the record 2e-15. **It hides from the arrow and from every small push on the switch.** With three different speeds the push stays blind but the record shows an arrow.
3. **But a third test catches it.** In balance the law of the stays is a sum of falling exponentials with positive weights. The ring breaks this. In the two-state blind family 8,965 of 20,000 random cases break it too; 5,000 balanced machines never do. So in nearly half of my blind cases **the record alone, without any push, excludes balance** (unless hidden parts are mirrored, clm-a93ck8bq).
4. So the sharper question is: **is there an engine with real influence that hides from arrow, stays (and rows of stays) and push together?** I do not know.

## 4. Data: an undisturbed record and the answer to a push, for the same small object

| Set | Object | Both? | Licence, size |
| --- | --- | --- | --- |
| **Goerlich and others 2026**, arXiv:2601.05198, Zenodo doi 10.5281/zenodo.21011962 | one bead in a light trap, driven by a made coloured noise; push = sudden change of the trap | **Yes** by the paper [part: set-up, result]: one long record cut into about 18,000 pieces around each push; with and without the noise. They report that the simple rule breaks and is restored when the noise is included | CC BY 4.0; size not stated in the register |
| Bacterial flagellar motor, Zenodo doi 10.5281/zenodo.5911061 | motor speed, stator units | not clear from the description (relaxation after a change of load) | CC BY 4.0; size not stated |
| Flagellar motor, figshare doi 10.6084/m9.figshare.14371232 | traces of rotation rate | not clear | CC BY 4.0; 4.1 GB |
| AMPA receptor, Zenodo doi 10.5281/zenodo.21828244 | single channel records, different agonists | records yes; push of the same channel not stated | CC BY 4.0; size not stated |
| Outer hair cell bundles, Dryad doi 10.5061/dryad.bnzs7h4kz | bundle under force | force yes; a long quiet record not stated | CC0; 1.6 GB |
| Bullfrog hair bundle with own motion *and* small push | - | **no public set found** | - |
| Kinesin (Ariga), F1 motor with push | - | no public set found | - |

**Best case: the bead.** Position in a harmonic trap with such noise is bell-shaped. By Netz's result its undisturbed record then has no arrow at all, while the push shows the drive [own link of the two papers]. So **the effect we ask about has been measured, with open data**, though the drive is put in by hand and known. It would be a check of the method, not a discovery. Zenodo refuses our direct access, so the owner would have to fetch it.

**For a switch I found no set that has both for certain.**

## 5. Advice

- Claim no novelty for "a push shows what a blind record hides". Cite Netz, Crisanti, Altaner.
- What may be ours, after an attack: the exact statement for two hidden states, the three-state hider, and the comparison of three tests.
- The wording of clm-bgghce3k ("no longer record shows it") should be checked against section 3, point 3.
