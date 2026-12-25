# How many signs can there be?

Plus and minus cancel. Could there be a third sign that cancels both?

The question came from an [exploration](S-0001/record.md) of "pleccative" signs, a word from an internet joke of 2026. The rule: equal signs add, different signs cancel, and the larger one keeps the rest. So A5 + B3 = A2, for any number of signs A, B, C. The arithmetic is older: Basrak wrote it down in 2010, and saw its flaw.

**The flaw.** Take A1, B1 and C1.

- (A1 + B1) + C1 = 0 + C1 = C1.
- A1 + (B1 + C1) = A1 + 0 = A1.

Same things, two results. The grouping matters.

## Why two

Let us ask for four things:

1. Each sum has one answer.
2. Grouping is free.
3. Equal signs add their sizes.
4. Everything has an opposite.

Every value is zero, or has one sign and one size. Zero changes nothing. There are finitely many signs, and sizes are whole numbers, fractions or real numbers. Then there are **exactly two signs**, our plus and minus ([finding](../findings/sizes-with-differences-allow-two-signs.md)).

A small piece of the reason: suppose A1 cancels both B1 and C1, in any order. Then B1 = B1 + (A1 + C1) = (B1 + A1) + C1 = C1. So B1 and C1 were the same thing. The full proof excludes any other third sign too.

The sizes matter. If a size is a *pair* of numbers, three signs can obey all four rules. Think of three steps in a plane that lead back to the start.

## What a third sign costs

With single-number sizes as above, a third sign means giving up at least one of the four. For each there is a world that keeps the other three ([proof](S-0003/proof.md), [several answers](S-0008/record.md)).

- **Free grouping.** The rule above, with A1, B1, C1.
- **One answer.** Let two different signs give nothing, or any part of one of them. A1 + B1 can be 0, A1 or B1. Now add C1. Both groupings give the same list: 0, A1, B1, C1.
- **Equal signs that add.** Take the ordinary whole numbers with new names. A: 1, 2, 3, ... B: -1, -3, -5, ... C: -2, -4, -6, ... The size is the place in the list. Grouping is free and all has an opposite. But B1 + B1 is -1 - 1 = -2, and that is C1.
- **An opposite for everything.** Keep plus and minus, and let C swallow them: +5 + C1 = C1. Then C never cancels.

Several answers are costly. Take whole or fractional sizes, free order, and rules 2 to 4. With three or more signs, some sums have two answers almost as far apart as everything that was put in, or even farther ([finding](../findings/three-signs-need-sums-that-are-wide-open.md)). In the rule above, A3 + B2 can be A3 or B2. Counted through zero, these are 5 apart.

## If answers have chances

Suppose each answer comes with a chance. Take exactly three signs and whole sizes. Zero changes nothing, and equal signs surely add. Each sum has finitely many answers, none larger than the total put in. Order and grouping are free, and grouping keeps the chances. **Then at least one sign can never cancel** ([finding](../findings/with-odds-three-signs-cannot-all-cancel.md)). Without chances, all three can.

## Plus, minus and one more

Keep plus and minus exactly as they are. Add one more sign C, with whole sizes. Zero changes nothing, equal signs add, order and grouping are free, and each sum has finitely many possible answers. Four steps:

1. +1 and -1 give 0. So +1 added to (-1 + C1) gives C1.
2. Adding +1 to zero, a plus or a minus never gives a C. So -1 + C1 has sign C. The same holds for +1 + C1.
3. If one of them gave more than C1, the other would have to give less than C1. No such C exists. So both give C1.
4. Suppose some C + y could be 0. Adding +1 changes nothing there, since C swallows it. So +1, +2, +3, ... would be answers too, without end. We excluded that.

So C swallows both and never cancels.

## And nature?

Nothing we did shows a third sign in nature. These come near:

- **Steps of three.** On a clock with three hours, three equal steps bring you back. Genes are read in threes. But there equal steps end in nothing instead of growing. This is known clock arithmetic ([note](LOOKBACK-2.md)).
- **Neutrinos.** For a rare decay, looked for but not seen, the smallest possible "effective mass" is the largest of three parts minus the other two, or zero if that is negative. So a zero could hide three masses. Others have [worked this out fully](S-0002/digger/prior_art2.md).

The theorem does not say how charges in nature must behave. Whether they obey its conditions is a matter of observation.

## Known, not found, open

*Known:* the proof for two signs rests on a lemma of B. H. Neumann (1954). For whole sizes it is a short exercise.

*Not found in our searches:* the price of several answers, and the result with chances. That does not mean new. AI models wrote and checked the proofs; no outside expert has read them.

*Open, with chances:* four or more signs, answers larger than the total, endless lists of answers, sizes that are not whole. *Open without chances:* the price of several answers for real sizes.
