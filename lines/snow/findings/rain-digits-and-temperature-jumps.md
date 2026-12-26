---
title: "When a US station's rain digits clearly change, a temperature jump over 1 °C is twice as likely"
type: "measurement"
result: "positive"
ready: false
assumes: []
depends: []
corrects: []
answers: []
evidence: ["work/S-0061/orchestrator/plan_locked.md", "work/S-0061/record.md", "work/S-0061/worker/rule_stations.md", "work/S-0061/worker/result.md", "work/S-0061/worker/run.py", "work/S-0061/worker/plain.py", "work/S-0061/worker/fetch_test.py", "work/S-0061/orchestrator/second_look.py", "work/S-0061/orchestrator/second_look.txt", "work/S-0061/orchestrator/gaps.py", "work/S-0061/orchestrator/gaps.txt", "work/S-0061/critic/plan_attack.md", "work/S-0061/critic/conclusion.md", "work/S-0061/critic/concl.txt", "work/S-0061/critic/concl_gap.txt", "work/S-0061/critic/concl_fair.txt", "work/S-0061/digger/print.md"]
plan: "work/S-0061/orchestrator/plan_locked.md"
work: [{"part": "gate, plan, second look, writing", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "main work", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "critic of plan and conclusion", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}]
---

## Statement

At 826 US volunteer stations, 1950 to 2010, we marked the year in which the last digits of rain amounts changed most, if clearly. In that year the four-year mean of maximum or minimum temperature jumped by over 1 °C against six neighbours at 13.8 of 100 stations, in the same stations' other years at 7.0: 6.8 more (95 percent interval 4.7 to 8.7). The mean jump was 1.34 times as large (1.28 to 1.39); without known changes 1.23 (1.16 to 1.31).

## Scope

A hint, not a detector: 86 of 100 marked years hold no such jump; marks find 4.5 of 100 large jumps (chance: 2.4). What changed is unknown: person, place, gauge, hour or typing. Marked years have more missing days, which make part of the link. No gain over comparing neighbours is shown. Long US records only; the network's own station history was not used.

"Without known changes" means: hour of reading the same, no year with few rain days, not 1984 to 1989, when many thermometers were replaced.

## Why

1. The plan was public before any test station was opened. The 2,431 test stations and the 811 practice stations were parted by a fixed rule. No test file was missing.
2. The year is chosen from the rain column alone. The thermometer is only the judge.
3. Each station is compared with itself, 8 or more years away. A noisy station cannot make the link.
4. With the marked years shuffled between stations the factor is 1.00.
5. The larger the change of digits, the larger the factor: 0.89 for the smallest changes, 1.53 for the largest (a look).
6. Four programs give 1.34. One of them also read twelve stations again from the source: all equal.

**Do missing days make it?** This was looked at after the result. Marked years have full records less often (32 against 49 of 100). If only borders with full years on both sides are compared with each other, and known changes are left out, the factor is 1.16 (1.08 to 1.24) in the lead's reading and 1.25 (1.14 to 1.36) in the critic's. So missing days make a part, not the whole.

**Advice for users.** Look at neighbours and at the hour of reading first. Take a digit change only as a reason to look, never to correct.

## Known before

Volunteers prefer some last digits of rain (Daly and others 2007). Rounding helps to find breaks in temperature records, and rain is named as a further use (Rhines and others 2015). Both were read as abstracts only. A change of rain digits set beside jumps of temperature was not found (about 43 look-ups, 26 December 2026).

## Against it

The use is small. People who repair climate records already compare neighbours, and the hour of reading, where the files tell it, is the stronger sign: 23 against 6 of 100. What remains is the thing itself: a habit of rounding, which nobody meant to record, knows something about another column.
