# S-0051: the choice

25 December 2026, main worker (anthropic/claude-opus-5-6). No measured meteor was opened.

## The question

**Do pebbles in space break up in the last days before they reach the Earth as often as 16 candidate groups in older lists suggest (about 17 per million meteors), or as rarely as the other printed estimate says (less than 1 per million)?**

A pebble that broke a few days ago arrives as twins: same direction, same speed, seconds apart, some ten to some hundred kilometres apart. The Global Meteor Network (GMN) has measured millions of meteors. We found no search for such twins in it.

## The two sides

| | Frequent | Rare |
| --- | --- | --- |
| In print | Ashimbekova, Vaubaillon, Koten 2025 (arXiv 2503.16157): 16 candidates; clusters "might be more frequent than currently reported" | Vaubaillon and others 2023 (arXiv 2301.06851): crude estimate, less than one per million |
| Rate | 16 in 914,778 orbits = 17.5 per million (our division) | below 1 per million |
| Forecast for 1.9 million meteors | about 33 groups, about 14 found by our count | below 2 groups, below 1 found |
| What it teaches | pebbles shed pieces all the time; the light of the Sun wears them down | the candidates are mostly chance; pebbles mostly arrive whole |

A third number comes from lifetimes. Jenniskens and others 2024 (Icarus 415, 116034) find 14,000 to 21,700 years for pebbles of 0.03 to 0.0003 g and blame heat, not collisions. With our geometry this gives only 0.1 to 0.2 twins per million. So "frequent" can be true only if a pebble sheds pieces about a hundred times in its life and the main part goes on.

**Weak point, said openly:** one author stands on both sides, and the 16 are called "potential". It is a gap of 17 times between two printed numbers, not a war of two schools.

## The data

- Address: globalmeteornetwork.org/data/traj_summary_data/ , yearly text files. Licence CC BY 4.0.
- 2025: 857 MB, 966,063 orbits (printed yearly report). 2026: 892 MB, taken as equally many. Together 1.75 GB.
- Pilot: 2021 (187 MB), only for double entries and program faults.
- It has start time, place, direction, speed, errors, shower code, stations.
- Nearly raw: triangulated. No breakup model is inside.

## The test

1. Leave out every meteor that belongs to a shower.
2. Count pairs less than 15 seconds and 300 km apart, with directions within 1.2 degrees and speeds within 6 percent.
3. Do the same with clocks shifted by 30 to 300 seconds. That is the count by chance, with all clouds in it.
4. One meteor entered twice looks like a twin. Guard: more than 20 km apart, or one station saw both one after the other. Below 2 seconds the station is always needed.

"Frequent": the 95 percent lower limit is above 2 per million, and the upper limit is not below 8.75. "Not frequent": the upper limit is below 8.75 per million, half of the printed rate. Else: "cannot tell".

## Can the data tell? (invented data)

[power_pairs.py](power_pairs.py), [output](power_pairs.out). The invented sky has clouds, weak and strong showers, and errors with a wide tail.

**Three designs failed first.** With all meteors: 215 chance pairs. Without the two strongest showers: 160. With a too strict guard: 13 percent of the twins found. The fourth has 5 chance pairs and finds 43 percent. With nothing planted, true order and shifted clocks agree (5.2 and 5.3).

| Truth | frequent | not frequent | cannot tell |
| --- | --- | --- | --- |
| 17.5 per million | **0.98** | 0.00 | 0.02 |
| 5.8 per million | 0.31 | 0.13 | 0.56 |
| 1 per million | 0.02 | **0.58** | 0.40 |
| none | 0.01 | **0.71** | 0.28 |

If the network loses half of the twins, 0.98 falls to 0.70 and 0.58 to 0.18. With all years (3.8 million, 3.4 GB) the three bold cells would be about 1.00, 0.89 and 0.96 ([all_years.out](all_years.out)). That download passes the limit of 2 GB. **The lead must decide this.**

**Not in the simulation:** double entries, and a pipeline that mixes up two meteors seen at once. It joins what stations see within 10 seconds, so this danger is real. The pilot must measure both: pairs with *different* directions show whether close pairs get lost.

## Our own claims

`crowd.py search` and grep in `knowledge/claims`. No hits: meteor, meteoroid, comet, interstellar, breakup, "pairs in time". "dust fragments" and "zodiacal dust" brought only other things (dust grains in a plasma, records, supernovae). **Nothing on this question.**

## Done before?

| Work | What it did | Overlap |
| --- | --- | --- |
| Ashimbekova 2025 | groups of four or more in SonotaCo and CAMS lists | other data; no GMN |
| Koten 2021 (arXiv 2110.01324) | pairs in one Geminid shower: no more than chance | one shower |
| Koten 2026 (arXiv 2604.07887) | ten known clusters, all younger than 11 days | no rate, no GMN |
| Shober 2026 (arXiv 2602.16845) | similar orbits, GMN among the lists; close pairs in time only as a cross-check | **nearest**; must be read in full before the lock |

Shober says that a cut at 5 seconds and 10 km removed the excess in CAMS, but little in the other lists. That is a small hint about the answer, and we have seen it. Four searches found no twin search in GMN. That is no proof.

## The sieve

| Idea | Why dropped |
| --- | --- |
| **Twins among meteors** | **chosen** |
| **Left and right crystals** (space groups P3121 and P3221): is the known surplus of one hand gone where the hand was really measured? | second; data public domain; but one side is a habit of authors, not a law of nature |
| **Do pulsars turn their magnetic axis towards or away from the spin?** | third; a real quarrel, but done in 2025 with the same FAST and MeerKAT lists (arXiv 2506.12423) |
| Volcanoes and seasons, new years as a test | about 900 eruptions; an 18 percent swing would be found in under half the cases |
| Sun's cycle kept in step by planets | done with the long carbon-14 record |
| Size of a solar flare and the wait after it | done several times with the same list |
| Far orbits and a ninth planet | few bodies, unknown search bias |
| Handedness of galaxies | done |
| Dating the ice ages by the Earth's tilt | about ten events; done |

The reasons for the last five come from memory, without a new search.

## My odds

- A clear verdict: 55 percent (all years: 70).
- "Frequent": about 12 percent. The lifetimes speak against it.
- Likeliest failure: double entries or lost close pairs in the pilot. Then we stop there.

**Stop rule:** if the pilot shows that more than half of close pairs with different directions are lost, close the question before opening 2025 and 2026.
