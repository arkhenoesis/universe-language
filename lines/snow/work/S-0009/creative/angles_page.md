# Do the angles close? A test with five or more contacts

**The gain over the plain four-contact bound is small.** On sheets a laboratory could have, five contacts gave at most 0.001 more, and 8 or 12 contacts 0 to 0.016 more. More contacts help much more than the angle law does. Its worth is that it shows what four contacts cannot see, not that it measures better.

25 December 2026, creative researcher. All data are invented. It rests on Theorem K ([proof.md](../proof.md): proved by hand, read by one critic, not by an outside expert). The closing law itself is known: Wirth and Dreiding, Elem. Math. 64 (2009) 160-170. Only the use for sheets is ours.

## 1. The test

**Need.** A flat sheet, five small contacts 1 to 5 in order on the rim. Not needed: the outline, the distances, the contact resistances.

**Measure five resistances.** Current through two neighbours, voltage between two other neighbours, voltage divided by current: r(12|34), r(23|45), r(34|51), r(45|12), r(51|23). Better: also swap the current and voltage pair and take the mean. With the order right, all five are positive. A clearly negative one means a wrong order or a contact far from the rim: stop there.

**Compute,** for a conductance m that you want to test (per square), three triangles with the sides 1, exp(-pi m A), exp(-pi m B):

| Angle | A | B |
| --- | --- | --- |
| a (contacts 3, 4) | r(12\|34) | r(23\|45) + r(51\|23) |
| b (contacts 3, 5) | r(12\|34) + r(45\|12) | r(51\|23) |
| c (contacts 4, 5) | r(45\|12) | r(34\|51) + r(51\|23) |

The angle is the one opposite to the side with B: cos = (1 + E_A^2 - E_B^2)/(2 E_A), with E_A = exp(-pi m A) and E_B = exp(-pi m B).
- If a triangle cannot be drawn, the four-contact bound already says: some spot is below m.
- If all three can be drawn, look whether the angles **close**: the largest at most the sum of the two others, and all three together at most 360 degrees.
- **If they do not close, some spot conducts worse than m.** The largest m at which they still close is the certificate: some spot is at most this good.

**Example** (a ring of five resistors 0.3, 0.3, 30, 30, 0.3, found by critic 2). The readings are 0.1478 four times and 0.00148 for r(51|23). At m = 1 the angles are 37.03, 77.92 and 37.03 degrees. Since 37.03 + 37.03 = 74.06, there are 3.86 degrees missing. They close at m = 0.951. Four contacts alone only give 1.036. ([angle_example.py](scripts/angle_example.py))

**More contacts.** Pick two contacts a, b. With L_kl = exp(pi m d_kl), d the resistance between k and l, put for all others C_kl = (L_ak L_bl + L_bk L_al - L_ab L_kl)/(2 sqrt(L_ak L_bk L_al L_bl)). These are the cosines of the angles. The test is passed if C has no negative eigenvalue (digger). It agreed with the direct test on 3077 sheets.

**What you may conclude if they do not close**

| Cause | Fakes a poor spot? |
| --- | --- |
| a poor or thin place, a poor layer near a contact | no, that **is** a poor spot |
| a hole or an inner crack | it counts as a spot with conductance 0 |
| a crack that starts at the rim | invisible: it only changes the outline [P] |
| a wide metal contact | no in our trials (value stayed 1.0000), and none is expected: metal is a very good spot |
| contacts not on the rim | no, on an even sheet: about 2800 cases with 1, 2 or all contacts inside, never below 1. Large shifts often give a negative reading. On uneven sheets not tested ([angle_inside.py](scripts/angle_inside.py)) |
| two contacts exchanged | shows as negative readings (3 of 5, 6 of 20) |
| noise | **yes**, see below |
| a thick sample, layers, a magnetic field, drift | outside the theorem: nothing may be concluded |

So a wide or misplaced contact was expected on this list, but in these trials it did not cause a false alarm. It can hide a poor spot.

**If they do close,** nothing is proved. The sheet may still have poor spots.

## 2. How much more than quartets?

Square of side 1, conductance 1, one fault, contacts evenly spread. Smallest certificate, exact readings, *quartets / with K*:

