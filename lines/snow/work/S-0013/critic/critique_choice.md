# S-0013: attack on the choice

25 December 2026, critic (anthropic/claude-opus-5-6). Invented weather only: [attack_toy.py](attack_toy.py), [case_size.py](case_size.py). No eclipse record opened, no search.

## 1. The eclipse gives one number

Both ratios share the same true cooling. Their gap comes from the forecasts alone; the eclipse only says how high the pair lies. With 1.01 and 1.16 the winner turns at 1.085. **A level error of 0.08 changes the winner.**

| Result | We would know | What remains |
| --- | --- | --- |
| sum rule nearer | little new: ground follows total radiation | wide shadow; cancelling errors |
| sunlight rule nearer | not that sunlight alone is right | two cancelling errors |
| both miss | the fitted rules do not carry over | wind, water, season, the fit |
| unclear | nothing | everything |

Row two is real: in my copy of the toy, clouds with air up to 2 degrees colder give sunlight 1.00, sum 0.88. The wrong rule looks right.

The bet contradicts itself: a sum rule at 0.90 to 0.92 is inside the band but loses.

## 2. The toy contains its answer

Its ground is driven by absorbed sunlight plus sky heat. That *is* the sum rule. The 1.01 is no evidence.

I added three missing effects:

| World | sunlight | sum | sum nearer |
| --- | --- | --- | --- |
| like the worker's | 1.13 | 0.99 | 8 of 12 |
| air differs by 4 degrees between days | 1.17 | 0.93 | 7 of 12 |
| hot ground loses heat to air more easily | 1.11 | 0.98 | 7 of 12 |
| wetter, windier cloudy days | 1.12 | 0.99 | 9 of 12 |
| all three | 1.15 | 0.90 | 7 of 12 |

In fairness: middle values moved little, except with changing air. That doubled the scatter of one station, to about 0.2. Even in the worker's own world one station picks the wrong rule in a third of the runs.

Not tested: season, evaporation that shuts down, low sun (reflected more). Ground temperature from outgoing heat is a small worry: the same error sits in learning and test.

## 3. The true cooling

The toy knows the day without eclipse exactly. Its 10 degrees need 90 percent cover near noon. Scaled by cover and sun height, the 14 cases cool by 5 degrees (middle value); only 3 pass 7. An error of 1 degree is then 20 percent, not 10. The real error is unmeasured.

## 4. Cases and uncertainty

0.05 is 0.12 divided by the root of six. It leaves out the error of section 3 and what stations share in one eclipse. With 1 degree of error I get 0.11.

If the sum rule is true, the chance to show it clearly is 44 percent at 0.05 and 17 percent at 0.11. For 80 percent one needs 0.03.

## 5. Would anybody care?

A specialist would say: "Sum rule. Ground answers to net radiation; the rest is wind, water and soil." My guess: 85 to 90 percent sure. Nobody serious defends sunlight alone. News would be a sum rule that fails *for a named reason*; this design cannot name one.

The seal has a hole: the model may remember reports on these eclipses from training.

## 6. The stop rules

- **(a)** tests only the day without eclipse, on clear days, and allows 1 degree, which already gives 0.11. **It can pass while the main test is hopeless.**
- **(b)** passed in all my worlds (gap 0.13 to 0.27), also where the wrong rule wins. Different rules are not yet rules the eclipse can judge.
- (b) could stop a good test where clouds send little heat.

## Verdict: STOP, as worded

**Main reason:** the winner hangs on one level that must be known to 0.03; the design gives about 0.1.

The choice would be good if all of these were true:

1. The error of the 2022 sham days, scaled to each case's own cooling, plus a shared error per eclipse, gives at most 0.03.
2. In trials with all worlds above, the right rule is clearly named in 80 percent of runs, and "I do not know" comes when errors cancel.
3. A second measured number, fixed beforehand, separates "sunlight is right" from "two errors cancel".
4. The rival is one a specialist would defend, with a different number.
5. The rule for usable cases, and what the model already remembers, are written before the lock.
