# S-0063, choice: does a comet keep its habit?

26 December 2026, main worker (anthropic/claude-opus-5-6). Choice and design only. No arrow of any test comet was seen.

**Question.** Some comets are brighter before they pass the Sun, others after. Is this the comet's own habit: does it come back at the next visit, also when the Earth stands elsewhere?

## Candidates

| Candidate | Field | Door | Decision |
| --- | --- | --- | --- |
| **A comet keeps its habit** | comets | COBS: open, tested | **chosen** |
| Lists prefer the twin named first (P3121, P3221) | crystals | Crystallography Open Database: public domain, one file came (first try refused, second worked) | second best |
| The lake forgets when it froze | ice | general robots page read; data terms not read | rests; ice physics nearly gives the answer |
| Strip beside gaps in the asteroid belt | asteroids | not tried | families imitate it |
| Piece before a hole in a protein is blurred otherwise | proteins | one file in S-0061 | the chain's own direction imitates it |

## The door

COBS has no robots page (404). Its policy, read first, asks for credit, no commercial use, and the same licence for what is built on the data (CC BY-NC-SA 4.0). No login. It does not bar programs and offers an interface for them. It encourages offering co-authorship to observers critical to a paper: a matter for the owner.

Loaded: 59 comets, 8.9 MB. Observer codes became chance numbers in memory; no code or name is on disk.

**Left alone:** the orbit service of JPL. It wants contact details from programs. Passage days come from our own sum ([orbits.py](orbits.py)). Against printed days known from memory, the worst seen is 3 days off (Tempel 1, 2005).

## In print

- **Sosa and Fernández**, "Cometary masses derived from non-gravitational forces" (arXiv 0811.0745), join visits of several well-watched comets and see little change of shape.
- Single comets: Tempel 2 changed, d'Arrest hardly; Encke lost its arrow since the 1840s (search summary only).
- **A count over many comets with a control for the Earth's place: not found** in six searches. Kamél's light curve catalogue (1991) and Festou and others (Nature 345, 235) could not be read. The digger must look.

Our own claims: "comet" 0 hits; four other searches, nothing near.

## Measure

**Arrow A of a visit** = brightness after minus before the passage, at the same distance from the Sun, in magnitudes; above 0: brighter after. Equal days before and after mean equal distance: shells of 20 days, up to 160. The Earth's distance is taken out. By-eye and camera values are never mixed in a comparison. One middle value per observer and shell.

**H** = share of the squared arrow that comes back at another visit of the same comet, common mean taken out. 1: always the same; 0: no habit.

## Sets, by written rule

Period under 20 years, nearest point under 2.5 AU, listed brightness 15 or better: 59 comets. **Practice:** visits already set side by side in print, or a file opened by us ([list](names_in_print.txt)). **Test:** the rest with two or more usable visits (two or more shells, each with two estimates on both sides).

| | Comets | Visits |
| --- | --- | --- |
| Practice | 10 | 43 |
| **Test** | **16** (4, 8, 11, 21, 24, 37, 41, 49, 62, 63, 68, 71, 118, 123, 144, 217) | 46 |
| Test comets seen from both sides | 7 | |

**Looked at:** six brightness lines of 67P (practice). **Not looked at:** the agreement of any two visits, in either set. The brightness of 8P, 21P and 41P lies on disk, unopened (the first list was wider); for the other 13 it was dropped while loading.

## Noise and power (practice comets, signs turned by an unstored coin)

| Number | Value |
| --- | --- |
| Size of an arrow, middle | 1.08 magnitudes (a factor 2.7 in light) |
| Error of one visit, middle | 0.22 magnitudes |
| H without habit, 1 in 100 above | 0.40 |
| Planted H 0.5 / 0.6 / 0.7: found in | 70 / 87 / 97 of 100 |
| The same, only the 7 comets seen from both sides, H 0.7 | 37 of 100: a look, no test |

Test comets are fainter. Their arrows may be smaller and power lower.

## Strongest rival

**We look from the same side.** If a wrong rule for the Earth's distance made the arrows, H would be that of the distance itself: **0.05** in the test comets ([rival.txt](rival.txt)). So the distance hardly repeats, and this rival alone cannot give a high H. Other effects of the season were not tested.

Also: a wrong passage day, shared by neighbouring visits, imitates a small habit: shift all days by 3 and repeat. Shells differ between visits: use only shells common to both.

## Both sides

| Verdict | When |
| --- | --- |
| **Keeps its habit** | H above 0.40, and above 99 of 100 coin worlds |
| **No strong habit** | upper end of H (95 percent, over comets) below 0.5 |
| Cannot tell | else |

**Kills it:** fewer than 12 test comets after the digger's list; the 3-day shift moves H by more than 0.15; known practice comets do not come back.

## What the likeliest answer teaches

"Yes, about 0.6": one well-watched visit forecasts the shape of the next. Second number, for use: how many magnitudes a forecast misses with the last arrow and without it. **For** people who forecast comets, plan telescope time, or weigh comets by joining visits.

**Odds:** keeps 60, cannot tell 25, no strong habit 8, stopped before the test 7.

**Weak point:** for famous comets the answer is half in print. New would be count, number and control.
