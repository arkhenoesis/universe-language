# How many signs can there be?

Plus and minus cancel. Could there be a third sign that cancels both?

The question came from an [exploration](S-0001/record.md) of "pleccative" signs, a word from an internet joke. A5 means five units of sign A. The rule: equal signs add, different signs cancel, and the larger one keeps the rest. So A5 + B3 = A2, for any number of signs. The arithmetic is older: Basrak wrote it down in 2010, and noted that grouping matters.

**The flaw.**

- (A1 + B1) + C1 = 0 + C1 = C1.
- A1 + (B1 + C1) = A1 + 0 = A1.

Two results.

## Why two

We ask four things:

1. Each sum has one answer.
2. Grouping is free: brackets may be moved.
3. Equal signs add their sizes.
4. Everything has an opposite: a partner with which it can give 0.

Every value is zero, or has one sign and one size above zero. Zero changes nothing. There are finitely many signs. Sizes are all whole numbers, all fractions or all real numbers. Then there are **exactly two signs**, our plus and minus ([finding](../findings/sizes-with-differences-allow-two-signs.md)).

A piece of the reason: if A1 cancels both B1 and C1, in any order, then B1 = B1 + (A1 + C1) = (B1 + A1) + C1 = C1. So B1 and C1 are the same. The full proof excludes every other third sign.

But if a size is a *pair* of numbers, three signs can obey all four rules. Think of three steps in a plane that lead back to the start (close to T. Golden's "polysign numbers").

## What a third sign costs

With sizes as above, a third sign means giving up at least one of the four. For each there is a made-up arithmetic that keeps the other three ([proof](S-0003/proof.md), [several answers](S-0008/record.md)).

- **No free grouping.** The first rule on this page.
- **Several answers.** Let two different signs give nothing, or any part of one of them. A1 + B1 can be 0, A1 or B1. With C1 added, both groupings give the same list: 0, A1, B1, C1.
- **Equal signs that do not add.** Rename the whole numbers. A: 1, 2, 3, ... B: -1, -3, -5, ... C: -2, -4, -6, ... The size is the place in the list. Grouping is free and everything has an opposite. But B1 + B1 is -1 - 1 = -2. That is C1, not B2.
- **A sign without opposite.** Let C swallow plus and minus: +5 + C1 = C1.

Several answers are costly. Take finitely many signs, whole or fractional sizes, free order, and rules 2 to 4. With three or more signs, some sums have two answers almost as far apart as everything that was put in, or even farther ([finding](../findings/three-signs-need-sums-that-are-wide-open.md)). By "any part of one of them", A3 + B2 can be A3 or B2. From A3 through zero to B2 is 5 steps, all that was put in.

## If answers have chances

Let each answer have a chance. Take exactly three signs and whole sizes. Zero changes nothing, and equal signs surely add. Each sum has finitely many answers, none larger than the total. Order and grouping are free, and grouping keeps the chances. **Then at least one sign can never cancel:** no sum with it can give 0 ([finding](../findings/with-odds-three-signs-cannot-all-cancel.md)). Without chances, all three can.

## Plus, minus and one more

Keep plus and minus as they are. Add one sign C, with whole sizes. Zero changes nothing, equal signs add, order and grouping are free, and each sum has finitely many answers.

1. +1 and -1 give 0. So +1 added to (-1 + C1) gives only C1.
2. Adding +1 to zero, a plus or a minus never gives a C. So every answer of -1 + C1 has sign C. Likewise +1 + C1.
3. Could -1 + C1 give C3? By step 1, +1 + C3 would then be C1. But C3 = C1 + C2, so it is also (+1 + C1) + C2: a C larger than C2. The same for any size above 1, and for +1 + C1. So both give C1, and larger C, sums of C1, stay too.
4. Suppose some C + y could be 0. Adding +1 changes nothing there. So +1, +2, +3, ... would be answers too, without end. We excluded that.

So C swallows both and never cancels.

## And nature?

Nothing we did shows a third sign in nature. One case comes near. In a rare decay, looked for but not seen, three neutrino masses may partly cancel. The least that can remain is the largest of three parts minus the other two, or zero if that is negative. So a zero could hide three masses. Others have [worked this out](S-0002/digger/prior_art2.md).

No proof here says how charges in nature must behave.

## Known, not found, open

*Known:* the proof for two signs rests on a theorem of B. H. Neumann (1954). For whole sizes it is a short exercise.

*Not found in our searches:* the price of several answers, and the result with chances. That does not mean new. AI models wrote and checked the proofs; no outside expert has read them.

*Open, with chances:* four or more signs, answers larger than the total, endless lists of answers, sizes that are not whole. *Open without chances:* the price of several answers for real sizes.
