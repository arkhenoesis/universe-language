# S-0033, choice: does "no direction" mean "the fuel is not used"?

25 December 2026, main worker (anthropic/claude-opus-5-6). **Go, small, with a lock before two printed tables are opened.** Not attacked yet.

## Candidates

| Candidate | Where it died |
| --- | --- |
| Ion channels with a known drive | no public pair of records; S-0012 used the printed tables |
| Switches with fuel by design (GTP switches, phosphate on and off, blinking dots) | nobody says "in balance" there (from memory) |
| A page for a stranger: five contacts on a sheet (S-0009) | the law is proved; a break would only show a bad contact |
| Sums that close although two errors cancel (sea level) | specialists do it (from memory) |
| **The protein Hsp90** | **alive** |

Our claims hold nothing on Hsp90.

## The case

Hsp90 opens and closes and burns ATP. Schmid, Götz and Hugel (2016, arXiv 1605.08612) fitted four states in a ring: two open (0, 1), two closed (2, 3). With ATP they print an arrow of 0.9 ± 0.9 kT per round; with the helper Aha1, which speeds up the burning more than tenfold, -0.4 ± 1.2 kT. One ATP gives about 30. They conclude that the burning is not coupled to the opening and closing.

Their simulations let the ATP drive the molecule *around the ring*. But the molecule also opens and closes without ATP. So a way without fuel exists beside any way with fuel: the gap of S-0032.

## Exact question

**For each printed condition: could all the ATP that is burnt go through the visible jumps, and the arrow still stay inside the printed error?**

If a driven way carries the flow J on an edge with total flow F, and all else is passive, the arrow is only -ln(1 - J/F), not 30 kT.

## The killing step, done

Rates read from their figure 4F, by pixel (**all numbers unchecked**; [script](kill_step.py), [output](kill_step.txt)).

| Per dimer and minute, only ATP | |
| --- | --- |
| closings | 1.9 (1.1 to 3.2) |
| ATP that can hide on the edge 1-2 below 0.9 kT | 1.1 (0.6 to 1.8) |
| net flow around the ring | 0.04 (at most 0.17) |
| ATP burnt | **about 0.2 to 1, my guess** |

The guess rests on 0.2 at 25 °C in one paper and 1.3 at 37 °C in another (both perhaps per head).

- **Around the ring:** the printed silence speaks against full coupling. The authors are right.
- **Through the edge 1-2:** 0.4 ATP per minute makes an arrow of 0.25 kT. The error is 0.9. The silence says nothing.
- **With Aha1:** burning rises about 17-fold (37 °C), to perhaps 3 to 17. If closings stay near 2, most ATP cannot go through them. Then the authors are right, but by *counting*, not by the arrow.

So it lives, and both sides can win. Weak point: the smallest rate (0 to 3) cannot be read. I took a value that gives the printed 0.9, so that agreement is no check.

## Next

1. **Lock**, for each condition: C = closings per minute; R = C (1 - exp(-(|arrow| + 2 errors))); A = ATP per dimer and minute, brought to the same temperature with a stated range.
   - all of A below R: "the silence does not exclude full coupling";
   - all of A above 2C (two heads for each closing): "most fuel burns without a visible closing";
   - else "cannot tell".
2. Then open the tables of fitted rates (supplements of 2020 and 2024) once. **I have not opened them.**

## What would prove us wrong

A above 2C without Aha1 too. Then the printed conclusion stands, by counting.

## The serious rival

"The burning happens in the closed state and moves nothing we see." For it: closing is not faster with ATP than with ADP or without both, and opening is slower.

## Strongest reasons against

1. The authors may mean only "no direction". The 2024 paper calls its arrow a lower bound itself. Then we correct only a word.
2. Burning was mostly measured at 37 °C, jumps at 21 °C. Every answer may become "cannot tell".

## In print

12 look-ups. Searches: 5 (summaries). 2016 paper: full text extracted, not all read, figures seen. 2024 paper, 2020 paper (PMC7375816), Schulze 2016 (PMC4955915): parts, through a reading tool. Three requests gave nothing. That parallel ways hide heat is known. This count for Hsp90: not found, in one search; the digger must search again.

## For the owner

There is a small protein in every cell that opens and closes like a pair of tongs. It burns fuel. Researchers filmed it and saw no preferred direction. They concluded: the fuel has nothing to do with opening and closing.

We found a gap of this kind in our own work last time. If the tongs can close in two ways, one with fuel and one without, fuel can be used and the film shows no direction.

A first rough count says: without a helper protein, all the fuel could be hidden in this way. With the helper there may be too much fuel for that, and then the researchers are right.

Next we fix the rule, then we look at two printed tables. It may end with "cannot tell", because fuel and film were measured at different temperatures. No contact with anybody, no cost.
