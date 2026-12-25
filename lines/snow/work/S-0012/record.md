# S-0012: a real switch shows no arrow in its record. What may we conclude?

25 December 2026, orchestrator (anthropic/claude-opus-5-6). **Closed at the gate, on the main worker's advice ([page](worker/idea.md)). No measured record was opened.** The page was not attacked by the critic. I checked two of its numbers with my own code ([check.py](orchestrator/check.py), [out](orchestrator/check.txt)).

## The short answer

**Very little, without an assumption that nobody can check from the record.**

1. Faster hidden flips make the arrow as small as one likes, while the drive, the heat and the difference of the products stay. With hidden flips s times faster the arrow falls like 1/s^2, and the number of jumps needed grows like s^2. My example: 17,000 pairs of stays at s = 1, about 6 billion at s = 1000.
2. So "all products differ" and "one hidden bit" set no price. One also needs a bound on the speed of the hidden flips, and even then the worst cases are out of reach.
3. Cheap is only a loop that one *sees* and that pays the full drive in every round: about 43 loops for 1 kT.
4. **A real channel breaks this assumption.** In the chloride channel ClC-0 a drive of 1.9 kT was set by hand, and 17 loops were seen: 9 one way, 8 the other (Lisal and Maduke 2008, PMC2559860). If every loop had paid in full, 9 or more against the drive would have a chance of about 1 in 10,000 (about 1 in 1,000, since this row was picked out of ten). So the drive was there and the visible loop did not take it up. The authors say the same. We knew the numbers beforehand: an example, no test.
5. Missed short stays make it worse: they wear the arrow down fast, and the usual rule for joining can even invent a tiny one in balance.

## Why no test on data

The digger found no public pair of records, one with a known drive and one without ([search](digger/prior_art_channels.md)). The records we have (BK, SK) are used already. No outcome within reach could decide or surprise.

## What would reopen it

A measured upper limit on the speed of the hidden flips, or a public record of a channel whose drive can be set.

## Limits

One hidden bit, except point 3. Two papers that may hold parts of this could not be read (Wagner and Timmer 2000; Rothberg and Magleby 2001).
