# Attack on the choice of S-0016

Critic: anthropic/claude-opus-5-6. Invented data only: [circuit](check_swap.txt), [survey and wrong readings](shared_noise.txt).

## Faults, by weight

**1. The ground survey does not test the claim, and can mislead.**
- "Most uneven sets pass" is almost sure beforehand. If it failed, we would blame electrodes, not the theorem.
- Unevenness is taken from the same readings. I built worlds where the swap law holds exactly and only the noise level varies between readings. The slope was 0.14 to 0.36, above the worker's cut (0.131) in 64 to 100 percent of worlds. With the true ground, or equal noise: 0.00. So the rival can win by an artefact.
- The 79 percent is for a guessed effect without shared noise. Our side wins by finding *nothing*: that needs an upper limit, not power.

**2. "Not unevenness" is too strong. The rival has a mechanism.**
Take one bad contact, 0.3 of the voltmeter's input resistance, and a voltmeter that leaks to ground. The even square passes (gap at most 2 percent). Of mildly uneven sheets 55 percent are sent back, of very uneven ones 64. The fault shows *because* the sheet is uneven.

**3. "It sees bad contacts" is too strong.**
With an ideal voltmeter, contacts of 10 to 10,000 times the sheet gave no gap (4e-9). A rectifying contact gives none either, if the current is truly set. Contacts show only through leakage, heating, injected charge or a source at its limit. With leakage between the leads, the even square needs a tenth of the input resistance, and only at two of four contacts; at the others symmetry hides it.

**4. "One reading 30 percent wrong" is mislabelled.**
The program has four readings, not eight, so both current directions are wrong. With one of *eight* wrong, the even square passes (gap 7 percent): caught in 0, 9, 20 percent at noise 1, 3, 5 percent. To fail, one reading must be wrong by a factor of 1.44 (both directions: 1.22).

**5. Would somebody outside care? As it stands: hardly.**
The theorem is old. Wikipedia already says the swapped readings check *repeatability*. What remains is one wrong sentence in a manual, perhaps in a standard: a paragraph, not a finding. Also, the ratio of the two *directions* does react to unevenness (worker's output: 1.0 to 4.0). The text must not mix the two.

## Where the claim ends

| Case | Equal halves? |
| --- | --- |
| uneven, holes, wide contacts, anisotropic, several linear layers | yes |
| constant thermal voltage or photovoltage | yes, reversal removes them |
| drift, heating by the current | no |
| voltmeter leakage | no, unless symmetric |
| field in one direction, or a magnet not reversed | no |

**A less obvious form sits in the last row.** At one field direction an even sheet without holes, contacts on the rim, still gives gap 0. An uneven *Hall* resistance gave a median gap of 10 percent (invented, strength 0.5). Uneven resistance alone gave 0.3 percent. There the gap does see one kind of unevenness. Not searched.

## What held

- The derivation: the second half is the first with pairs swapped. For a linear sheet without field the conductance table is symmetric, so both halves agree. My separate program: gap below 4e-10 for uneven sheets, below 1e-13 with holes, wide contacts, anisotropy.
- Very uneven sheets pass: 0 percent sent back at 1 and 3 percent noise, 0.8 at 5.

## Verdict: GO WITH CONDITIONS

1. The standard's own text must pair the readings this way *and* conclude "uneven". If not: STOP.
2. Drop the ground survey.
3. Claim only: "a pass does not show evenness; a fail does not name its cause".
4. Correct the 30 percent sentence.
5. Without a result beyond the theorem (fault 2 or the last row), searched and attacked, this ends as a short note, not a finding.
6. Without measured data it is mathematics. The owner's rule then bars a new finding before an outsider has read one.

Not checked: the standard, the manual, any table of a deliberately uneven sheet.
