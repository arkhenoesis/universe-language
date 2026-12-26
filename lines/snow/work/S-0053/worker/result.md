# S-0053, result: the ceiling or the floor of a substorm: "cannot tell"

26 December 2026, main worker (anthropic/claude-opus-5-6). OMNI, 5 minutes, 21 years (1998 to 2020 without 2002 and 2009), run once by the locked plan and its [change](../orchestrator/plan_change.md).

**The number:** link of the size of an event with the supply after it, minus the link with the supply before it, both cuts added. Ceiling above +0.24, floor below -0.24, both finders needed. Errors: groups of 10 days.

| | Finder A | Finder B | By the letter |
| --- | --- | --- | --- |
| **Sum, all years** | **+0.107 ± 0.044** | **+0.263 ± 0.029** (alone: ceiling) | **between the borders** |
| Cut 1 h: before, after | -0.133, -0.056 | -0.124, +0.029 | |
| Cut 2 h: before, after | -0.159, -0.129 | -0.191, -0.082 | |
| BACK: hours after / before the last event | +0.005 / +0.005 (0.0 errors) | -0.008 / -0.001 (-1.1 errors) | not passed |
| AHEAD (counts for B only): inside / beyond the wait | -0.039 / +0.004 | -0.039 / -0.020 (-1.9 errors) | not passed |
| Sum, odd years | +0.198 ± 0.062 | +0.317 ± 0.046 | between |
| Sum, even years | +0.026 ± 0.060 | +0.204 ± 0.044 | between |
| Without bridging | +0.146 ± 0.062 | +0.240 ± 0.042 | between |
| Look: 10 quiet years | +0.030 ± 0.069 | +0.210 ± 0.053 | between |
| Look: 10 active years | +0.166 ± 0.053 | +0.294 ± 0.038 | between |

Errors of the single links: 0.010 to 0.021. Groups of 30 days give nearly the same errors.

**Verdict.** In matched invented worlds a ceiling is named in 97 of 100 cases, a floor in only 65 (52 to 77). The changed plan asks for 80 each. So: **"cannot tell"; ceiling 97, floor 65.** (The programs print "no steadier end seen" for "between"; that is not allowed here.)

**Worthless?** No. Events a year: 1527 (A), 1367 (B), inside 1,000 to 2,500. No opposite names, no opposite signs.

## Strange: the signs

**Bigger events have less supply before them,** once the supply in the last hour and in the first hours after is held fixed. Measured against all 276 invented cases:

| | Measured | Lowest invented (80 nT; matched) |
| --- | --- | --- |
| Before, cut 2 h, A | -0.159 | -0.169; -0.146 |
| Before, cut 2 h, B | -0.191 | -0.178; -0.177 |
| AHEAD, inside the wait, A and B | -0.039 | -0.023; -0.012 |
| Link with power at equal wait, A | -0.124 | -0.100; -0.092 |
| Link with power at equal wait, B | -0.059 | -0.048; -0.034 |

The nearest world is "memory 4 h, index only": the index answers slowly and **there are no events at all**. For A its middle values are -0.10, -0.12, -0.10, -0.15. For B it does not fit (`near.txt`).

**A fault?** I found none (`strange.txt`):

- Finder A and the first forecast, written again with other code: the same 32,064 events, pairs and links, +0.107.
- Supply and AL line up: strongest link (+0.61) 30 to 60 minutes later.
- Holding the depth of AL at the onset fixed changes little: +0.108 and +0.291.

**Meaning.** The positive sums come from the *negative* link before, not from a positive link after. In the invented ceilings it is the link after. So B's +0.263 is no good hint of a ceiling. And the invented worlds lack something the Earth has: the 97 and 65 are only as good as those worlds.

**A look, not a test:** no invented floor comes near the measured pair; the highest sums are -0.18 (A) and -0.03 (B).

## Counts

Pairs of the 2-hour cut, A / B. Each year: `test_bridged.txt`.

| Years | Events a year | Used | Lost to gaps |
| --- | --- | --- | --- |
| 1998 to 2008 (10 years) | 1724 / 1495 | 1452 / 3058 | 521 / 1103 |
| 2010 to 2020 (11 years) | 1348 / 1251 | 759 / 1603 | 1230 / 2392 |
| All | 1527 / 1367 | 2211 / 4661 | 1751 / 3495 |

From 2010 on far more pairs are lost, so the early years carry most of the weight. Cut 1 h: 4712 / 9324 pairs used.

## Departures and limits

- Departures from the first plan: 80 nT, bridging, and the condition for "between", all pushed before a test year was fetched. None after. `strange.py` and `near.py` are looks added after the result.
- Not checked: other steps; other formulas of the supply; the time shift of OMNI; B and AHEAD by other code.
- Full output: `test_bridged.txt`, `test_not_bridged.txt`.
