**Partly known.** Known: a record can be blind while the answer to a push shows the drive; and a push can be blind too, if the pushed steps carry no net flow. Not found: the exact statement for the switch with a hidden bit, and an engine that hides from both. (Such engines exist, see section 6; for the record alone this is in print since 2005. When no engine can hide: section 7.)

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
4. So the sharper question is: **is there an engine with real influence that hides from arrow, stays (and rows of stays) and push together?** Answered yes by the orchestrator ([proof.md](../orchestrator/proof.md), part 2). Whether that is in print: section 6.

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

## 6. Is the perfect hider in print? (25 December 2026, second search)

**Partly known.** Known since 2005 at the latest: for every balanced scheme behind a two-valued record there are driven schemes with the same record. Not found: the same said for every push, or the split-state loop used for it.

25 more queries (13 at arXiv, 9 at Europe PMC, 3 on the web). You were right: the ion channel papers are the strongest.

### What is in print

| Source | What it says | Read |
| --- | --- | --- |
| **Bruno, Yang, Pearson 2005**, PNAS, doi 10.1073/pnas.0409110102 | Section "Canonical Forms and Detailed Balance": for any model in balance there are many equivalent ones that are not. Steady records never tell equivalent schemes apart. The other way round: if the fit in their standard form breaks balance, no equivalent model keeps it. Experiments away from rest "might in principle" help to choose | [extract] a reading tool on the open article, asked twice. The proofs are in a supplement, not read |
| **Kienker 1989**, Proc. R. Soc. B, doi 10.1098/rspb.1989.0024 | Two schemes give the same steady record if a change of basis that does not mix open and closed states links them. If the rates depend on voltage or a ligand, fewer schemes stay equivalent, **but the model is still not always unique**. Voltage steps can also help to tell | [abstract] |
| **Siekmann 2025**, doi 10.1007/s11538-025-01558-3 | One open, two closed states, all connected: whole curves of rates give the same record, and only some points on them are in balance. If the closed times are a mix of exponentials with weights above 0, the scheme can be turned into one without a loop; if a weight is negative, no equivalent scheme is in balance | [part] the three-state sections |
| Bruno, Pearson 2006, doi 10.1089/cmb.2006.13.1574 | all changes of basis that keep a balanced scheme balanced | [abstract] |
| Wagner, Timmer 2000, doi 10.1016/S0006-3495(00)76529-5 | tests for balance lose power when the stay times are nearly equal | [abstract] |
| Ehrich 2021, arXiv:2105.08803 | fits all hidden networks to the visible data and takes the smallest heat that fits. This is the general form of our question for records | [part] |
| Blom and others 2023, arXiv:2310.06833 | joining three or more states into one "hides dissipative cycles" | [part] |
| Teza and others 2025, arXiv:2512.11974 | joined states can keep the right mean heat. No contradiction: they know the inner rates and book the heat | [part] |

So "no **record** can prove that nothing is driven" must be cited, not claimed. "And no **push** either" was not found as a sentence. It is a short step from joining states that leave alike (textbook "lumpability", Kemeny and Snell [memory]). Control theory has a close idea: parts of a machine that no input and output can reach (Kalman, 1960s [memory]). I would call it a remark, not a finding.

### Two steps beyond the split [own, **not attacked**]

**a) The states need not leave alike.** Let A and B share the switch rates and shares of the push. They may go to C at different rates. If the time spent in {A, B} is a mix of two exponentials with weights above 0, a balanced twin A' - C - B' exists, with no loop, and every record under every push has the same chance. This is Siekmann's case, used inside the hidden part. Taken in the runs: C has k times both switch rates, and the hidden flips do not see the switch.
Numbers ([hider_wider.py](scripts/hider_wider.py), [out](scripts/hider_wider.txt)): 300 such machines; leaving rates differ by a factor 3.7 (median); rows of 12 stays with a new strong push in each: same chances up to 3e-14. Heat of the ring: median 0.106, largest 4.80; heat of the twin: 0.
So the split into equal copies is one hider, not the only one.

**b) What cannot hide.** Give each hidden state its label (u, d, a): its up rate, down rate and share of the push. *Claim: if all hidden states have different labels, no engine can hide from all rows of stays under all pushes, however many hidden states there are.*
- Very short stays and changing pushes give the products of the matrices for flips, up and down, in any order.
- Changing f separates the exit rates u e^(af), so (u, a) can be read off. An up step followed at once by a down step gives d as well.
- So the records under all pushes fix the law of the pair (switch, label) in time. If all labels differ, this pair is the whole machine.
- A balanced twin would make this pair read the same backwards. A driven machine does not. So there is no twin.

