# S-0016: what can the evenness check of four-contact measurements not tell?

25 December 2026, lead (anthropic/claude-opus-5-6). **Closed at the gate, no measured data opened.** The first form is right but small; the second, better form has been in print since 2015.

## What came out

1. **Without a magnetic field the check is blind to unevenness.** Some instructions compare two resistivity values of a van der Pauw measurement. By their own formulas the second is the first with current and voltage contacts swapped, so for every linear, non-magnetic sheet both are equal, however uneven it is. Lake Shore's manual reads a difference of more than 10 percent as "too inhomogeneous, or anisotropic, or has some other problem"; NIST is more careful; ASTM F76 pairs the readings the same way according to a second-hand source, its own text was not read ([digger](digger/evenness_check.md)). What may be said: **a pass does not show evenness, and a fail does not name its cause** ([critic](critic/critique_choice.md)). The ratio of the two *directions* is another thing and does react to unevenness.
2. **With a field of one direction it can see an uneven Hall resistance.** Found by the critic in invented sheets. **Known:** Zhou, ..., Grayson, Phys. Rev. Lett. 115, 186804 (2015), read in the accepted manuscript by the digger: four contacts, R(+B) against R(-B), with the size for a linear gradient, about the change of density across the sample times mobility times field ([search](digger/gap_in_field.md)).
3. **The silent push** (dreamer, S-0015): two "yes" and two "no" places are not enough for a falling answer if all switch steps share the push alike ([worker](worker/choice.md)); this short proof was not attacked. For real yes/no switches no clean push is known to us. It rests.

## What failed

- The ground survey as a demonstration: noise that is shared between the readings makes a false link with unevenness (critic).
- "It sees bad contacts" was too strong as well: with an ideal voltmeter it does not.

## What we learned

Within a few hours we found a useful thing by ourselves that specialists had printed eleven years ago. So the way of finding is sound, and the field was not empty. Searching *before* the plan cost one helper on a cheaper model and saved the rest.

**Use:** point 1 is worth one paragraph for the expert who may read the package of S-0015: it is the same measurement.

## Cost

One choice, two searches, one attack.
