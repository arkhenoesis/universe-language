# Critique of PAGE_signs.md, "How many signs can there be?"

25 December 2026, critic. Written by: anthropic/claude-opus-5-6 (the name the session gives). By hand; no program for the mathematics. A small script only checked that each old text below stands once in the page, and counted words. The page with all changes in place: [page_signs_changed.txt](page_signs_changed.txt), ready to copy. With **all** changes the page has 918 words; now it has 918.

**Verdict.** The mathematics is right. The four examples of the price stand, and so do the four steps. No sentence is false, except one reference that points to the wrong rule (point 1). Four changes are needed, the rest makes the page easier. The sentence on genes should go.

## First reading, as the stranger

Where I stopped, in order:
- "A5": nobody says that this is five units of sign A.
- "Grouping is free": free to do what? Say that brackets may be moved.
- "Everything has an opposite", and later "cancels": when a sum has several answers I do not know what this means.
- The list of prices names in bold what is *lost*. I read "Free grouping. The rule above" as "this one has free grouping", and it has not.
- "Counted through zero": not understood.
- **"In the rule above, A3 + B2 can be A3 or B2." I looked at the rule above and got A1.**
- **Step 3: "the other would have to give less than C1". I do not believe it, since no reason is given.** This is the only proof on the page that I could have followed to its end.
- "Effective mass", "three parts": of what?
- "The theorem does not say how charges ...": which theorem? There were three results.
- "Genes are read in threes. But there equal steps end in nothing": I see no link between the two sentences.

What works: the flaw in two lines, the line that shows B1 = C1, the whole numbers in three lists, and the honest last section.

## Must

**1. The wrong rule.** By the rule at the top, A3 + B2 = A1. The rule with several answers is meant.

Line 38, old:
> In the rule above, A3 + B2 can be A3 or B2. Counted through zero, these are 5 apart.

new:
> By "any part of one of them", A3 + B2 can be A3 or B2. From A3 through zero to B2 is 5 steps, all that was put in.

**2. A condition of the finding is missing.** "Finitely many" is needed for the price: with endlessly many signs there is a world with single answers (S-0008, point 6). The page says it only for the first theorem, and this paragraph starts its own list.

Line 38, old:
> Take whole or fractional sizes, free order, and rules 2 to 4.

new:
> Take finitely many signs, whole or fractional sizes, free order, and rules 2 to 4.

**3. Step 3 gives no reason.** The claim is right. If -1 + C1 holds C(n) and +1 + C1 holds C(m), then +1 + C(n) = (+1 + C1) + C(n-1) holds C(m+n-1). Step 1 says that this is C1. So m + n = 2, and both are 1. A reader cannot find this. The new text shows it with one number. It also says "every answer" in step 2, since a sum may have several, and it says why larger C are swallowed too, which step 4 uses.

Line 48, old:
> 1. +1 and -1 give 0. So +1 added to (-1 + C1) gives C1.
> 2. Adding +1 to zero, a plus or a minus never gives a C. So -1 + C1 has sign C. The same holds for +1 + C1.
> 3. If one of them gave more than C1, the other would have to give less than C1. No such C exists. So both give C1.
> 4. Suppose some C + y could be 0. Adding +1 changes nothing there, since C swallows it. So +1, +2, +3, ... would be answers too, without end. We excluded that.
>
> So C swallows both and never cancels.

new:
> 1. +1 and -1 give 0. So +1 added to (-1 + C1) gives only C1.
> 2. Adding +1 to zero, a plus or a minus never gives a C. So every answer of -1 + C1 has sign C. Likewise +1 + C1.
> 3. Could -1 + C1 give C3? By step 1, +1 + C3 would then be C1. But C3 = C1 + C2, so it is also (+1 + C1) + C2: a C larger than C2. The same for any size above 1, and for +1 + C1. So both give C1, and larger C, sums of C1, stay too.
> 4. Suppose some C + y could be 0. Adding +1 changes nothing there. So +1, +2, +3, ... would be answers too, without end. We excluded that.
>
> So C swallows both and never cancels.

**4. "Opposite" and "cancel" change their meaning** when sums have several answers. Then they mean "0 is *one* of the answers". The second and third finding say so, the page does not.

Line 21, old:
> 4. Everything has an opposite.

new:
> 4. Everything has an opposite: a partner with which it can give 0.

