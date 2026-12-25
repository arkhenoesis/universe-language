# Critic 2 on proof_odds.md, its finding, and the part on odds in the record

25 December 2026. Written by: anthropic/claude-opus-5-6 (the name the session gives; I cannot look behind it). I had seen none of the steps before. Check: [check_odds.py](check_odds.py), [check_odds.out](check_odds.out).

**Verdict: the proof stands. No step fails.** I derived every line again. The rewriting made no wrong sign. Must change: nothing in the proof. Should change: four short additions to the proof, some words in the finding and the record. And the one step taken from elsewhere (N8) can be replaced by four lines.

## 1. The proof, place by place

| Place | Result |
| --- | --- |
| Frame 1, 2 | right |
| Frame 3 | right. The unit of size 1 only includes "size up to n" in "size up to n+1", so it kills nothing |
| Frame 4 | right and complete. **Say:** degrees are counted *with multiplicity*; single extra points do not count; the line in (L) does not lie at infinity, by 3 |
| Lemma S | right, also for cancelling at a large size. The good places are a closed set, and the same set is open. An isolated point is a part of its own and does no harm |
| Lemma C | right |
| Lemma L | right. Going over to the bare line keeps sums and products, so a double structure plays no role. t0 need not lie on the line |
| (P) | right. **Add one half-sentence:** (u,v,w) is not 0, *since else e is a number and the piece would lie at infinity alone*. "If those that are not 0 have one sign": take one of them as A |
| (T), complex pair; order 3 | right |
| (T), double and simple | right. If all three c_K > 0, the far left is a good place at once; the text covers this only silently. In the t^2 part of KM all b_N with c_N = 0 are 0 already, by the line before |
| (T), three places, 1 and 2 | right |
| Step 3 | right. N8 is used within its conditions (line, three different simple places, one kind with one pole, weights not negative, basis). See 2 |
| Step 4 | right, every sign checked, also with B and C exchanged and with p2 seen from either side. B with one pole: its zero at p2 would be simple, so it is excluded. C without poles: C = 1, so C(p2) > 0, excluded. C'(p2) = 0: right side 0, left side not |

**Where cancelling is used:** only in Lemma S. Where "no answer is larger than the total" is used: only in the frame.

## 2. Should repair: replace N8 by four lines

The proof calls itself self-contained, but step 3 sends the reader to a long proof elsewhere. It is not needed. Words:

> *If C has a pole at one place only,* say at p3 (p1 is the same in the mirror). So C = 1 + r/(t - p3), r > 0. A and B have residues (a, b) at p2, both not 0 and of one sign, and (a', b') at p1, not both 0, since p1 carries a pole. A^2 and B^2 have weight 0 in AC and BC. Let M be the 2 x 2 table of the weights of A and B in AC and BC; no entry is negative. The simple poles at p2 and p1 say M(a, b) = C(p2)(a, b) and M(a', b') = C(p1)(a', b'). A table without negative entries that has an eigenvector with all entries positive has no eigenvalue larger in size than the one of this vector (Perron). But C(p1) > C(p2) >= 0. No.

Computer: 1634 random cases of this kind; the two relations hold to 2e-12, and M has a negative weight in all 1634. Then delete "N8 is used ..." under Remarks.

## 3. The finding

**Statement: complete.** "Each with a chance": add "(the chances add up to 1)". The theorem's words "some kind can never cancel" are the right negation.

**Title** drops a condition that carries much. Words: "If equal signs add and the answers of a sum have chances and are never larger than the total, three signs cannot all cancel".

**Scope.**
- "If A and B give 0, A or B with chance 1/3 each": this is the sum of A1 and B1 only. Add "(size 1 with size 1; the larger sums follow by grouping)".
- "Without chances the statement is false": right. Name the rule, one line: "for example: two different kinds give nothing, or any part of one of them, the whole included".
- Add "finite lists of answers" to what is needed or open.