| Fault | 5 contacts | 8 | 12 |
| --- | --- | --- | --- |
| disc radius 0.2, conductance 0.5 | 0.814 / 0.814 | 0.805 / 0.799 | 0.805 / 0.799 |
| disc 0.2, conductance 0.01 | 0.571 / 0.571 | 0.557 / 0.544 | 0.557 / 0.542 |
| disc 0.1 near the rim, 0.01 | 0.933 / 0.933 | 0.735 / 0.721 | 0.658 / 0.642 |
| strip 0.1 wide, 0.3 | 0.759 / 0.758 | 0.701 / 0.701 | 0.702 / 0.690 |
| thin strip 0.0125, 0.03 | 0.713 / 0.712 | 0.653 / 0.651 | 0.658 / 0.654 |
| inner crack, length 0.4 | 0.815 / 0.815 | 0.815 / 0.812 | 0.816 / 0.808 |
| inner crack, length 0.8 | 0.499 / 0.499 | 0.501 / 0.496 | 0.492 / 0.477 |

**With noise.** Every reading has its own error of 1 percent (and at least 0.0002), and we keep only what stands by 4 errors. Median of 30 to 300 draws, quartets / with K:

| Fault | 5 contacts | 8 | 12 |
| --- | --- | --- | --- |
| disc 0.2, 0.01 | 0.585 / 0.585 | 0.565 / 0.553 | 0.562 / 0.549 |
| disc 0.1 near the rim, 0.01 | 0.955 / 0.955 | 0.749 / 0.735 | 0.668 / 0.651 |
| inner crack 0.4 | 0.835 / 0.834 | 0.828 / 0.825 | 0.826 / 0.817 |

At 3 percent the picture is the same. All rows: [angle_noise_5_8.txt](scripts/angle_noise_5_8.txt), [angle_noise_12.txt](scripts/angle_noise_12.txt).

- **How large must the fault be?** Size alone does not help. The faults that quartets see poorly, K sees poorly too. In no case here did K find a fault that quartets missed.
- **Where is the gain larger?** For contacts in odd places. 1466 random round sheets with a round core, five contacts: K lowers the certificate by 0.2 percent in the middle case and by 4 percent or more in one of 100. The best a climb found is **9 percent**, with four contacts crowded together and one far away, around a core that hardly conducts. For 8 contacts: 1.4 percent, 6 percent, and 13 percent. ([angle_gain.py](scripts/angle_gain.py))
- **How small must the error be?** Small against this gain. A gain of 0.01 is lost if the certificate itself is uncertain by that much: here at about 1 percent error per reading and 8 contacts.
- **Warning: the rule "4 errors" is too soft for K with many contacts.** On an *even* sheet it claimed a poor spot falsely in this share of draws:

| Contacts, error | quartets | all contacts at once |
| --- | --- | --- |
| 5, 1 or 3 percent | 0 of 1000 | 0 of 1000 |
| 8, 1 percent / 3 percent | 0 / 2 of 300 | 3 / 3 of 300 |
| 12, 1 percent / 3 percent | 1 / 3 of 100 | **9 / 18 of 100** |

  The false values are close to 1 (never below 0.98). The reason: the test picks the worst direction out of many, and noise always offers one. So with 12 contacts the limit must be set by simulated even sheets with the same errors, and then part of the gain is lost. I did not work this out. ([angle_faults.py](scripts/angle_faults.py))

**Advice to a laboratory.** Use more contacts and the four-contact bound first. Add the angles if the numbers are there anyway: they cost no further measurement. Who knows the outline should use ordinary tomography, which says more.

## 3. Does the angle law meet the pleccative border?

**Only by its form.** Pleccative: amounts of three kinds leave the rest Q = max(0, 2 x largest - sum). So Q = 0 means "the largest is at most the sum of the two others". That is the first half of the angle law. But:

- **The second half is missing.** Angles must also add up to at most 360 degrees. Pleccative arithmetic has no such upper limit. The ring example shows that it matters: with contact 3 at infinity and corner 5 the angles are 77.92, 154.61, 154.61. As amounts they balance, Q = 0. As angles they fail, by 27.13 degrees.
- **Q depends on the view.** The same table gives Q = 3.86 at one corner and Q = 0 at another. "Closes or not" is the same from every corner. So Q is not the quantity behind it.
- **Nothing pleccative does any work.** No pushes, no kinds that cancel, no order that matters. There are three angles because three faces meet at a corner of a tetrahedron.

*What is true:* both ask whether given lengths can close. Q = 0 asks it for arrows in a flat plane, the angle law for arcs on a sphere. For small angles the sphere looks flat and the two agree. This is old geometry, and it does not make the pleccative arithmetic a cause of anything here.

## Limits

One shape (a square) with one fault at a time, and round sheets with a core. Each fault in the tables stands in one place only. The sheets of the climb were picked to help K. No measured data were used.