In general: **an engine hides from everything exactly if the pair (switch, label) moves as in some balanced machine.** A perfect hider therefore needs at least two hidden states which the switch cannot tell apart.
This would be the converse of part 2, and it extends part 1 to any number of hidden states. The price: it uses whole rows of stays, pushes that change fast, and unlimited data. Part 1 needs only the mean answer to one small push.
I did not find this in print, but I searched for the hider, not for this converse. Kienker's and Bruno's work on when schemes are unique is the place to look.

### Advice

- Let the critic attack (b) first: it is the only part here that says more than the old papers. Weak spots: the step from very short stays to single matrices, and hidden states with equal labels in only one of u, d, a.
- Cite Bruno, Yang, Pearson 2005 and Kienker 1989 in part 2 of proof.md.
- Before any claim, somebody should read Kienker 1989 in full. I have only its abstract.

## 7. Is the converse in print? (25 December 2026, third search)

**Partly known.** The tool (step 2 and 3 of [converse.md](../orchestrator/converse.md)) is known in control theory and machine learning, in discrete time. For three hidden states without a push, a very near sentence about drive and arrow is in print since 2011. Not found: statement 1 or 2 itself, with a drive, a balanced twin and pushes, for any number of hidden states.

18 queries (8 at arXiv, 3 at Europe PMC, 2 at Crossref, 5 on the web). Kienker 1989 is closed (publisher refuses, no open copy listed); not read. Our own claims: one search; nothing for more than two hidden states, and qst-tzx85afv asks for it.

### What is in print

| Source | What it says | How near | Read |
| --- | --- | --- | --- |
| **Shaw, Manderson, Kessens, Roy 2026**, arXiv:2601.18930 (January 2026) | A hidden machine with chosen actions and visible results. From endless data one can learn it **up to groups of hidden states that give the same results under the actions**. Inside a group it cannot be done: two different machines, same results for all actions | **Nearest to statement 2.** Same method: products of matrices, change of basis, diagonal tables that separate states. Their condition is on actions with full rank, and results in discrete time. No drive, no balance, no arrow | [part] abstract, assumptions, theorem on groups, proof of the block form, section on what is impossible |
| **Chen 2011**, arXiv:1101.5482 | Three hidden states that move by themselves, seen through noisy results, continuous time: **the visible record has an arrow exactly if the hidden chain is driven and no two hidden states give results with the same chances.** For four or more states he calls it hard and gives only a simple sufficient condition | **Nearest to statement 1.** But it is about the arrow, has no push, and the results do not act back on the hidden part | [part] introduction, theorems, remarks |
| Petreczky, Bako, van Schuppen 2011, arXiv:1103.1343 | Linear machines with a switched input: the smallest machine for given input and output is unique up to a change of basis. Older roots: bilinear machines | the general frame of step 3 | [part] abstract, main statements |
| Rydén 1996, doi 10.1017/S0021900200100087 | when two hidden machines in continuous time give the same record; also for event trains whose rate depends on a hidden state | the same question without push and without drive. I remember that different rates make the machine unique up to names, but could not check it [memory] | [abstract] |
| Larget 1998, "canonical representation for aggregated Markov processes", J. Appl. Prob. | exact conditions when two such machines in continuous time give the same record; one standard form for each class | same | [abstract, extract] |
| Zhang and others 2026, arXiv:2611.12575 | how fast the true hidden machine with actions is found from finite data; needs results that tell the states apart | the price in data | [part] |
| Edeson and others 1994, doi 10.1098/rspb.1994.0004 | when an ion channel scheme in balance is not fixed by its stay times | side | [abstract] |

Nobody I found puts the three things together: hidden drive, chosen pushes, and which machines can be told apart.

### One step more: without any push [own, **not attacked**]

While reading Chen I saw that step 2 of converse.md needs a push only if two products are the same. Let pi_h = u_h d_h.

**Claim: if all products u_h d_h are different, every engine leaves an arrow in the record alone, for any number of hidden states.** So the blind spot of clm-bgghce3k needs two hidden states with equal products.

