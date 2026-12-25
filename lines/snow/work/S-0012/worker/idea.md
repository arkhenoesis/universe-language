# Gate page: "A real switch shows no arrow in its record. What may we conclude?" My advice: no iteration on data

25 December 2026, main worker (anthropic/claude-opus-5-6). Not attacked. Invented machines only; no measured record opened. Uses the digger's page ([prior_art_channels.md](../digger/prior_art_channels.md)). Scripts and outputs: `scripts/`. "By hand" and "by computer" are marked.

**In short**
- Without an assumption: nothing about the heat, however long the record.
- "All products differ" and "one hidden bit" are **not enough** for any price. Fast hidden flips make the arrow as small as wished at fixed drive and fixed heat.
- With all rates kept inside a box there is a price, but the worst case is out of reach (from 20,000 to more than 10^14 jumps), and nobody knows the box of a real channel.
- Only a *visible* loop that pays the full drive in every round is cheap: 43 loops for 1 kT. **And there nature has already said no:** the chloride channel ClC-0 was silent at a known drive of 1.9 kT, with enough loops to notice.
- Dead time is an enemy, not a friend.

**Words.** Jump = one opening or closing. Drive A = heat per round of the loop, in kT. Heat per jump = drive x rounds per jump. Arrow = nats per jump by which the law of two neighbouring stays differs from the same read backwards. J, u, d as in S-0011; F = jumps up per time.

## 1. How long must one watch?

**By hand, exact, one hidden bit.** The chance density of "stay t at 0, then s at 1", minus that of "stay s at 1, then t at 0", is

  **- (J/F) (u_0 d_0 - u_1 d_1) phi_1(s) phi_0(t)**,  phi(s) = (l e^(-l s) - m e^(-m s))/(l - m), with l, m the two rates in the law of the stays.

*Why:* both orders have the same law of single stays. So the difference has no sum over s and none over t. With two exponentials only one such shape exists, and the three-jump formula of S-0011 fixes its size. This is our old clue K-0286 (case 2) in another form, so **not new even with us**.

The arrow goes with the *square*: (loops per jump)^2 x (difference of products)^2 x shape. Near balance the heat per jump also goes with J^2. So

  **jumps for 3 errors = 18/arrow, roughly C / (heat per jump x q^2)**, q = difference of the products / their mean.

By computer, 3,000 random machines: C = 6,000 in the middle, 1,900 to 28,000 for 80 percent. This is for the best possible use of the record, with the true law known. 12 machines simulated (300 records each): the errors reached agree with the formula within 30 percent, and pairs of neighbouring stays hold nearly the whole arrow (one case of 12: 60 percent).

| heat per jump | q 0.1 to 0.3 | q 0.7 to 1.5 |
| --- | --- | --- |
| 0.03 to 0.1 kT | 2.6 million | 98,000 |
| 0.3 to 1 kT | 520,000 | 14,000 |
| 1 to 3 kT | 360,000 | 9,600 |

(Middle values; the spread is a factor of 3 to 5 each way.)

## 2. The price list

**Is "products differ" or "one hidden bit" enough? No (by hand, checked).** Hidden flips s times faster: phi lives only for a time 1/s, so the arrow falls like 1/s^2. Drive, heat and products stay.

| hidden flips x | drive per loop | heat per jump | jumps needed |
| --- | --- | --- | --- |
| 1 | 3.2 kT | 0.69 | 8,800 |
| 10 | 3.2 | 0.97 | 370,000 |
| 100 | 3.2 | 1.01 | 34 million |
| 1000 | 3.2 | 1.01 | 3 billion |

Very slow flips are no help either: rounds of the loop become rare, and with them the heat. So a price needs a bound on the speed as well, from both sides.

**With a box:** one hidden bit; largest over smallest of all eight rates at most R; q at least as stated; drive at least A. "Worst" is the worst machine my search found; the true worst is at least that bad. "Middle" is for rates drawn at random inside the box. That is one more assumption.

| R | q | A = 1 kT: worst / middle | A = 5 kT: worst / middle | A = 20 kT: worst |
| --- | --- | --- | --- | --- |
| 10 | 0.2 | 2e7 / 3e4 | 4e5 / few cases | does not fit in the box |
| 10 | 1 | 3e6 / 1e4 | 2e4 / few cases | does not fit |
| 100 | 0.2 | 3e10 / 2e4 | 1e8 / 7e3 | does not fit |
| 100 | 1 | 7e9 / 1e4 | 9e6 / 3e3 | does not fit |
| 1000 | 0.2 | 3e14 / 4e4 | 3e10 / 1e4 | 2e8 |
| 1000 | 1 | 6e13 / 2e4 | 8e10 / 6e3 | 4e6 |

One bit in a box of width R can carry at most 4 ln R.

**So the list is empty in practice for open/shut records.** The number depends on the box and on q, by up to ten powers of ten, and neither can be known from the record. Only "a typical random machine" is cheap, and that is a prior, not a finding.

**Visible loop, every round pays the full drive** (exact counting, 3 errors):

| drive | loops to see the arrow, even chance | 9 in 10 | an even split excludes the drive from |
| --- | --- | --- | --- |
| 0.5 kT | 152 | 306 | 156 loops |
| 1 kT | 43 | 85 | 42 |
| 1.9 kT | 17 | 29 | 14 |
| 2.7 kT | 10 | 17 | 8 |
| 5 kT and more | 10 | 10 | 4 or fewer |

## 3. Checked on nature: ClC-0 (printed table of Lisal and Maduke 2008, PMC2559860; numbers known before, so an example, not a test)