Line 42, old:
> **Then at least one sign can never cancel** ([finding]

new:
> **Then at least one sign can never cancel:** no sum with it can give 0 ([finding]

## Should

**5. Sizes above zero.** Without this, A0 and B0 are allowed. And it must be *all* whole numbers, or all fractions, or all real numbers: with only some of them, differences may be missing, and then a third sign is possible.

Line 23, old:
> Every value is zero, or has one sign and one size. Zero changes nothing. There are finitely many signs, and sizes are whole numbers, fractions or real numbers.

new:
> Every value is zero, or has one sign and one size above zero. Zero changes nothing. There are finitely many signs. Sizes are all whole numbers, all fractions or all real numbers.

**6. The notation and "free grouping".** Also: Basrak wrote that the sum is not associative. He did not call it a flaw.

Line 5, old:
> The rule: equal signs add, different signs cancel, and the larger one keeps the rest. So A5 + B3 = A2, for any number of signs A, B, C. The arithmetic is older: Basrak wrote it down in 2010, and saw its flaw.

new:
> A5 means five units of sign A. The rule: equal signs add, different signs cancel, and the larger one keeps the rest. So A5 + B3 = A2, for any number of signs. The arithmetic is older: Basrak wrote it down in 2010, and noted that grouping matters.

Line 19, old:
> 2. Grouping is free.

new:
> 2. Grouping is free: brackets may be moved.

**7. The bold words should describe the new arithmetic, not the rule it breaks.**

Line 31, old:
> With single-number sizes as above, a third sign means giving up at least one of the four.

new:
> With sizes as above, a third sign means giving up at least one of the four.

Line 31, old:
> For each there is a world that keeps the other three

new:
> For each there is a made-up arithmetic that keeps the other three

Line 33, old:
> - **Free grouping.** The rule above, with A1, B1, C1.

new:
> - **No free grouping.** The first rule on this page.

Line 34, old:
> - **One answer.** Let two different signs give nothing, or any part of one of them. A1 + B1 can be 0, A1 or B1.

new:
> - **Several answers.** Let two different signs give nothing, or any part of one of them. A1 + B1 can be 0, A1 or B1.

Line 35, old:
> - **Equal signs that add.**

new:
> - **Equal signs that do not add.**

Line 35, old:
> Grouping is free and all has an opposite. But B1 + B1 is -1 - 1 = -2, and that is C1.

new:
> Grouping is free and everything has an opposite. But B1 + B1 is -1 - 1 = -2. That is C1, not B2.

Line 36, old:
> - **An opposite for everything.**

new:
> - **A sign without opposite.**

Line 36, old:
> Keep plus and minus, and let C swallow them: +5 + C1 = C1. Then C never cancels.

new:
> Let C swallow plus and minus: +5 + C1 = C1.

**8. The genes: cut.** The sentence has no source here. Its link goes to our own look back, which has none either. The fact is right: Crick, Barnett, Brenner and Watts-Tobin, Nature 192, 1227 (1961), found that three added letters can repair a reading that one spoils. (I saw this in a search summary only: [Wikipedia](https://en.wikipedia.org/wiki/Crick,_Brenner_et_al._experiment), [NLM](https://profiles.nlm.nih.gov/spotlight/sc/feature/deciphering).) But it does not "come near" a third sign. There are two signs, a letter more and a letter less, and three equal ones make nothing. It is a clock, as the page itself says. A clock is not nature either, so the whole point can go. If you want to keep it, take: "Genes are read three letters at a time: one extra letter spoils the reading, three can repair it (Crick and others, 1961)."

**The neutrinos: keep,** in plain words. The mathematics is right (smallest value of a sum of three arrows).

Line 57, old:
> These come near:
>
> - **Steps of three.** On a clock with three hours, three equal steps bring you back. Genes are read in threes. But there equal steps end in nothing instead of growing. This is known clock arithmetic ([note](LOOKBACK-2.md)).
> - **Neutrinos.** For a rare decay, looked for but not seen, the smallest possible "effective mass" is the largest of three parts minus the other two, or zero if that is negative. So a zero could hide three masses.

new:
> One case comes near. In a rare decay, looked for but not seen, three neutrino masses may partly cancel. The least that can remain is the largest of three parts minus the other two, or zero if that is negative. So a zero could hide three masses.

**9. "The theorem".** Three results stand above it, and none is about nature.

Line 62, old:
> The theorem does not say how charges in nature must behave. Whether they obey its conditions is a matter of observation.

new:
> No proof here says how charges in nature must behave.

## Credit

**10. Basrak 2010: fair** (equation 4; the audit of our sources found it right). Only "flaw" is ours, see point 6.

**11. Neumann 1954: fair, one word.** "Lemma" is not explained. We know the lemma only as he quotes it himself; the finding says so, and a page for readers need not. "Short exercise" is right: it follows from his Theorem 6.3.

Line 66, old:
> *Known:* the proof for two signs rests on a lemma of B. H. Neumann (1954). For whole sizes it is a short exercise.

new:
> *Known:* the proof for two signs rests on a theorem of B. H. Neumann (1954). For whole sizes it is a short exercise.

**12. SHOULD: one name is missing.** That three signs which cancel together need a plane is the idea of T. Golden. Our finding credits it, the page does not.

Line 27, old:
> The sizes matter. If a size is a *pair* of numbers, three signs can obey all four rules. Think of three steps in a plane that lead back to the start.

new:
> But if a size is a *pair* of numbers, three signs can obey all four rules. Think of three steps in a plane that lead back to the start (close to T. Golden's "polysign numbers").

**13. REMARK.** "Not found in our searches" does not name the four steps. In the digger's pages for S-0008 I found no search for them. If asked, say: not searched for.

## Shorter, to pay for the words above

None of these changes the meaning.

Line 12, old:
> Same things, two results. The grouping matters.

new:
> Two results.

Line 25, old:
> So B1 and C1 were the same thing. The full proof excludes any other third sign too.

new:
> So B1 and C1 are the same. The full proof excludes every other third sign.

Line 42, old:
> Suppose each answer comes with a chance. Take exactly three signs and whole sizes.

new:
> Let each answer have a chance. Take exactly three signs and whole sizes.

Line 46, old:
> Keep plus and minus exactly as they are. Add one more sign C, with whole sizes.

new:
> Keep plus and minus as they are. Add one sign C, with whole sizes.

Line 16, old:
> Let us ask for four things:

new:
> We ask four things:

Line 42, old:
> Each sum has finitely many answers, none larger than the total put in.

new:
> Each sum has finitely many answers, none larger than the total.

Line 35, old:
> Take the ordinary whole numbers with new names.

new:
> Rename the whole numbers.

Line 34, old:
> Now add C1. Both groupings give the same list: 0, A1, B1, C1.

new:
> With C1 added, both groupings give the same list: 0, A1, B1, C1.

Line 7, old:
> **The flaw.** Take A1, B1 and C1.

new:
> **The flaw.**

Line 46, old:
>  Four steps:
>
> 1.

new:
>
>
> 1.

Line 5, old:
> a word from an internet joke of 2026.

new:
> a word from an internet joke.

Line 25, old:
> A small piece of the reason: suppose A1 cancels both B1 and C1, in any order. Then B1

new:
> A piece of the reason: if A1 cancels both B1 and C1, in any order, then B1

Line 46, old:
> free, and each sum has finitely many possible answers.

new:
> free, and each sum has finitely many answers.

Line 60, old:
> [worked this out fully]

new:
> [worked this out]

## Checked by hand

| Sentence | Result |
| --- | --- |
| The flaw | right |
| B1 = B1 + (A1 + C1) = (B1 + A1) + C1 = C1 | right; uses A1 + C1 = 0 and B1 + A1 = 0, so "in any order" is needed and stands there |
| Several answers: 0, A1, B1, C1 both ways | right. Left: C1, or A1 + C1, or B1 + C1. Right: A1, or A1 + B1, or A1 + C1. Rules 2 to 4 hold |
| Whole numbers in three lists | right. Every whole number except 0 stands in exactly one list, once. Adding is the ordinary one, so grouping is free and each sum has one answer. Opposites: A1 and B1, A3 and B2, A2 and C1. A adds its sizes. B1 + B1 = -2 = C1 where rule 3 asks for B2; C1 + C1 = -4 = C2 is as asked. So only rule 3 breaks, and only for B |
| C swallows plus and minus | right. (+5 + -5) + C1 = C1 = +5 + (-5 + C1); (+5 + C1) + C1 = C2 both ways |
| "Almost as far apart as everything that was put in, or even farther" | as strong as the finding, not stronger. 5 of 5 in the example is right |
| With chances | all conditions of the finding are there: three signs, whole sizes, finite lists, 0, equal signs surely, order, grouping with chances, no answer above the total |
| "Without chances, all three can" | right, by the rule with several answers; it keeps all other conditions |
| Four steps | right. Chances and a limit on the size are not used, and the page does not ask for them |
| Last section, open questions | agree with the two findings |

**Not checked:** Basrak's and Neumann's papers were not opened again; I rely on our audit of sources. One web search, for Crick 1961.