*Proof.*
- An up jump followed at once by a down jump gives the diagonal table D U with the entries pi_h. If they all differ, sums of its powers pick out each single hidden state, at x = 0 and in the same way at x = 1.
- With these, short stays and single jumps give p(h,x), u_h, d_h and all hidden flips. So among machines whose products all differ, the record fixes the machine, up to names.
- Now read the record backwards. It is the record of the reversed machine. Its rates are u'_h = d_h p(h,1)/p(h,0) and d'_h = u_h p(h,0)/p(h,1). **The product is the same as before.**
- If the record has no arrow, both machines give the same record, so they are the same machine. Then u'_h = u_h, so J_h = 0, and each hidden flip is balanced too. So there is no engine. Done.

Numbers ([arrow_products.py](scripts/arrow_products.py), [out](scripts/arrow_products.txt)), arrow = largest log ratio over 40 rows of 8 stays:

| Machines | Arrow: smallest, median |
| --- | --- |
| 1,200 engines with 2, 3 or 4 hidden states, products all different | 4e-4, about 0.1 |
| 100 balanced machines, 3 hidden states | 4e-15, 1e-14 (rounding) |
| 100 engines, 2 hidden states, equal products | 2e-15, 4e-15: blind, as in clm-bgghce3k |
| 200 engines, 3 hidden states, all products equal | 8e-7, about 1e-3: small, but not zero |

The last row shows that equal products are needed for the blind spot, but not enough with three states.

This would answer a good part of the "condition for more hidden states" in qst-tzx85afv. And it says when the push is needed: **only where two products are equal.** Chen's theorem is the sister of this claim for three states with other results. I searched for it with two queries only.

### Words I would allow for "Known before"

> A hidden machine can be learned from its records only up to hidden states that look alike from outside. This is known without inputs (Kienker 1989; Rydén 1996; Larget 1998) and, in discrete time, with chosen inputs (Shaw and others 2026); the general frame is the theory of smallest machines for given input and output (for example Petreczky and others 2011). Many balanced schemes have driven twins with the same record (Bruno, Yang, Pearson 2005). For three hidden states without inputs, the record has an arrow exactly if the chain is driven and all three states look different (Chen 2011). We did not find the statement for pushes on a switch, for any number of hidden states, with a balanced twin as the measure. It follows from the known method in a few steps.

Do not write "first" or "new theory". Allowed: "we did not find it in print; about 40 queries in two searches (sections 6 and 7)".

### Limits

- Kienker, Rydén and Larget were not read in full. Rydén may hold the claim without push almost word for word, apart from the drive.
- The statements hold for a machine whose hidden part never jumps at the same moment as the switch. If it may, twins of another kind are possible.
- [memory] marks what I could not check.

### Last look: Rydén 1996 and Larget 1998 (4 web queries, look-ups in an open register)

**Neither is openly there.** Both are listed as closed, with no free copy. The page of the old Larget report no longer holds the report. So I read what others say about them.

| Question | Answer | Seen where |
| --- | --- | --- |
| Do different rates fix the machine? | **Yes, for a neighbour of our machine.** Rydén: a stream of single events whose rate depends on a hidden state is fixed by its record, up to names of the states, exactly if all rates are different | Fixed up to names: Ramírez-Cobo, Lillo, Wiper 2010, J. Appl. Prob., citing Rydén [part, open file at the publisher]. "Exactly if all rates are different": a later paper on such streams [extract; it lies on a site that refused us, not opened] |
| Is it said for a two-valued record with different products u_h d_h? | **Not found.** Rydén also treats joined states in general. A direct statement about products may be in the full text; I cannot exclude it | [abstract] |
| Does Larget say it? | He gives one standard form for each class of machines with the same record. Nothing about rates or products is visible | [abstract] |
| Does anybody draw the step "no arrow, so balance"? | **Not found** for event streams or for a two-valued record. Chen 2011 has it for three hidden states with visible results of another kind | one query for this step |

**What this means for statement 0.** Its first half, "different rates fix the machine", has a known sister by Rydén. For his event streams the arrow step is one line: read backwards, the stream has the same rates and the reversed hidden chain, so no arrow means balance [own]. What I did not find for the switch: that the *product* u_h d_h takes the place of the rate, that it stays the same when the record is read backwards, and the sentence about the arrow.

**Words to add to "Known before":**

> For streams of single events whose rate depends on a hidden state, different rates are known to fix the hidden machine up to names (Rydén 1996, as cited by later papers; not read by us in full). We did not find the same for a switch, nor the step from "no arrow" to "balance".