**Why, a true picture with three weak places.**
- Point 3, "If it breaks into pieces, one is a real line or it lies partly in a plane" is hard to read, and "on a line some kind turns negative at one end, against step 2" leaves out half. Words: "Either it contains a straight line, or it is one flat curve with a point added, or it is one curve winding through space. On a straight line all kinds are 0 or more far out at one end, and some kind is negative far out at the other. Step 2 forbids this. The flat case fails by comparing the weights of the squares."
- Point 4: "a line with at most three poles": write "a line with three poles, where some may fall together or be complex". And the signs alone do not do it: "The signs of the kinds beside the poles must fit step 2, *and the chances must not be negative*."
- A stranger does not know "pole": "(a pole is a place where a kind grows without end)".

**Wrong if, the search.** "Tried 2100 starts and found none" leaves out that 25 failed, and that three shapes of the curve were never searched there (double pole, triple pole, flat curve). Words: "A computer search tried 2100 starts on four of the possible shapes of the curve and found none (25 starts failed; for one shape this says nothing)."

**Known before: this is the weakest place.** "Not searched yet" is honest, but the finding should not become ready before it is done. Words to search: table algebras and generalized table algebras; algebras with a positive basis; polynomial hypergroups in several variables; "nonnegative linearization / product formulas"; signed hypergroups. "In the usual theory each value has exactly one opposite by definition": give the source (arXiv:1407.4462, in prior_art_open_sums.md).

## 4. The record

- *Sets against odds:* "No choice of chances makes such a world": true if "such" keeps the cancelling. Write "No choice of chances that lets all three cancel makes such a world".
- "Every such world, **with any number of kinds**, keeps one number per kind": the proof (N5, point 4) uses finitely many. Write "any finite number of kinds".
- "22 near ends judged, **none real**": the judge says "OPEN, weak" for all 22, which means "no exact point found nearby", not "shown to be false". Write "22 near ends, for none an exact table was found nearby".
- Head line "sections N1 to N9": the odds are N10 to N12.
- "Open": add "endless lists of answers".

## 5. My tries at a counterexample

**(a) The rule of point 3, with chances.** I took the most natural world: A1 + B1, A1 + C1, B1 + C1 give nothing or one of the two partners, with *any* chances:
AB = g1 + p1 A + q1 B, AC = g2 + p2 A + r2 C, BC = g3 + q3 B + r3 C.
Grouping A, B, C in two ways and comparing the weights of A and of B gives

    p1 p2 = g3 + q3 p1 + r3 p2 ,     q1 q3 = g2 + p2 q1 + r2 q3 .

If g3 > 0, then p1 > 0 and p2 > 0, and dividing the first line gives q3 < p2. If g2 > 0, then in the same way p2 < q3. **Both cannot be. So of the three pairs at most one can give 0 at size 1**, and no curve is needed. (By changing names the same holds for any two pairs. The formulas are checked by computer algebra.) This is a case that every reader can check, and it shows why chances forbid what lists allow. **I would put it into the finding.**

**(b) Keep the ordinary signs and add one more.** Let A and B be plus and minus as we know them (A3 + B2 = A1, surely), and let C be any third kind. Then B + C must be a v with A + v = C, for each answer v. A sum of A and v is C only if v is of kind C (v = 0, A^n, B^n give no C). So B + C = C n surely, in the same way A + C = C m surely, and A + (B + C) = C gives m = n = 1. So C swallows both. And C cannot cancel: if 0 were an answer of C n + y, adding A would leave the whole list unchanged, so with 0 also A1, A2, A3, ... would be answers, without end. **So a third sign beside the ordinary two must swallow them and can never cancel.** This needs neither the curve nor "no answer larger than the total". It answers the question of this line most directly, for exactly three kinds. It is my own step, nobody has attacked it.

**(c)** A climb of mine over three real places found nothing. Its control, with only one cancelling pair asked, also found nothing. So it says nothing, and I took it out.
