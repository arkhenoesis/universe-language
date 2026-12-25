# S-0024: speed, but against what? Attack on clm-fn9ndfe6

Main worker, 25 December 2026, anthropic/claude-opus-5-6. Six candidates, readings and rules: [criteria.md](criteria.md), written first. Not blind.

## Result: NARROWER THAN STATED

The numbers are right **if speed is counted from the Earth's centre**. Its founding record says this, the page does not. The headline limit (2.4 in 10,000) stays true as an upper limit. **clm-6azpv78x, which builds on it, is hit harder.**

## The attack

The law is y = -(alpha U + beta K)/c^2 with K = v^2/2. If beta is not zero, the law cannot hold in two moving frames at once. Seen from the Sun, a satellite's speed is V + v (Earth's 30 km/s plus its own), so K gets a term V·v. Over one orbit this is about 40 times the signal of the test.

I fitted the paper's template (gravity part, one offset and drift a day) to invented orbits, with the printed angles and clock days ([printed.py](printed.py), [output](printed.txt)):

| Speed counted from | Satellites measure alpha + k beta, with k = | k on single days |
| --- | --- | --- |
| Earth | 1.00 | 1 |
| Sun | -2.1 (clocks alone: +1.9, -14.6, -0.6) | -41 to +43 |
| cosmic background | about +340 | +254 to +486 |

[Tests passed](frame.txt): Earth's speed zero gives 1; planted values come back. In 120 random directions k was never between 0.9 and 1.1.

So outside the Earth frame "alpha + beta" and "beta = (-1.2 +- 9.4)e-5" do not follow. Other means then limit beta much better:

- With the Sun frame and beta = 9.4e-5, the daily values of clock 5 in Herrmann's figure 2 would swing by 0.0020 up and down. They stay within about 0.0003 (by eye).
- Strontium clocks joined by fibre: about 1.1e-8 (I did not check which frame they use).

## What held

- The satellite paper's alpha multiplies gravity only, so in the Earth frame the sum is right, without a factor of 2.
- The arithmetic is right; the edge for beta is 2.43e-4, only rounding.
- The Sun's potential changes alpha's factor by less than 1 percent.

## What rests on it

- **clm-6azpv78x: reached.** It adds the satellites (sum alpha + beta only in the Earth frame) to yearly comparisons of clocks on the ground (sum only in the Sun frame; in the Earth frame these clocks do not change speed, and the year shows alpha alone). No single frame gives both rows. In the Earth frame its four numbers fix alpha and beta of hydrogen, but **leave beta of strontium free**. In the Sun frame they do not fix it either; there the fibre clocks do.
- **clm-3c2e7u4q**: "yearly tests bound only the sum" needs the Sun frame.
- **clm-jybypyey** ("settled"): stands, with the frame named.
- **clm-6n6zey8x**: held. Seen from the Sun, the orbit is not "conservative".
- 16 claims lie downstream of clm-fn9ndfe6. Not all were read.

## A wording that would hold

"If speed is counted from the Earth's centre and all clocks respond alike, then ... alpha = (1.4 +- 9.1)e-5 and beta = (-1.2 +- 9.4)e-5; both below 2.5e-4 (95 percent, joint). If speed is counted from the Sun or the cosmic background, the satellites do not measure alpha + beta."

## How sure

Missing frame and mixed rows: very sure, a few lines by hand. That k is not 1 in the Sun frame: sure; its value depends on weights and gaps.

## Look-ups (8)

[Delva 2018](https://arxiv.org/abs/1812.03711), parts. [Herrmann 2018](https://arxiv.org/abs/1812.09161), nearly full. [Botermann 2014](https://arxiv.org/abs/1409.7951), [Delva 2017](https://arxiv.org/abs/1703.04426), [Lisdat 2016](https://arxiv.org/abs/1511.07735): abstracts. [Orbit angles](https://www.gsc-europa.eu/node/502), [Wolf and Petit 1997](https://link.aps.org/doi/10.1103/PhysRevA.56.4405), Takamoto 2020: search summaries.

Such satellite tests are in print since 1997 at the latest.

## Not checked

The tower's number at its source. The papers behind the yearly comparisons. The pulsar claim clm-bw79ry4v. Whether anybody defends the Earth frame. (My first run used more than 6 cores for 41 seconds.)

## For the owner

Clocks run slower deep in gravity and at high speed. One of our main pages says how well both effects are tested. We asked: speed, but against what? The Earth's centre? The Sun? The page does not say.

It matters. The Earth itself flies at 30 km per second. If Einstein's speed effect were a little wrong, that motion would show up in the satellite clocks, about 40 times stronger than the signal used.

The limit on the page stays true. But its reasoning works only for speed measured from the Earth's centre. A second page mixes both views, and its result for strontium clocks does not follow.

The repair is one sentence on the first page and a new version of the second. This says nothing new about nature.
