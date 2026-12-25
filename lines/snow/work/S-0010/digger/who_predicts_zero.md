# Who says that the sum over one DNA strand must be near zero, and why?

25 December 2026, digger. For the one-sided test left by `../critic/critique_plan.md`. Marks: [part] = the parts named were read in the full text, [abstract], [own] = my step, **not attacked**. 13 queries on the subject (Europe PMC, arXiv) and about 22 look-ups by author or title. No data table opened, no figure looked at. The two closed places stayed closed.

"Lean" = more G than C on the strand, for each letter. "Arm" = one of the two halves of the ring between start and end of copying. "A no" = the sum over the whole strand moves away from zero in step with the unequal arms.

## Short answer

- Nobody I found predicts a zero **for unequal arms that go on leaning**.
- Two printed models say the opposite, one of them with a formula: unequal arms, no zero. A "no" is what they expect.
- The works that explain the zero without arms use rules that hold for every long piece of DNA. So they ask for zero **in each arm too**. The well-known lean of bacterial arms already breaks that. A "no" adds nothing.

## 1. The two models

| | Sahu and others, arXiv:2502.21125 (purines against pyrimidines, not G against C) | Gaspard, arXiv:2601.12101 |
| --- | --- | --- |
| What makes the zero | Selection for fast copying makes the two arms equal. The arms lean oppositely, so the strand sums to zero | Copying errors. Each strand is copied into its partner again and again, by the same rules |
| Unequal arms | Not zero. **Nearly outright:** the discussion says that any one-sided composition of a strand would go with unequal arms. The formula for unequal arms is not written | Arms do not occur. Zero for any arms, up to a rest of the size of the copying error rate (part "Asymptotic behavior", again in the conclusion) |
| Condition | Copying time matters for survival. Where it does not (mitochondria, plasmids), the zero need not hold: said outright. For copying that starts at the ends of a strand, they predict strands full of purines: said outright | Every strand goes through the same copying. No leading and lagging strand in the model. The author calls the model far from realistic |
| Lean of one arm | Full, by construction | Zero as well, only follows [own] |
| A "no" would | agree with it | contradict it, but so does the lean of a single arm, already known since 1996 |
| Read | [part: model, results on the zero, discussion] | [part: introduction, theory, conclusion] |

A warning on Sahu: the arms are found *from* the lean. So "unequal arms, unequal sum" is there partly by definition [own].

**The third model says it outright.** Sobottka and Hart, arXiv:1401.3254 (printed 2011), "A model capturing novel strand symmetries in bacterial DNA": a strand grows in both directions from one point, with shares t and 1 - t. They write the letter counts of the whole strand as t times one mix plus (1 - t) times the mirrored mix. For t = 0.5 the rule holds; for t far from 0.5 it in general fails. **That is our habit formula**: the sum goes like lean times length difference [own step]. It must be cited. They then compare the two *equal halves* of 1049 strands, not unequal arms. I read the text of that part and cut the table out. [part: model, results, without table]

## 2. Explanations that do not need equal arms

| Work | Reason | Zero in each arm too? | Does a "no" contradict it? |
| --- | --- | --- | --- |
| Albrecht-Buehler 2006, 2007 [abstract] | very many pieces turned round over time | Yes at the end of the process, if pieces turn everywhere [own; Sahu say the same]. Turning that respects the start and end of copying would leave the arms leaning | Only the finished state. It is a slow approach to zero, so any rest is allowed |
| Sueoka 1995; Lobry 1995; Lobry and Lobry 1999 [abstract] | both strands suffer the same changes | Yes, it holds for every piece | **No.** They say themselves that a deviation shows a difference between the strands. Lobry and Sueoka 2002 (PMC134625 [part]) measure just that in bacterial arms |
| Deng, arXiv:0704.2191 [part] | errors of the repair of mismatches | Yes, it holds for each single place | Already contradicted by the arms |
| Pflughaupt and Sahakyan 2023 [abstract] | wider relations between the rates of change; "tolerant" to some strand bias | Not said in the abstract | Not clear. They speak of nearly all genomes, so single rings may fail |
| Greatest disorder: Fariselli and others 2021, PMC7986665 [part] | a long double strand in balance is as random as its energy allows | They say that the theory is for a whole molecule and not for local differences | In principle yes, see below. But they name selection as a force that can win in special cases |
| Hart and others, arXiv:1105.0685 [part] | the same kind of law, equal at every place | Yes, by its assumption | They test bacterial genomes; some fail, and they leave open why |
| Rosandić and others 2022, PMC9689577 [part: word search] | a "natural law": every insertion goes into both strands | Not said | The strictest claim, "in all free-living bacteria". But they already discuss exceptions |
| "Hidden chromosome symmetry" 2009 (closed place) | a balance found, no cause given in what I read | - | In what I read before, no word on unequal arms. They themselves mention rings whose sum does not return to zero |

**Why disorder is no better target [own].** Take 2 million letters G and C, a lean of 3 percent and arms of 60 to 40. By chance alone the whole sum should stay within about 1,400 letters. A "no" gives 12,000, so 8 times that. But the long arm alone is off by 33 times its chance size and the short one by 27. The arms contradict pure disorder more strongly than the sum ever can.

**A place not to open before a lock:** PMC9689577 shows real letter counts of a few named bacteria that break the rule. I saw two names and one general sentence. I saw nothing there on arm length.

## 3. Foreign DNA

- **How much.** *E. coli*: about 548,000 letters in at least 234 events since it parted from *Salmonella*, some 18 percent of its ring; mean age 14 million years (Lawrence and Ochman 1998 [abstract]). Their 1997 paper: 31,000 letters per million years come in [abstract].
- **How often it makes arms unequal: no count found.** What I found points more to **turned pieces**. In *Yersinia* one strain has its end at 0.77 of the ring, in a study that follows turns only (PMC2483231 [part]). In *Salmonella* Paratyphi C a turn between two phages made the arms very unequal (PMC2957434 [part]). The idea that islands upset the balance and turns repair it is Liu's; the *Salmonella* paper did not find support for it.
- **Size [own].** To go from equal arms to 60 to 40 by insertion alone, one arm must gain a quarter of the old ring. The *E. coli* pieces, thrown at random on both arms, would differ by only about 0.8 percent of the ring (equal pieces assumed; a few large islands give more). So foreign DNA alone can hardly make many rings of 60 to 40. It can make 52 to 48. The critic's arithmetic stays right; how common the case is, is open.
- **How fast it takes on the new lean: no time in years found.** Lawrence and Ochman model the share of G + C, not the lean. Genes that *switched strand* took on the lean of the new strand (Tillier and Collins 2000 [abstract]), and did so "quickly" (Rocha and Danchin 2001 [abstract]). For foreign DNA itself I found no measurement. One paper (PMC5993296 [part]) finds that certain 8-letter marks in inserted DNA do *not* grow more one-sided with age; that is not the lean.

## What I could not read

Albrecht-Buehler 2006, Sueoka 1995, Lobry 1995 and Lawrence and Ochman 1997 and 1998 gave no full text by the two services: abstracts only. A sentence on unequal arms inside one of them would have escaped me.

## Verdict

With the reasons as printed, unequal arms and a sum that follows them fit the models with arms, and the models without arms are already broken by the lean of a single arm. The only target would be the strictest reading of a "natural law", and one well-known ring is enough against that. The test would be a clean confirmation of a formula printed in 2011, not a refutation.

**a no would refute nobody**
