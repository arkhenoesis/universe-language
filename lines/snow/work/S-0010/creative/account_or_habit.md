# Is the zero kept, or does it just happen? A test on the DNA of bacteria

25 December 2026, creative researcher (anthropic/claude-opus-5-6). An idea, no data opened. Marks: **[P]** by hand here, not attacked; **[full]** the paper's page was read through a reading tool; **[search]**, **[abstract]** = only that much seen; **[memory]**.

## Question

One strand of a bacterium's DNA holds almost as many G as C. The two arms of the ring lean in opposite ways: one has too many G, the other too many C, and the sum is nearly zero. **Is this zero an account, so that one arm makes up for the other? Or a habit: each arm leans by its own local cause, and the sum is small only because the arms are about equally long?**

From inside one cannot see the difference while the halves are equal. So look where they are not.

## The simplest case

A ring of 100 letters. The lean is (G - C) per 100 letters.

| | long arm, 60 | short arm, 40 | sum |
| --- | --- | --- | --- |
| halves equal, 50 and 50 | lean +5 | lean -5 | 2.5 - 2.5 = 0 |
| **habit** | +5 | -5 | 3 - 2 = **+1** |
| **account** | +5 | **-7.5** | 3 - 3 = **0** |

So one number decides. Plot ln(lean 1 / lean 2) against ln(length 1 / length 2), sizes only. **Habit gives slope 0, an account gives slope -1.** [P]

## What could be measured

- *Leans and arm lengths:* SkewDB, a public table for more than 28,000 chromosomes and plasmids, with a lean for each arm and the share of the arms (PMC8941118 [full]). The paper says that in about 250 chromosomes one lean is at least three times the other, and in about 100 one arm is at least three times as long. As far as the reading tool showed, it does not set the two against each other.
- *Turning points found without the lean:* dif sites, predicted in 578 genomes (BMC Genomics 12:19 [search]); the start gene dnaA.

**The trap [P].** A wrongly placed turning point fakes an account. Let the true arms be 50 and 50, both leaning 5, and put the mark at 60. Then arm 1 reads (50 x 5 - 10 x 5)/60 = 3.3 and arm 2 reads 5. The ratio is 40/60: exactly slope -1, from nothing. So the ready table alone must not be used.
**The way out [P].** Measure each lean only in the middle half of its arm. In the example these are places 15 to 45 and 70 to 90: both read 5, slope 0. An account would still show. This works while the mark is wrong by less than a quarter of the arm.

*Plan in short:* marks from dif and dnaA; one genome per genus, since relatives are not independent; invented rings with habit, with account and with wrong marks first; then lock; then open. If the scatter is about as large as the spread of the arm lengths (a guess), 200 genomes give the slope to about 0.07.

## Rivals between 0 and -1, without any account

Added 25 December 2026, still before any look at the data. All [P], by hand, not attacked. m = ln(length 1 / length 2).

**1. The lean changes with the distance from the start of copying** (say, parts copied early wait differently or are present in more copies). Let the lean be 1 at the start and fall evenly to 1 - f at the end of an arm of 50. The middle of an arm of length L lies at distance L/2. For nearly equal arms

    slope = - (f/2) / (1 - f/2):   f = 0.2 gives -0.11;  f = 1/3 gives -0.20;  f = 0.5 gives -0.33;  f = 1 gives -1.

*By hand:* arms 60 and 40, f = 0.4. The middles lie at 30 and 20, the leans are 0.76 and 0.84, the slope is -0.100/0.405 = -0.25. **So a lean that falls by a third already reaches the edge of my bet. This is the most serious rival.** If the lean rises with distance, the slope is positive.
- *It has no free number:* f can be read inside the arms of rings with equal arms, before the unequal ones are opened.
- *Way out:* compare both arms at the **same distance from the start**. Then this rival gives 0, an account still -1. (If the distance from the end is what counts, compare there. Do both.)
- A wait in one strand that is the same all along the arm gives 0.

