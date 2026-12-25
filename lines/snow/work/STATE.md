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
| [S-0008](S-0008/record.md) | How much must a sum leave open so that three kinds can live with free grouping? | sets: record and finding `three-signs-need-sums-that-are-wide-open` written, critic 2 attacks; odds: the search waits for plan_v4.md and its planted tests | openness 0 for two kinds, exactly 1 for every finite number from three on (whole and rational sizes); needs "equal kinds add"; partly an old theorem (ends of groups) |
| S-0009 | Is there one law for any number of contacts, with S-0006 as the case of four? (Conjecture K: with conductance at least 1, the matrix exp(pi d) with zero diagonal has exactly one positive eigenvalue) | [proof](S-0009/proof.md) written; [critic 1](S-0009/critic/critique_proof.md) found no error, all points are closed; [record](S-0009/record.md) attacked by critic 2 and repaired; new test beyond quartets passed (2400 of 2400 good tables obey, the control sees 72 breaches that no quartet shows); before the commit it needs the blind rebuild; own aimed test ([aimed.txt](S-0009/orchestrator/aimed.txt), contacts at the poorest piece of rim): six good sheets 1190 of 1200 obey, 10 unresolved, no violation; control: 454 violations on five sheets with a rim below 1. Two earlier tests (few_contacts, grow_conv) could not decide and count for little; blind test by the rebuilder is running | - |
| S-0010 | Not chosen yet. The first candidate ("closed rounds": what is known if every place adds a private unknown) is in print since 2009 and dropped ([prior_art_rounds.md](S-0010/digger/prior_art_rounds.md)) | three new candidates asked from the creative researcher | - |

## Who does what now

| Role | Task |
| --- | --- |
| Main worker | S-0008: two of eight planted tests failed, no free start was run; plan_v4.md with a stronger climb, tested on planted tables it has not seen. Last change: if this fails, no search |
| Creative researcher | S-0009/creative/inner_uneven.md, then S-0010/creative/candidates.md |
| Digger | two source gaps, then S-0010/digger/data_candidates.md: public data where a balance is seen from inside. Done: [audit of all sources](SOURCES_AUDIT.md), 14 corrections, all worked in |
| Critic 1 | rests; next: plan_v4.md of S-0008 |
| Critic 2 | S-0008/critic/critique_conclusion.md: the record and the finding on open sums |
| Rebuilder | S-0009/rebuilder: blind test of K |

## For a new session

- The archive is unpacked outside the repository, in the owner's folder for material of this line (`snow-material/pleccative-zip`), with downloads beside it. SHA-256 of the archive: a836b0a8e8bebba24d36b16aa4d5d7f91925d7e373917b3716ea025c29f481a0.
- Before each commit: `work/check_private.sh PATTERN_FILE` (the file with private words lies in the same outside folder), `python3 tools/crowd.py test snow`, `git status` (only `lines/snow/` may change).
- Heavy runs: one at a time, in idle time with a hard memory cap (the owner's `quiet.sh`).
- Zenodo refuses downloads from this network (error 403). We do not go around it. Data there must be fetched by the owner or found elsewhere.
- Two papers near S-0006 could not be read, their servers refuse automatic requests (we stop there): Koon and others 2013 (doi 10.1063/1.4826490) and Tang 2026 (zenodo.org/records/25023290). Do not write "new" about S-0006 before somebody has read them.
- Look back over S-0001 to S-0005: [LOOKBACK-1.md](LOOKBACK-1.md). The next one is due after S-0010.
- The file server of Furman University (Sitton 1996) answers with a robot check: a refusal, do not ask again.
