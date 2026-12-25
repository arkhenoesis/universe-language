# DRAFT, not locked: is the near zero of G and C on one DNA strand kept, or does it just happen?

Main worker, 25 December 2026 (anthropic/claude-opus-5-6). For the critic. **No real genome, no SkewDB and no plot of lean against arm length was opened.** Idea and bets: [account_or_habit.md](creative/account_or_habit.md). Traps: [prior_art_dna_zero.md](digger/prior_art_dna_zero.md). [memory] = not looked up.

## Question and rivals

Bacterial DNA is a ring, copied from the start (gene dnaA) along two arms to the end (site dif). Each arm leans to G or C, in opposite ways, and the sum is nearly zero.
- **Account:** a shorter arm leans more, so that the sum stays zero.
- **Habit:** each arm leans by its own local cause.
- **Rivals that look like an account:** a lean that falls with distance, pieces that moved, wrong marks, copying machines that meet inside the long arm, a short arm richer in genes.

With w = (L1 - L2)/(L1 + L2) for the lengths and u = (l1 - l2)/(l1 + l2) for the leans: **an account gives exactly u = -w, slope -1; a habit gives slope 0.** This form replaces the logarithms: it still works when one lean reads near or below zero.

## The readings, and what invented rings say about them

Code: [rings.py](worker/scripts/rings.py). All sizes of noise are my guesses. 300 rings per world, long arm 55 to 69 percent of the ring; chance about 0.05 to 0.1 ([rings_look.txt](worker/scripts/rings_look.txt)).

| World | Middle halves | Same distance from the start | Small pieces, same distance | **S** | **E** |
| --- | --- | --- | --- | --- | --- |
| habit | 0.08 | 0.12 | 0.01 | 0.02 | 0.02 |
| **account** | -0.99 | -1.04 | -0.94 | **-1.07** | **-1.04** |
| falls by half with distance from the start | -0.26 | 0.02 | 0.01 | 0.00 | -0.76 |
| falls by half with distance from the end | -0.30 | **-0.77** | **-0.58** | -0.76 | 0.05 |
| pieces moved, spread over the arm | **-0.81** | **-0.61** | 0.00 | -0.05 | -0.02 |
| wrong marks | 0.12 | 0.13 | 0.05 | 0.10 | 0.03 |
| machines meet inside the long arm | -0.02 | 0.05 | -0.03 | -0.02 | 0.06 |
| short arm richer in genes | **-1.62** | **-1.53** | **-1.21** | 0.10 | 0.01 |

**The three planned readings are not enough:** genes fool all three, and a fall from the end fools the last one. So the verdict uses two better ones:
- **S:** the size of the lean in pieces of 20,000 letters, whatever its sign, from a quarter to three quarters of the *short* arm, counted from the **start** in both arms. The own lean of genes is taken out first. It is read from the two gene directions *inside* the same piece, so turned pieces do not disturb it. The size comes from a fit that allows turned pieces.
- **E:** the same, counted from the **end**.

Every rival in the table is near 0 in at least one of the two. Only the account is near -1 in both.

**Trap 3 of the digger:** the thought holds. S ends at three quarters of the short arm, below half of the ring, so the meeting machines do not reach it (slope -0.02). E does reach that part, but sees only sizes (0.06).

**How much of a true -1 is left in small pieces?** ([rings_noise.txt](worker/scripts/rings_noise.txt), 200 rings each)

| Lean (share of all G and C) | plain middle value of the sizes | S | E |
| --- | --- | --- | --- |
| 0.05 | -0.95 | -1.10 | -1.17 |
| 0.03 | -0.74 | -1.04 | -1.04 |
| 0.02 | -0.55 | -0.87 | -0.78 |
| 0.01 | **-0.12** | **-0.26** | **-0.22** |
| 0.03, local ups and downs doubled | -0.22 | -0.65 | -0.59 |

So the plain reading loses half at a lean of 0.02. The fit loses about a fifth at 0.02 and three quarters at 0.01. **Weak rings turn an account into a seeming habit and must stay out.** With "mean lean at least 0.02" the account reads -1.03 and -1.04 where all rings gave -0.75 and -0.83 ([rings_gate.txt](worker/scripts/rings_gate.txt)). A habit is not bent by this rule. With ups and downs doubled the rule brings the account only to -0.76.

## Verdict, borders fixed beforehand

Slope: line through 0 with the least sum of misfits (not squared), so a few wild rings do not matter. Range: 95 percent, by drawing rings anew.

- **ACCOUNT:** the ranges of S and of E both lie below -0.5.
- **NO ACCOUNT:** the range of S or of E lies above -0.5. If both slopes are also within 0.25 of zero, we say "habit".
- **UNDECIDED:** anything else.

