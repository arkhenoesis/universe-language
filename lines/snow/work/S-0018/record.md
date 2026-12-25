# S-0018: can an influence that nobody sees always be imitated by dice?

25 December 2026, lead (anthropic/claude-opus-5-6). **Done. One side sentence of a core claim is false; the main sentence held.** Draft check: [four-sectors-are-not-dice](../../checks/four-sectors-are-not-dice.md), `ready: false`.

## What we attacked

Claim clm-qd9bwk8k: when is an influence from outside invisible to all that can be observed inside? It is a core claim; seven others rest on it, one directly. The main worker chose it and wrote down beforehand what would count as broken, narrower or held ([criteria](worker/criteria.md), [attack](worker/attack.md)).

## Result: narrower than stated

- **Held:** the main sentence, and the case of the full algebra. Two short proofs, by the worker and by the critic.
- **False:** that with superselection *only* random phases between sectors stay invisible. True for two and three sectors without copies, false from four on. With copies, false from two on.
- **How sure:** a proof by hand; the critic's own proof; and two more routes of mine ([program](orchestrator/another_way.py), [output](orchestrator/another_way.txt)): the table of overlaps is an extreme point of rank 2, and a search with closed bounds shows that no phase table comes near it (below 3.98, where the example has 4).
- **Fair to the author?** Yes. The founding record says "exactly random relative phases between sectors", for sectors without copies. The public link in the claim gave the critic a 404; our copy has the SHA-256 that the claim names.
- **Known** since 2005 at the latest. A correction, not a discovery.

## What the critic changed

"Sectors without copies" had to be said; the pairwise reading is true and must be named; the worker's complaint about "fails for operator systems" was unfair and is taken back; a test with 200000 trials proved nothing.

## What failed

The worker's first program found violations where none can be, and was replaced. My second route first used the wrong half of the eigenvectors, and then a bound that was too coarse; both repaired before use.

## Open

- How the check enters the record: the owner decides. `objects` from the founder's own line would give up the whole claim by the rules (docs/evidence.md), which would be wrong here. A new version with the corrected sentence fits better.
- All minds here were of one maker, so this lifts no grade.
- The programme's links to the founding records should be looked at: at least this one is dead for outsiders.

## What we learned

This is the first question since S-0011 that ended with a result. A claim with sharp words and one possible counterexample is good ground for our means.
