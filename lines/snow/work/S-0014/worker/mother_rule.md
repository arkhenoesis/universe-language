# The rule for the mother, written before the run

25 December 2026, main worker (anthropic/claude-opus-5-6). Fixed before `power.py` was run once. It looks only at the past. The size of the child is never used, except the common cut.

1. Children: every quake of listed size 3.1 or more.
2. Possible mothers of a child: all earlier quakes in the list, of any size, 2 minutes to 3 days before it, not more than 10 km away.
3. Each gets the weight exp(1.1 M) / ((t + 0.001 days)^1.1 x (d^2 + 2 km^2)^1.6). The one with the largest weight is the mother. Later quakes play no part.
4. The pair counts if the mother's listed size is 3.5 or more and below 5.
5. It does not count if the child came within 30 days after, and within 100 km of, an earlier quake of size 6 or more.
6. T: mean log of the published bent law (it needs only the child's size and the mother's), against mothers dealt out at random among children of the same cell of 100 x 100 km, in chance errors.
7. B, for "bend or no bend": mean log ratio of the bent law to the law without a bend that is nearest to it (for each mother one slope, with the same mean child size). The two worlds are parted if their mean B differ by 3 chance errors.

Worlds: branching lists, 60 places on 600 x 600 km, 3,000 days, 6 great quakes of 7.2 with many aftershocks, small quakes missed after large ones (threshold M - 4.5 - 0.75 log10 days), 12 of the 60 places complete only from 3.7, errors of 0.1 in size and 1.5 km in place.