How often this rule speaks, in 40 invented samples each ([rings_verdict.txt](worker/scripts/rings_verdict.txt)):

| World | 40 rings | 100 rings | 200 rings |
| --- | --- | --- | --- |
| account: ACCOUNT | 100 % | 100 % | 100 % |
| habit: NO ACCOUNT | 100 % | 100 % | 100 % |
| the other rivals of the table: NO ACCOUNT | 88 to 100 % | 100 % | 100 % |
| long arm only 52 to 60 percent, account: ACCOUNT | 72 % | 100 % | 100 % |
| the same, habit and rivals: NO ACCOUNT | 52 to 100 % | 90 to 100 % | 100 % |
| everything noisier, account | 0 % | 2 % | 0 % |
| everything noisier, habit: NO ACCOUNT | 72 % | 98 % | 100 % |

These runs left out rings below 0.01, not yet below 0.02 as planned. No single rival of the table was ever called an account. *Noisier* = lean 0.025, ups and downs doubled, a fifth of each arm turned, arms differing by 25 percent. **There an account is almost never found: the reading sinks to about -0.6.** Then the answer is "undecided", not "habit". With long arms of only 52 to 60 percent even a noisy habit is recognised in 28 to 62 percent of samples only.

## What the readings cannot separate

- **A lean that falls from the start and from the end at once.** If both falls are equal, they add up to a dependence on the length of the arm alone. With falls of a quarter S and E read about -0.35, with falls of a half about -0.9: *called an account*. Rings with equal arms do not show it. I know no cause for it, but if ACCOUNT comes out, this rival must be named in the same sentence.
- **A slow account.** NO ACCOUNT speaks only against one that works faster than arms change their lengths.
- **Genes whose own lean differs between the arms** were not tried. Also not tried: two rivals at once, relatives, arms beyond 70 percent.

## Which genomes

1. Complete bacterial genomes with one ring-shaped chromosome. **One per genus.** The choice inside a genus: the first by accession number. Marks of all candidates are read before any lean.
2. **End: dif**, from table S1 of Kono and others 2011 (578 genomes, found without the lean). **Start: dnaA**, from the public gene table. If a genome has no dnaA or several, it is left out. The accession and version of the letters must be the ones of the table.
3. **Main group:** long arm 55 to 70 percent. **Trial group:** long arm at most 52 percent.
4. Left out: mean lean below 0.02.
5. **Marks that look wrong** (turning point of the lean more than 10 percent of the ring from dif): kept in the main result, since setting them apart uses the lean. The result without them is given beside it. In invented rings neither choice made a false account. This also holds when most "unequal" rings are only wrong marks: S and E between -0.11 and 0.10 ([rings_chosen.txt](worker/scripts/rings_chosen.txt)).
6. Relatives: repeat with one large group (phylum) left out at a time. If the verdict changes, it is UNDECIDED.

## Order of work, with two gates

1. **Count only.** dif table and places of dnaA, no letters. **Gate 1:** fewer than 60 rings in the main group: stop. With 60 to 100, only a calm world can give an answer.
2. **Trial group only,** 60 rings with equal arms. Read the real noise: lean, ups and downs, turned share, difference between arms.
3. **Plant an account in these real rings:** cut one arm shorter and change single G and C at random until the leans follow -1. **Gate 2:** with the size of the main group, ACCOUNT must come out in at least 80 percent of planted samples, and in at most 5 percent of unplanted ones. If not: stop, and say that the test cannot answer.
4. Lock numbers and code. Then open the main group, once.

Reported beside S and E, without a vote: middle halves and same distance from the start. The two bets of the creative researcher (within 0.2, within 0.1) are about these. With 100 rings the chance error is about 0.1, so the second bet can hardly be judged.

## Download

- *Gate 1:* the dif table (size not stated) and places of dnaA: a few MB, if they can be asked for one by one [memory].
- *Letters and gene tables:* about 1.5 MB packed for one genome [memory]. 60 trial rings about 90 MB, 100 main rings about 150 MB. **This is above 50 MB and needs a yes from the coordinator.**
- *Lightest complete source:* packed letters and the gene table for each genome from NCBI. SkewDB is not lighter (5 to 11 GB on Dryad), and its leans come from one fit together with the arm lengths. Licence and terms to be checked by the digger.

## Before locking

- One deeper search or one expert: did somebody do this as a side check?
- Is dif from 2011 good enough, and how many rings remain with one per genus? **I do not know the number of unequal rings. It decides whether the test is worth making.**
- My judgement: worth step 1, since it is cheap and can end the matter. The likely answer is "habit", which most biologists would expect.
