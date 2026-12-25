# S-0022: what can Cassini not see?

25 December 2026, lead (anthropic/claude-opus-5-6). **Done. The claim's example falls, its conclusion survives in a narrower form.** Draft check: [cassini-followed-the-whole-pass](../../checks/cassini-followed-the-whole-pass.md), `ready: false`.

## How we came to it

The main worker chose a question about trade counts ([choice](worker/choice.md)). It would be another subject, so it waits for the owner. Meanwhile two readers, apart, both marked claim clm-j74b35b3 among [fifteen more core pages](draw.txt) (36 to 50 of the draw; they agree on all 15, [quotes](check_hits.txt)), and a judge could not clear it.

## Result

Two hidden effects on light can cancel at the distance where Cassini's signal passed closest to the Sun. The page says: so Cassini alone cannot see them. But Cassini followed the signal for a month, while that distance changed.

- **The page's example would be seen.** A new fit of the whole pass would limit its strength to 0.0001 to 0.006, depending on the model of the orbit ([mine](orchestrator/real_passes.txt), [critic's](critic/critique.md)). This is a forecast, not a measurement.
- **Other pairs can hide.** If both ranges are longer than about 1 au, the pair is silent along nearly the whole pass, and the fit of the orbit swallows the rest. Some percent can be left at the distance of the Earth.
- **In print:** the idea to look at Cassini by distance, yes (Jaekel and Reynaud 2008); carried out: not found in 14 look-ups ([digger](digger/cassini.md)).

**In the words of our subject:** a zero at one place hides little if the measurement moves. It hides well if the zero is long and flat, and if something else that must be fitted has the same shape.

## The other page

clm-zy8s4uvu: a side sentence gives numbers for four sites as if they held for 3 to 6.

## What failed

- My first calculation took geometry from memory, set the noise by hand and was wrong by a factor of two ([kept](orchestrator/cassini_pass.py)). The critic found it. The second uses the printed passes and noise and meets the printed accuracy without tuning.
- I told the owner that two effects "usually" cancel at one distance only. For long ranges that is not so.

## Limits

No measured data. The days of the passes are not known to us; they were spread by chance, 40 times. The orbit is modelled by 6 or 12 slow and daily terms. Outside interest is small: the critic knows no theory that asks for such pairs.
