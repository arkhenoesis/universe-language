# S-0019: attack on "real worlds have no silent step"

> **After the critic (lead):** read "undoable" as "undoable by a step of the same thing"; "the sign is never turned" holds only if the second step knows nothing of the first; "twice" on the chips is calculated, not measured; the example is in print. See the [record](../record.md).

Main worker, 25 December 2026, anthropic/claude-opus-5-6. Outcomes were fixed in [criteria.md](criteria.md).

## Choice

**clm-kmm94wtp.** It says "every", and one example can decide it. Three claims rest on it directly (clm-jx7gb7zv, clm-24ewwq7j, clm-kbnqrq8x). The core claim clm-s862emys, "only complex quantum theory remains", uses the same sentence.

Read in full and left:

- **clm-qcrehaua** (n-2 loads show a loop sign; 13 rest on it): I saw no gap in the proof; far from nature.
- **clm-mkm5h8km** (missing copies; core): it silently needs copies that are not linked among themselves. Perhaps a gap, but the claims on it use simple copies. A clue for later.

## Attack

**1. Undoable steps (reading R1, the record's own definition).** My own proof, without the theorem that the record calls standard:

An undoable step sends sharp states to sharp states. Let a sharp state be the table u_i u_j. The answers stay, so u_i² stays. So place ij is only multiplied by +1 or -1. Among states with all u_i > 0 this sign cannot jump, and these states span all tables. So the step multiplies each place by a fixed sign. Twice gives +1 everywhere: nothing. This holds for every finite number of levels, also for two.

Complex: diag(1, i) done twice turns the sign of place 12. Quaternions: the same step. Balls of dimension 3 or more: a quarter turn about the axis. All hold.

**2. All steps (reading R2).** Take a real two-level thing. Ask the question and forget the result. No chance of an answer changes. But "both together" is wiped out, and doing it twice does not bring it back. So by the words on the page, real numbers are not removed.

If answer i is sure, it must stay sure, so each part of the step is a diagonal table. Place ij is multiplied by a real number g between -1 and 1; twice by g², between 0 and 1. So "both together" can fade, but after two times its sign is never turned. In a complex world it can be.

**3. Program.** [steps.py](steps.py) searches among all steps for 2 and 3 levels, without assuming their form ([output](steps.out)). Control: in the complex world it finds a violation, as it must.

| World, levels | Undoable steps only | All steps |
| --- | --- | --- |
| complex, 2 | 1.414 | 1.414 |
| real, 2 | 0.000 | 0.707 |
| complex, 3 | 1.414 | 1.414 |
| real, 3 | 0.000 | 0.816 |

The numbers say how far two times are from nothing. [signs.py](signs.py) checks all sign tables for 2 to 5 levels, the quaternions and balls ([output](signs.out)).

## Result: NARROWER THAN STATED

- **True** for undoable steps, in all parts.
- **False** for "every step", if a step may lose something. The first and third sentences then fail.
- **A missing word, not a wrong proof.** The founding record defines a step as "an undoable change". The claim page, its scope and the theme page why-quantum do not say it. The record's public link gave 404. Its sister clm-y2rt84xs says "undoable".
- **How sure:** very sure of both halves. The example is three lines by hand.

## What rests on it

- **clm-s862emys (core):** its proof file says "undoable", its page does not. As worded on the page, a real world passes the fourth sentence too, by forgetting. The theorem in the proof file is untouched.
- **clm-jx7gb7zv, clm-kbnqrq8x:** the same missing word.
- **clm-24ewwq7j (core; atomic clocks):** real steps always lose a little. So "spares the answers and is not undone" is not enough as evidence. The sign must turn, or the step must be shown to be nearly undoable. By textbook knowledge clocks show the turn; I looked up no data.
- **clm-zheqcecr (chips):** the claim stands. Its record compares 1.98 with "0 in place of 2" for real numbers. With loss allowed the real limit is 1, not 0. 1.98 is still far above it.

## Not checked

- Whether the small change of the spared answer on the chips (up to 0.0155) moves the limit of 1.
- The other parts of the proof of clm-s862emys, and the claims below it.
- Prior work: no search. Look-ups, 2 of 8: arXiv 1304.5977 (abstract; it does not settle the word "step"); the claim's public link (404).
- I knew the record's proof and had the example in mind before writing the criteria. One mind of one maker.

## For the owner

The programme says: a world with ordinary numbers cannot have a change that no answer shows and that is still there after doing it twice. This is one of four reasons why nature needs complex numbers.

I tried to break it. For changes that can be undone, it is right. I proved it again in another way.

But the page says "every change". That is too much. Look at something and forget what you saw. No answer changes, yet something is lost, and looking again does not bring it back. This also happens in a world with ordinary numbers.

So one word is missing: "undoable". The old record has it, the public page does not. The same word is missing on the page of one core claim. No proof falls, and the measurement on real chips still stands.
