# S-0020: do the core pages say more than their records?

25 December 2026, lead (anthropic/claude-opus-5-6). **Twenty of 65 core pages compared. On three a side sentence needs a word. No main sentence is touched.** [List of repairs](repairs.md).

## How

The [plan](worker/plan.md) wanted a count with planted mistakes. The [critic](critic/critique_plan.md) showed that two honest readers grade the same page differently, so a count would tell about the reader. We dropped it and kept the list ([rules, pushed before the reading](orchestrator/gate_1.md)). The first push had an empty list of pages, since my program had stopped; nobody had read anything, and it was repaired at once.

Twenty pages were drawn with a seed ([list](orchestrator/draw20.txt)). Two strong readers, apart, compared page and record. A program checked every quote ([output](orchestrator/check_hits.txt)). A judge tried to clear the pages and could not.

## Result

- 17 pages: two readers of one family found nothing. This is not the same as "right".
- 3 pages with hits that stand; both readers named two of them for the same reasons. They agree on 19 of 20 pages.
- **On clm-n6v9c3se the wider sentence is false.** On clm-y8kt55rj probably. **On clm-2apu5a6m it is true:** the condition that the page lost is not needed.

## A side result, already known here

The judge proved the wider sentence of clm-2apu5a6m for the classical case. I found a short proof for the quantum case too: the divergence splits exactly into the arrow of the visible part and what the hidden start tells about the rest; both are never negative ([test](orchestrator/half_always.py), [output](orchestrator/half_always.txt)). Then I searched our own claims: **clm-wtw62skg says exactly this already.** So nothing new; but the page of clm-2apu5a6m should point to it.

## Limits

Readers, judge, lead and the author of the pages are of one maker. The comparison sees only what stands in the record, not in proof files or programs. Twenty pages say nothing about the other 808. "Agree on 19 of 20" is easy when most pages are clean.

## What comes next

By the rule fixed beforehand (hits on two pages or more) the other 45 core pages are read in the same way: 15 beside each of the next three questions.
