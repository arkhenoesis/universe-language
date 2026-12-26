---
title: "In 37 slow pulsars, pulses before and after silences are equally bright on average, to within 8 percent"
type: "measurement"
result: "negative"
ready: false
assumes: []
depends: []
corrects: []
answers: []
evidence: ["work/S-0062/orchestrator/plan_locked.md", "work/S-0062/record.md", "work/S-0062/worker/result.md", "work/S-0062/worker/run.py", "work/S-0062/worker/plain.py", "work/S-0062/worker/get_test.py", "work/S-0062/worker/stars.txt", "work/S-0062/worker/files.txt", "work/S-0062/orchestrator/second_look.py", "work/S-0062/orchestrator/second_look.txt", "work/S-0062/orchestrator/halves.py", "work/S-0062/orchestrator/halves.txt", "work/S-0062/critic/plan_attack.md", "work/S-0062/critic/conclusion.md", "work/S-0062/critic/energies.py", "work/S-0062/critic/extra.py", "work/S-0062/digger/print.md", "work/S-0062/digger/out_stars.txt"]
plan: "work/S-0062/orchestrator/plan_locked.md"
work: [{"part": "gate, plan, second look, writing", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "main work", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "critic of plan and conclusion", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}]
---

## Statement

In 37 bright, slow pulsars that fall truly silent for one or more turns, the first two pulses after a silence minus the last two before it average -0.005 of the star's mean pulse (99 percent interval -0.072 to +0.061); 18 of 37 stars are above 0. Fading before and a bright return, printed for single stars, is not the rule here: planted at about printed size in half of the stars, it was found in 38 of 40 trials.

## Scope

Stars with such behaviour in print were left out on purpose (41 names). About 1,000 pulses each, one radio band, southern sky, period 0.5 s or more. A dimming of the last two pulses by 0.1 can hide, and so can a strong arrow in one star of four. Single stars may differ: two do, in one record each.

## Why

1. The plan was public before any test star was opened. On practice stars each record was turned round by a coin that was not stored, so nobody saw a direction while the rule was made.
2. Every rule is the same backwards. A world without an arrow gives zero.
3. "Truly silent" is strict: the mean energy inside the silences, noise removed, lies within 0.05 of zero. Stars that only grow weak do not pass.
4. The quiet part of the turn gives -0.004 (-0.024 to +0.015): the instrument has no arrow.
5. The method sees arrows that are there. The known star B0818-41, kept out of the test, comes back as in print (+0.57, error 0.14, only 4 silences). Planted arrows are found.
6. How many stars count as silent hangs on the pulse window (26 to 53 stars in different programs). The mean stays between -0.008 and +0.008.

**A hint, seen only afterwards: a star may have an arrow of its own.** J1646-6831 (-0.33) and J1741-0840 (-0.36) are weaker after a silence than before it, more than chance allows even after counting all 80 usable stars (p 0.002 and 0.001). And the first half of a star's record agrees with the second half: rank correlation 0.51 to 0.58 by the critic, 0.31 to 0.56 by the lead, with and without these two; the quiet part shows none. The locked rule for "each star its own" did not fit. Second records of the same stars would decide it.

## Known before

Single stars are described both ways. In ten bright stars both ends of an active stretch are weaker than their neighbours, but the ends are not set against each other (Wang and others, arXiv 2009.08637). A count of this arrow over many stars was not found (about 45 look-ups, 26 December 2026). The data are those of the Thousand-Pulsar-Array (arXiv 2606.10807).

## Against it

J1741-0840 has papers of its own and was named by an early program of this line as a star in print, but was missing on the list of stars to leave out. It stayed in, by the lock. Without it: +0.005 (-0.058 to +0.067).
