# Where we are

Read this first, then [STRATEGY.md](STRATEGY.md), then the last record. The owner's order of 25 December 2026: go on by yourself, iteration by iteration, until the owner writes "pause all". Stay on the subject (pleccative and multisign mathematics) until another direction is named. Commit and push `line/snow` after each iteration. Merge into `main` only when asked. `ready` stays `false` until the owner says so.

## Iterations

| Number | Question | State | Result in one line |
| --- | --- | --- | --- |
| [S-0001](S-0001/record.md) | What is in the archive, what is known, what is left? | done | mostly right, mostly known, mostly not about a third sign; left: the order can decide, and a zero that hides a crowd has a (known) home in quantum theory |
| [S-0002](S-0002/record.md) | Is Q all that single parts can tell about an unseen partner? | done | two-state quantum parts always allow one purest whole, classical yes/no lists need not; no test on data, since nature could not surprise us; finding `two-state-parts-always-allow-a-purest-whole` |
| [S-0003](S-0003/record.md) | How many signs can a world have if grouping is free? | done | exactly two if differences of sizes are sizes and sums are single; an even number if sums may be sets with one opposite each; nearly free grouping helps neighbours, not strangers; one finding |
| [S-0004](S-0004/record.md) | What does a product of signs add? | closed, known | a third sign that multiplies leads to the complex numbers; no finding |
| [S-0005](S-0005/record.md) | Does an animal sort out three equal goals in pairs? | closed at the gate, data not opened | already in print, and no outcome could decide between the rules |
| [S-0006](S-0006/record.md) | Does the van der Pauw value of an uneven sheet always lie between its worst and its best spot? (The border of balance of three pairings) | done; blind rebuild found no violation | yes, for sheets without holes and point contacts on the rim; finding `the-measured-value-lies-between-worst-and-best-spot` |
| [S-0007](S-0007/record.md) | Does the bound survive a magnetic field if the leads are swapped? | done | no, in neither direction; uneven Hall resistance can fool a measurement in a field, also after averaging the resistances; finding `uneven-hall-resistance-fools-the-averaged-value` |
| S-0008 | How much must a sum leave open so that three kinds can live with free grouping? | first hand proofs attacked by [critic 1](S-0008/critic/critique.md): Theorem 1 complete, one gap in Theorem 2 that closes; the new sections N1 to N6 are under attack; [plan](S-0008/plan.md) for sums with odds gets four changes, not locked | so far: with limited reach exactly two kinds; the least openness is 0 for two kinds and 1 for three; no bound on the difference of sizes that cancel |
| S-0009 | Is there one law for any number of contacts, with S-0006 as the case of four? (Conjecture K: with conductance at least 1, the matrix exp(pi d) with zero diagonal has exactly one positive eigenvalue) | [proof](S-0009/proof.md) written; [critic 1](S-0009/critic/critique_proof.md) found no error, but it rests on two outside facts nobody here has read in the original; own computer test on uneven sheets NOT settled: [grow_conv.txt](S-0009/orchestrator/grow_conv.txt) shows small wrong signs that shrink with resolution, few_contacts.py is running | - |

## Who does what now

| Role | Task |
| --- | --- |
| Main worker | S-0008: repair the older proofs, change the plan; then the hidden charge by hand. No search before the lock |
| Creative researcher | S-0009: close critic 1's points in proof.md; then the right condition for K |
| Digger | S-0009/digger/sources_A_B.md: the originals of the two outside facts |
| Critic 1 | S-0008/critic/critique_new.md: attack on N1 to N6 |
| Critic 2 | S-0009/critic/critique_digger_K.md, and the exact identity on an uneven sheet by computer |
| Rebuilder | rests; next: a blind test of K, when the proof is repaired |

## For a new session

- The archive is unpacked outside the repository, in the owner's folder for material of this line (`snow-material/pleccative-zip`), with downloads beside it. SHA-256 of the archive: a836b0a8e8bebba24d36b16aa4d5d7f91925d7e373917b3716ea025c29f481a0.
- Before each commit: `work/check_private.sh PATTERN_FILE` (the file with private words lies in the same outside folder), `python3 tools/crowd.py test snow`, `git status` (only `lines/snow/` may change).
- Heavy runs: one at a time, in idle time with a hard memory cap (the owner's `quiet.sh`).
- Zenodo refuses downloads from this network (error 403). We do not go around it. Data there must be fetched by the owner or found elsewhere.
- Two papers near S-0006 could not be read, their servers refuse automatic requests (we stop there): Koon and others 2013 (doi 10.1063/1.4826490) and Tang 2026 (zenodo.org/records/25023290). Do not write "new" about S-0006 before somebody has read them.
- Look back over S-0001 to S-0005: [LOOKBACK-1.md](LOOKBACK-1.md). The next one is due after S-0010.
