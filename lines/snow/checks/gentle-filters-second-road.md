---
claim: "clm-72hrdc45"
kind: "rebuild"
outcome: "holds"
ready: false
drops: []
evidence: ["work/S-0040/orchestrator/statement.md", "work/S-0040/rebuilder/cone.md", "work/S-0040/rebuilder/check_identities.py", "work/S-0040/rebuilder/search_poly.py", "work/S-0040/rebuilder/search_strict.py", "work/S-0040/rebuilder/output.txt", "work/S-0040/critic2/referee2.md", "work/S-0040/orchestrator/reading.md"]
work: [{"part": "all", "model": "anthropic/claude-opus-5-6", "effort": "unknown", "tool": "Claude Code", "hours": "unknown", "cost": "unknown"}]
---

## What I did

A helper got only the statement and tried to prove or refute it. A referee who saw nothing else went through the new proof. The lead did each step again by hand.

## What I found

**The claim holds, by a second road.** The old proof uses the shape of the set of sharp states (topology) and the theorem of Alfsen and Shultz. The new one uses neither. It counts levels and ends with the theorem of Koecher and Vinberg on self-dual homogeneous cones.

**The heart:** two sharp states never fill more than two levels. If they filled k >= 3, a pair that does so the most would have |e+f|² = 4/k, but it is at least 2.

**Both conditions are needed.** The cone over a regular pentagon lacks filters for its edges; smooth cones that are not round lack sure filters.

**One side remark was wrong** and is marked in the text: u is the unit of an algebra that fits, not of every algebra with the same cone.

## What I did not check

The proof of Koecher and Vinberg, and its wording in a textbook. Whether somebody proved this before: several books and papers could not be read. All minds here were of one maker, the same as the author's.
