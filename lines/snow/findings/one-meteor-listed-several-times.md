---
title: "In the Japanese list of meteors about 4 of 100 entries repeat a meteor already listed, and most of 16 printed groups of meteors contain such repeats"
type: "measurement"
result: "positive"
ready: false
assumes: []
depends: []
corrects: []
answers: []
evidence: ["work/S-0052/orchestrator/plan_locked.md", "work/S-0052/record.md", "work/S-0052/worker/result.md", "work/S-0052/worker/out_judge_sonotaco.txt", "work/S-0052/worker/out_judge_cams.txt", "work/S-0052/orchestrator/second_look.py", "work/S-0052/orchestrator/second_look.txt", "work/S-0052/orchestrator/along_track.txt", "work/S-0052/critic/plan_attack.md", "work/S-0052/critic/conclusion_attack.md", "work/S-0052/critic/one_or_pieces.txt"]
plan: "work/S-0052/orchestrator/plan_locked.md"
work: [{"part": "question, plan, second look, writing", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "main work", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "critic of plan and conclusion", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}]
---

## Statement

In the SonotaCo list of 443,000 meteor entries (2007 to 2022) there are 17,228 pairs within 2 seconds and 5 km of each other, where chance gives about 6; nearly all are one meteor entered twice. Of the 16 groups in arXiv:2503.16157 that may be pebbles broken in space, with 4 to 7 entries each, three then hold a single meteor, six hold two, one holds three and one three or four; two from the Californian list are almost surely one meteor each. Three groups keep four or more meteors, and none of these is hard to explain by chance. Condition: the lists do not name the cameras, so "one meteor" rests on place, time and the way the tracks lie.

## Scope

The lists as the Meteor Data Center kept them in the version of 914,778 orbits. For the Californian list there are no places; the whole list was not counted. Not tested: whether the two or three meteors left in some groups are pieces. How often pebbles break up in space stays open.

By the letter of our plan the verdict was "cannot tell", because the plan asked for the cameras. The arguments that take their place came after the result was seen.

## Why

1. The plan was public before a list was opened. The 16 groups were found again: 13 by a strict rule, in three the printed duration of 8 s is zero in the list.
2. Tracks were compared at the same height. Two programs written apart give 17,223 and 17,228 pairs and the same groups.
3. Not pieces: the gap across the flight stays near 0.8 km however long the gap along it is (median 10 km). Pieces would not do that; two pairs of cameras with drifting clocks do. And the pairs fall steeply with distance, to nearly none beyond 10 km.
4. Chance: by the paper's own formula, after merging, two of the three groups left miss its cut of 0.1 (0.32 and 44).

We would be wrong if the camera names showed that single cameras saw both entries as two meteors.

## Known before

The guide of the Californian list and the page of the Japanese network both warn that a meteor may be listed more than once. arXiv:2602.16845 took close pairs out of its lists as a precaution. We found nobody who tested the 16 groups (about 25 look-ups, 25 December 2026). The authors call their groups potential and name another weak point, the unknown surveyed area.

## Against it

Real pieces less than 1 km apart, one behind the other, would look the same. For 17,000 pairs to lie like that by nature is not believable; for a single pair it cannot be shut out.
