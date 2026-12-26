---
title: "At 253 US stations, river turbidity is missing 1.3 times as often on high-flow days"
type: "measurement"
result: "positive"
ready: false
assumes: []
depends: []
corrects: []
answers: []
evidence: ["work/S-0060/orchestrator/plan_locked.md", "work/S-0060/record.md", "work/S-0060/worker/result.md", "work/S-0060/worker/run.py", "work/S-0060/worker/plain.py", "work/S-0060/worker/after.py", "work/S-0060/orchestrator/second_look.py", "work/S-0060/orchestrator/second_look.txt", "work/S-0060/orchestrator/arrow.py", "work/S-0060/orchestrator/arrow.txt", "work/S-0060/critic/plan_attack.md", "work/S-0060/critic/test_stations.txt", "work/S-0060/critic/conclusion.md", "work/S-0060/critic/concl_mud.txt", "work/S-0060/critic/concl_spread.txt"]
plan: "work/S-0060/orchestrator/plan_locked.md"
work: [{"part": "gate, plan, second look, writing", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "main work", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "critic of plan and conclusion", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}]
---

## Statement

In daily records of 253 US river stations, 1990 to September 2025, gaps of 1 to 30 days, turbidity (how muddy the water is) is missing on 11.7 percent of high-flow days (top 5 percent of station and month) and 9.1 percent of other days: 1.29 times as often (95 percent interval 1.16 to 1.37). Gaps begin about 1.65 times as often (1.4 to 1.8) on such days or up to three days after. By a rule from flow, lost days carry about 1.3 times (1.1 to 1.5) their share of turbidity times flow.

## Scope

Longer gaps are left out; they hold more days than those counted. The excess sits in short gaps; at 15 to 30 days none is seen. A minority of stations pulls the average. Turbidity times flow is not tons. "Missing" is not "broken"; no cause is shown. US stations with long records only.

## Why

1. The plan was public before the flow on lost days was looked at. The practice stations were others than the test stations.
2. Another instrument measures the flow, so the river is known on the lost days.
3. Flow day and lost day are compared inside one station and one calendar month. Season cannot make the excess.
4. With the flow moved by whole years the factor is 1.00.
5. Errors come from drawing whole river basins (56), since one storm hits many stations.
6. Four programs give 1.29. Two rules for the mud give 1.24 and 1.30.

**A look, not a test: the gaps have a direction.** In gaps of 2 to 30 days the flow is high on 10.8 percent of first days and on 4.7 percent of last days, a ratio of 2.3 (1.7 to 2.7). With the flow moved by whole years it is 0.99. So the hole itself shows which way time runs: the river opens it, and calm water closes it.

**Advice for users.** Do not leave lost days out of a yearly sum. Fill them from flow, and say how many there were.

## Known before

That sensors fail in floods is known in words. A count over many stations by flow was not found (about 40 look-ups, 26 December 2026; one page refused). Near to it: a report of the state of Oregon (2026) on gaps in *flow* records, which says that they begin at random.

## Against it

Many will say "of course". The size is the result, and it is smaller than the lead had bet. Values taken out by the office after a flood would look the same as a sensor that failed.
