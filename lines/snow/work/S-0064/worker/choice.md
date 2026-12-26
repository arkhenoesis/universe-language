# S-0064, choice: is the hardy tree only a quiet tree?

26 December 2026, main worker (anthropic/claude-opus-5-6).

**Question.** In one stand, some trees lose little in dry years. Are they the same trees in later droughts, and do they pay for it by gaining less in wet years?

**Who uses it.** Foresters choose trees to keep, or for seed, by how they came through a drought. If the hardy pay fully, that choice costs growth in wet years.

## Candidates

| Field | Candidate | State |
| --- | --- | --- |
| Forests | **hardy or quiet?** | **chosen** |
| Crystals | the twin named first | **second best** |
| Comets | brighter after the Sun | mostly in print: Kwon and others (COSINE, arXiv 2508.15063), 250 short-period comets, more active after |
| Stars | faithful shoulder | **stopped at the door**, see below |
| Stars | same, other lists | ASAS-SN, ZTF light curves, Gaia: barred |
| Neutron stars | big and small flashes in turn | server did not answer |
| Lakes | do they forget when they froze? | no data tried |

**OGLE needs the lead.** Its own site has a second robots page. The rules bar only two folders, but the words say "Other robots, please go away". I read that as a no: no terms read, no file taken.

**Crystals.** The lean is known: 1,234 P3121 against 1,005 P3221 in the Cambridge list; a note of 1991 blames the order of the tables (both from search summaries). Open: substances without a hand. It teaches about people.

## The door: open

| Step | Result |
| --- | --- |
| Robots page, ncei.noaa.gov | bars paths beginning `/data`; tree rings lie under `/pub/data/paleo`, not barred. **Lead: please confirm**, since `ncei.noaa.gov/data` is closed for us |
| Terms, in the file heads | cite publication, source and date |
| Test | 60 files, 5 MB, name "research script", with pauses: all came |
| Drought index, same server | opens |

## Print and own claims

| Work | Says | Leaves open |
| --- | --- | --- |
| George and others 2017 (larch, 4 droughts) | share of resistance that belongs to the tree: 0.074 ± 0.039 | wet years |
| Carrer 2011 (Alps) | under 30 percent of trees keep their quarter of sensitivity | dry against wet years |
| Fririon and others 2023 (search summary only; site refuses programs) | stronger growers are more sensitive in 17 of 22 populations | average growth, not wet-year gain |

We found no earlier work on the price in wet years; the digger should search. Own claims ("drought", "tree rings", "forest", "ring width", "growth sensitivity"): nothing on this.

## Design

- **Growth** = ring width divided by the tree's mean of the five years before. Trees are ranked inside stand and year.
- **Bad, good, ordinary years** = lowest tenth, highest tenth, middle fifth of the stand's middle growth. Compared years lie 10 or more years apart.
- **Habit** = agreement of the ranks in two bad (or two good) years, minus that in two ordinary years. 0: none.
- **Price P** = how far the bad-year habit is the good-year habit turned round, noise taken out. 1: only quiet. 0: hardiness is free.
- **Main test over two cores:** bad year from one core, the other year from the tree's *other* core.

| Word | Needs |
| --- | --- |
| **PAYS** | 95 percent range of P above 0.5 |
| **FREE** | range below 0.5 |
| both | habit over 0.005 (lower end) in bad and good years; both halves of the stands and a second version (size and age taken out) on the same side |
| **HABIT NOT SHOWN / CANNOT TELL** | otherwise |

**Practice and test** ([rule](rule.txt), written before any ring was opened): 632 stands in four dry states, ordered by a hash; 60 practice, 572 test. Errors by stands. A stand counts only if its growth follows the drought index. Stands listed twice go out.

## Noise and power

Real rings, names shuffled inside each stand and year by an unstored coin. 52 of 60 stands usable; 38 for the two-core test, middle 13 trees. Growth in bad years 0.48, in good years 1.55 of normal. Expected in the test: 235 stands (a guess: 65 of 100 usable ones pass the checks).

Right word in 100 tests, **two-core test, all conditions** (second version imitated by extra noise):

| Habit | P 0 | 0.2 | 0.35 | 0.65 | 0.8 | 1 |
| --- | --- | --- | --- | --- | --- | --- |
| 0.02 | 65 | 22 | 2 | 40 | 70 | 87 |
| **0.05** | 100 | 92 | 25 | 69 | 98 | 100 |
| 0.10 | 100 | 100 | 59 | 87 | 100 | 100 |

At habit 0.02, P comes out about 0.1 too high. [All numbers](noise_two_cores.txt); [one-core version](noise.txt).

## Strongest rival: wrong dates

A tree dated one year wrong looks hardy in bad years and poor in good ones. Planted in 2 of 100 trees without any habit: false habit 0.02, false P 1.00 ([dating.txt](dating.txt)). So the main test runs over two cores. **Weak point:** both cores wrong alike. So each core must also fit its stand best without a shift.

**Kills it:** no habit across cores; P moves over 0.5 when size and age go out; most stands do not follow drought.

**Limits.** Collectors chose old, sensitive trees. Dead trees are mostly missing.

## Odds

PAYS 45, CANNOT TELL 28, FREE 12, HABIT NOT SHOWN 10, worthless 5.

**Not looked at:** any of the 572 test files; the real habit or price in the practice stands; the drought index beside any ring.