- Drive -6.7 kJ/mol = 2.7 kT. The list asks for 10 to 17 loops. They had 113: 106 against 7, as full pay predicts (15 to 1).
- Drive +4.6 kJ/mol = 1.9 kT. The list asks for **17 loops for an even chance, 29 for a good one.** They had 17: 9 against 8. So one could not count on seeing it. But 14 loops split evenly already exclude full pay: 8 or fewer of 17 has chance 1 in 9,000 (about 1 in 1,000, since I pick one of ten settings).
- So the silence is mostly not lack of loops. **The drive was there and the loop did not take it.** The authors say the same: with the proton drive turned round, the arrow "simply faded away"; the channel then lets protons in without coupling them to the gate.
- This is a real switch with a known drive and a silent record. It breaks "the drive goes through the visible loop", the one assumption that would have been cheap.

## 4. Missed jumps

**By hand.** "Joining is the same forwards and backwards" holds **only if the rule for joining is**. If a row of short stays between two long ones is shared half and half, a record without an arrow stays without one, in balance and in the blind engine. With such a rule joining can only shrink an arrow, never create one.
**The usual rule is not of this kind:** the level changes when a long enough stay *begins*. Read backwards, the short rows go to the other neighbour. So it can invent an arrow in a balanced switch. Not in a memoryless one (its stays are independent).

**By computer** (Laplace sums, no simulation; lower bounds; dead time in units of the mean stay; 400 machines each):

| dead time | false arrow in balance: middle / largest | arrow left in driven machines: 10 / 50 / 90 percent |
| --- | --- | --- |
| 0.05 | 1e-11 / 3e-7 | 0.15 / 0.46 / 0.75 |
| 0.1 | 2e-10 / 3e-6 | 0.02 / 0.20 / 0.54 |
| 0.2 | 2e-9 / 8e-6 | 0.0003 / 0.03 / 0.26 |
| 0.5 | 5e-9 / 4e-5 | 0 / 0.0002 / 0.01 |

- **A driven switch loses its arrow fast.** A dead time of one tenth of a mean stay costs a factor of 5 in jumps, one fifth a factor of 30. The arrow sits in the short stays.
- The false arrow is real but tiny. A climb for the worst balanced machine gave 1.2e-3: fooled after 14,000 jumps. It needs an extreme machine.
- A blind engine gains nothing useful: at most 4e-5 at a dead time of one mean stay.
- A simulated check with both rules on 21 machines agrees within its error (3e-5 for most, up to 4e-4 where few stays are left).

## 5. Two tests on one record

Stay times: in balance their law is a mix of falling exponentials with weights 0 or more. Share of random driven machines found at 3 errors, best possible use, no dead time:

| heat per jump | 10,000 jumps: arrow / stays / either | 100,000 jumps |
| --- | --- | --- |
| 0.01 to 0.1 | 10 / 0 / 10 % | 48 / 0 / 48 % |
| 0.1 to 0.5 | 31 / 4 / 35 | 71 / 37 / 82 |
| 0.5 to 1.5 | 48 / 61 / 82 | 82 / 77 / 94 |
| above 1.5 | 49 / 91 / 97 | 84 / 94 / 99 |

- **Weak drive: the arrow is better. Strong drive: the stays are better, and already with 1,000 jumps** (74 against 10 percent above 1.5 kT). They complement each other.
- With equal products the arrow finds 0 and the stays 70 percent (0.5 to 1.5 kT, 10,000 jumps).
- This fits what is in print: CFTR was caught by the peak in its burst lengths with 1,441 bursts.
- The numbers for stays are a little too low (safe bounds). Both tests are given the true law; real ones do worse. "Random" means rates spread by a factor e around 1. Another spread gives other shares.
- *Open:* how a dead time bends the stay law for hidden states. For a memoryless switch I found no false alarm.

## 6. What would each outcome say?

| Outcome on a real open/shut record | What we could say | Surprise? |
| --- | --- | --- |
| no arrow, stays fine | "arrow below x". Nothing on heat | no; found many times since 1985 |
| arrow | driven, *or* joining rule, filter, drift | only in a channel without known fuel. BK (216,716 pairs) and 31 SK records are already looked at |
| stays with a negative weight | driven, or the fit | known for CFTR |
| driven channel, silent | drive not taken up, or hidden | already printed: ClC-0, KATP |

The one outcome that could surprise, an arrow in a channel without known fuel, was looked for in the best public data, by us and others. No public record of a driven channel exists beside it.

**Strongest rival:** "All this is known: Song and Magleby tested, Wagner and Timmer 2000 and Rothberg and Magleby 2001 discussed the power." We could not read the last two. They may hold parts 1 and 5.

**What would prove me wrong:** (i) an assumption that can be checked from outside and gives a finite price, for instance a measured upper limit on the speed of all hidden flips; (ii) a public record of a channel with a dial for the drive; (iii) a hole in "1/s^2".

## Advice

**No iteration.** No outcome on the data within reach could decide or surprise, and the price list for open/shut records is empty without numbers that nobody has. That is the answer to the title question, and it can be written down as a short negative result:

> "A silent open/shut record limits its arrow, not the heat. Even with one hidden bit and clearly different products, no number of jumps excludes a given drive, unless the speed of the hidden flips is bounded. Where the loop is visible and pays in full, a few dozen loops are enough; but in ClC-0 a known drive of 1.9 kT was not taken up."

Worth keeping for others: the table of dead times (check it before any arrow test), and "use both tests".

## Limits

One hidden bit throughout (parts 1, 2, 4, 5). Endless rest, no drift, no filter, no misreading. The arrow is that of neighbouring stays. The search for the worst machine is short. About 12 minutes of computing in all. In part 4 the losses compare lower bounds with lower bounds.
