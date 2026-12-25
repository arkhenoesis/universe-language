# S-0024: what would break clm-fn9ndfe6?

Main worker, 25 December 2026, anthropic/claude-opus-5-6. Written before any program and before any look-up.

## Six candidates

| Claim | Says | Shortcut I suspect |
| --- | --- | --- |
| **clm-fn9ndfe6** (core) | satellite clocks and tower clocks limit the misfit of the gravity effect and of the speed effect to 2.4 in 10,000 each | speed is counted from the Earth's centre only; the page does not say so |
| clm-zatqhs3w (core) | a field of limited range has at most 8 in 10,000 of the Sun's pull | limits read by eye, and taken one after another; its Cassini part is ground we already covered |
| clm-93qktk6e (core) | corrected data favour "no variation" by 7,700 to 1 | errors of 21 values taken as independent |
| clm-kaa9hh5y (core) | ceilings for smooth changes of four constants | one fixed starting time for the gradient |
| clm-ahgnp3jg (core) | light losses decide whether real quantum models are refuted | lost events count as zero; the end stations lose nothing |
| clm-v5u7qxug (core) | planar curvature below 0.00003 | the old, random part of the pattern taken as plain chance |

**Choice: clm-fn9ndfe6.** The list of open checks says 16 claims use it. It speaks about two real measurements. Printed numbers can decide. A fault would matter, because clm-jybypyey calls the whole matter "settled" on this ground, and clm-6azpv78x builds a further limit on it.

## Seen before (this is not a blind test)

I had read the claim page, its founding records (U-0044, U-0029, U-0051), the program of U-0044, and the pages that rest on it. I made a rough estimate in the head: the cross term of the Earth's speed and the satellite's speed is up to about 50 times the signal used. So I expect an effect. I had not yet read the papers in this session. I know from memory that tests of a preferred frame with satellites and stored ions exist.

## The exact statement

Law: y = -(alpha U + beta K)/c^2, K = v^2/2, the same alpha and beta for all clocks.

- **P1** Galileo's eccentric orbits measure alpha + beta = (0.19 +- 2.48)e-5.
- **P2** The Tokyo tower measures alpha = (1.4 +- 9.1)e-5.
- **P3** So alpha = (1.4 +- 9.1)e-5 and beta = (-1.2 +- 9.4)e-5, correlation -0.965.
- **P4** Both are below 2.4e-4 in the 95 percent joint region.
- **T** "existing clock tests bound both".

## Conditions

On the page: linear, weak field, one alpha and one beta for hydrogen and strontium, normal errors, independent. In the record U-0029, not on the page: "a common inertial or modeled geocentric frame".

## Fair readings of "speed"

- **E:** speed from the Earth's centre. This is how the satellite paper computes.
- **S:** speed from the Sun (the centre of mass of the solar system).
- **C:** speed from the frame in which the cosmic background is even (about 370 km/s).

If beta is not zero, the law cannot hold in all three at once. So a reading must be chosen. A reader of the page cannot know which one.

## What counts

- **BROKEN:** P1 or P3 is wrong in reading E too; or a fair reading leaves alpha or beta above 2.4e-4 with all published tests counted (P4, T false).
- **NARROWER THAN STATED:** P1 and P3 are right in E, but in S or C the satellite number is not alpha + beta by more than its own error (factor before beta outside 0.9 to 1.1 for the printed orbit), and naming the frame mends it.
- **HELD:** the factor before beta stays within 0.9 to 1.1 in all readings; or only the last digit changes.
- "The limits could be much stronger" is a remark, not a fault. An upper limit stays true.
- For what rests on it: a claim is **reached** if it adds two rows that are true only in different frames.

## Likeliest weak places

1. The frame (P1, P3).
2. The definition of alpha in the satellite paper: a share of the gravity part alone, or of the whole signal. That would be a factor of 2.
3. The Sun's own potential for the satellites, if alpha is not zero.
4. Other published tests of beta under the same "all clocks alike": then beta is far smaller, and alpha follows from Galileo alone.
5. Rounding: beta at the edge of the 95 percent region may be 2.43e-4, not 2.4e-4.

## Test of the program

Known answers: with the Earth's speed set to zero the factor before beta must be 1. For a circular orbit in reading E the signal must vanish. Planted alpha and beta must come back.
