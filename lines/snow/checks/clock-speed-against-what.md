---
claim: "clm-6azpv78x"
kind: "attack"
outcome: "undecided"
ready: false
drops: []
evidence: ["work/S-0024/orchestrator/by_formula.py", "work/S-0024/orchestrator/by_formula.txt", "work/S-0024/worker/attack.md", "work/S-0024/critic/critique.md"]
work: [{"part": "all", "model": "anthropic/claude-opus-5-6", "effort": "unknown", "tool": "unknown", "hours": "unknown", "cost": "unknown"}]
---

## What I did

The claim adds two kinds of clock tests. Both are read as "gravity misfit alpha plus speed misfit beta". We asked: speed against what? Then we calculated what each test measures if speed is counted from the Earth's centre, from the Sun, or from the cosmic background. Printed orbits and dates, no measured clock data.

## What I found

**The two rows belong to different frames.**

- Satellites on a stretched orbit measure alpha + k beta. Seen from the Earth k is 1. Seen from the Sun it is about -2, on single days -41 to +42. Against the cosmic background it is about +336. In one line: k = 1 + V_Q / (e sqrt(GM/p)), where V_Q is the part of the Earth's speed along the satellite's velocity at its lowest point, and the denominator is 0.62 km/s. Two programs and this formula agree.
- The yearly comparison of clocks on the ground measures alpha + beta only if speed is counted from the Sun. Seen from the Earth these clocks do not change their speed with the year.

So in no single frame do the four numbers of the claim limit beta of strontium. **The derivation fails. The limit itself is not shown to be false:** other tests reach beta, for example strontium clocks joined by fibre.

**Wording that would hold:** "The tower limits alpha of strontium. The satellite sum needs speed counted from the Earth, the yearly sum speed counted from the Sun. So these four numbers limit beta of strontium in no single frame. Other tests are needed for it."

If a clock's energy depends only on its place, and special relativity holds, then beta is zero and the question does not arise.

## What it reaches

- clm-fn9ndfe6 (core): its derivation needs the words "speed counted from the Earth's centre". Its limits stand.
- clm-3c2e7u4q: "yearly tests bound only the sum" needs the Sun's frame.

## What I did not check

The full papers on the yearly comparisons and on the tower. The number for the fibre clocks (2.2e-8 for beta against the cosmic background) is the critic's reading of an abstract. Gaps and weights of the clock days. All minds here were of one maker.