**2. Pieces that moved.** Here the kind of move decides.
- *A flip across the start or the end* turns the piece over **and** carries it to the other arm. Both change the sign, so its lean is right again at its new place. The arm lengths change, the leans do not: slope 0 at once. So the flips across the marks do not mix the arms.
- *A piece that moves to the other arm without turning, or a mark that moves while the letters stay,* leaves every letter in its strand. So the sum of the ring cannot change. *By hand:* 50 and 50, lean 5; ten letters go over. The long arm has (50 x 5 - 10 x 5)/60 = 3.3, the short one 5: **slope exactly -1, by plain arithmetic.** Later changes of letters pull it back to 0. If a share p of the inequality comes from such moves, and their age is t against a healing time T, then whole arms give about -p e^(-t/T). A clock, not an account.
- *A flip inside one arm* lowers its lean by the factor 1 - 2q, with q the share turned. That is scatter, and slope 0 as long as q does not depend on the length of the arm.
- *Way out:* moved pieces change the **sign** of the lean in patches, an account changes its **size** everywhere. So cut the arms into pieces of about 20,000 letters and compare the typical size, without the sign. (With half the letters G or C, chance alone gives about 0.01 there, against a lean of 0.05.) If the mark moved, the wrong piece lies at the end of an arm, and the middle half does not see it.

| Cause | Middle halves | Same distance from the start | Size in small pieces, same distance |
| --- | --- | --- | --- |
| habit | 0 | 0 | 0 |
| lean falls with distance | -(f/2)/(1 - f/2) | 0 | 0 |
| pieces moved without turning | down to about -p | down to about -p | about 0 |
| account | -1 | -1 | **-1** |

**So the plan needs three readings, not one.** Only the last column separates an account from all rivals named here. Small pieces add chance to the size, more so where the lean is weak. This pulls the slope towards 0, so the invented rings must show how much of a true -1 is left.

**My bet stays:** slope between -0.2 and +0.2 in the middle halves. A second one, also before looking: at the same distance from the start, between -0.1 and +0.1.

## What would surprise

- **My bet, written before looking: slope 0, between -0.2 and +0.2.** Nature can prove it wrong.
- Near -1: something holds the sum of the whole ring at zero, and an arm "knows" the other. Nobody I found expects this.
- In between: see the rivals above. Most likely the lean falls with distance, or pieces moved not long ago.

## Strongest reason against

"Of course it is a habit: letters change where the DNA is copied, and no cell counts its G." Then we learn only what biologists would bet on. Also, bacteria keep their arms nearly equal, so few rings carry the test; and pieces that flipped lately carry the wrong lean into an arm. I still think it is worth it. The cause of this zero is called unsettled in the SkewDB paper itself. A model of 2025 derives the zero from equal arms (arXiv:2502.21125 [abstract]); that fits slope 0, as far as the abstract shows. In two searches I found nobody who made this test. That is little.

## Why it belongs to our question

It is "what can a zero hide" with an answer from nature: a zero can hide two large leans, and unequal halves show whether anything guards it. The same trick works for any zero made of two parts. If habit wins, somebody who sees one arm learns nothing about the other. If the account wins, one arm and its share of the length tell the lean of the other.

**No third sign.** Two signs do all the work.

## In our claims

crowd.py search for DNA, genome, bacteria, strand, "conserved total", "global constraint": nothing on DNA. Near in thought: clm-pm9358dx and clm-fj774rh2 (what a part can read of a conserved whole), clm-u5h65mg5 (a mean that vanishes in an even medium). All are models; none asks whether a measured zero is guarded.

## First step, one hour

The digger asks whether somebody has set the leans of the two arms against their lengths. If yes, we read the answer. If no, the main worker builds the invented rings.

## The same question elsewhere: already asked for sunlight

I looked for a second zero with unequal halves, and found a famous one. The northern and southern half of the Earth reflect almost the same sunlight, although the north has more bright land and dust. Southern clouds make up for it. Account or habit?

Specialists already test it our way: change one half and see whether the other follows.
- 2021: the equality is unlikely to be chance, but no mechanism was found (Datseris and Stevens, AGU Advances [search]). Only 3 percent of random pairs of halves are as equal (quoted in the paper of 2025 [search]).
- 2024: natural experiments speak against low clouds outside the tropics as the guard, within years to decades; some evidence for high tropical clouds (Geophysical Research Letters [search]).
- 2025: over 24 years the north darkens faster, and the clouds do not fully make up for it (Loeb and others, PNAS, doi 10.1073/pnas.2511595122 [search]).

So there is nothing for us to do there. But two lessons for this page. (1) The method is sound; others use it on a real zero. (2) A guard may be slow. "No account" holds only for the time watched. For the DNA this means: slope 0 excludes an account that works faster than the arms change their lengths, not a slower one.
