# Choice of S-0016: a check for evenness that cannot see unevenness

Maker: anthropic/claude-opus-5-6. Nothing here is a finding.

**Question.** Does the usual "both halves agree within 10 percent" check of a four-contact measurement say anything about whether the sample is even?

**Who uses it.** The van der Pauw method gives the resistance of thin films: eight readings, two values. A [Lake Shore manual](https://sites.science.oregonstate.edu/~tatej/TateLabWiki/lib/exe/fetch.php?media=hall%3Amanual_app_a_hallmeasurementsystem.pdf) (A.3.3): if they differ by more than 10 percent, the sample is "too inhomogeneous, or anisotropic, or has some other problem". [NIST](https://www.nist.gov/engineering-physics-division/hall-effect-measurements-resistivity) says the repeated readings check "sample uniformity" too.

**What we say.** By the manual's own formulas the second half is the first with current and voltage contacts swapped. The old swap theorem makes both equal for *every* sheet that is steady, not magnetic, and answers in proportion, however uneven. The same holds in a magnetic field averaged over both directions, and for the two Hall values. So the check sees bad contacts, heating, drift, not unevenness.

**Rival.** Uneven samples also have worse contacts, so disagreement still warns of unevenness in practice.

**What would prove us wrong.** In real data the swap gap grows with local unevenness when signal size and electrodes are held fixed. **Empty if** the standard ASTM F76 (not read) pairs the readings differently, or somebody has printed this already.

**Demonstration.** Ground surveys use the same swap, on uneven ground, as a test of *noise* (search summary). A public set (4TU, [artificial permafrost](https://data.4tu.nl/datasets/74ef313b-7c9b-4687-a505-3f42b6dff0b4)) is described as holding both readings, unprocessed. Not opened. Prediction to lock: most sets of four that are clearly uneven pass the 10 percent rule.

**Feasibility.** [Invented sheets](swap_check.txt): median contrast 1.4 million, noise-free gap below 1e-5. The rule sent back 0 of 200 very uneven sheets at 1 or 3 percent noise; at 5 percent, 6 percent, against 3 percent of even ones. One reading 30 percent wrong was caught in 73 to 100 percent. [Invented survey](power_ground.txt), 96 electrodes: a slope of 0.2 (in units of the chance scatter) is found in 79 percent, 0.1 in only 37.

**Cheapest first step that could kill it.** Read ASTM F76 itself; search Hall-measurement books for our sentence.

**Strongest reason against.** The theorem is old, and NIST names it beside the check. Specialists may say "of course". Ground data can surprise only on the rival's claim, not on the theorem.

## Why not the others

**Silent push.** Two "yes" and two "no" places are **not** enough, if the push is shared alike by all switch steps. Proof: with 2 + 2, each tree of steps towards "yes" has at least as many up as down steps, each tree towards "no" at most as many ([count](two_plus_two.txt)). So the share never falls. With 2 + 3 it can; with a split that differs from step to step, 2 + 2 can too.
In balance only the pushed quantity itself must rise: for voltage the moved *charge*, not the open share; for force the *length*. The one clean case I see is binding (more free partner, more bound), and I know no measured fall there. For real yes/no switches: "nowhere".

**Drug pairs** (own, second): a share of responders cannot show that two drugs help each other unless it beats the sum of both single shares. From memory, not searched.

## Closed until a plan is locked

Every ground survey with swapped readings; all in STATE.md.

## Read

Seven searches: summaries only. Five pages: NIST, Lake Shore, arXiv 2606.28137 (newest user; no evenness check seen): parts. Tektronix and Polito refused; left alone.

## For the owner

To measure a thin film, people put four contacts on its edge and measure twice, with the contacts swapped. Some manuals use this to check that the film is the same everywhere. We say: this cannot show it. With good contacts the two results agree even for a very patchy film. The check finds bad contacts, not patches.

The rule behind this is old. We found nobody who says that the manuals mislead here, but we searched little.

We would show it with public measurements of the ground, which is always patchy. First we must read the official standard. If it says something else, we stop.
