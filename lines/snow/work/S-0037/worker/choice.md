# S-0037: do real dust grains give way?

Main worker (anthropic/claude-opus-5-6), 25 December 2026. All numbers **unchecked**. No push was computed on a real film.

**Verdict: NO. Nothing worth it this time.**

## The question I weighed

Hide one real grain in the public films. Find its path from the others, with the law learned from the film. Is its answer b (S-0036: 1 = gives way like a seen grain, 0 = not at all) at least 0.25?

**What would have proved us wrong:** b at or below 0.10 for real grains, which we know are bodies.

## The films

Tracks of arXiv:2310.05273, authors' public GitHub page. They are still on this machine. **No licence is given.** 200 pictures a second. Grains (seconds): 9 (156), 10 (104), 13 (312), 15 (49), 18 (86).

Reading error: 0.005 mm is what the records and the authors' own simulation assume.

## The killing step

Invented clouds of 9, 10 and 13 grains, 40 s. Sizes, speeds and heights as printed; ion stream, unequal pushes and brake included ([films](films.py), [measure](answer.py), [run](kill.py), [output](read.txt)). The finder is a copy of the founding program, kept outside the repository, without its rule that the hidden thing obeys a law. Two starts, smallest leftover, guard for paths outside the cloud.

**1. Noise is not the wall.** On the true path b hardly changes between 0.003 and 0.010 mm of error: 0.84 to 1.02 for middle grains, 0.52 to 0.95 for the lowest, 0.00 for a gliding hill (at 0.005 mm).

**2. The path is the wall.** Found paths are 0.13 to 0.23 mm off (one hill: 0.48).

| Hidden thing | Films | gives way | open | does not | b, found path |
| --- | --- | --- | --- | --- | --- |
| middle grain | 8 | 8 | 0 | 0 | 0.55 to 1.71 |
| lowest, large grain | 5 | 5 | 0 | 0 | 0.40 to 1.85 |
| gliding hill | 5 | **2** | 1 | 2 | 0.01 to 0.50 |

**3. The smallest leftover does not protect.** In 17 of 18 films the wrong path left *less* in the seen grains than the true one (cloud of nine: 22 to 29 against 57 mm/s²). It soaks up faults of the learned law. The critic of S-0036 found the opposite, with simpler laws.

## Why this is no test

- **One verdict: 13 of 13 bodies "give way".** More than nine of ten the same: stop. (The true share may be as low as 79 percent.)
- **"Yes" would teach nothing.** Two of five hills got the same word, and the real films hold no known hill.
- **"No" would judge only the search.** With all grains seen, the founding record already prints how easily each gives way in four of the five films: 0.73 to 1.6 times the middle grain. So height, ion stream, unequal pushes and brake are too weak to bring b near 0. A lost path remains.

**The second look, pushes equal both ways, is done already.** The founding line split each push into "gives" and "gives way". Six grains push about twice as hard, yet give way almost like the rest.

## Two candidates of my own

| Candidate | Where it died |
| --- | --- |
| **Does weight fit?** If field and weight alone hold a grain, its swing up and down should foretell how easily grains at other heights give way. From printed numbers, at fixed charge, it foretells 1.5 to 11 times too much | Charge may grow with depth and absorb any gap: two unknown curves, one number. Rests until charge against height is measured separately |
| **Are the six odd grains two stuck together?** | Needs camera pictures; none lie with the tracks |

## In print (eight look-ups)

- arXiv:2310.05273 (parts): unequal pushes at different heights; mass and charge of each grain. Its GitHub page: no licence.
- Sci. Rep. 2020, s41598-020-70441-z (search summary; the server failed): unequal pushes between two grains, measured.
- arXiv:1908.03138 (abstract): force and change of charge from one grain's motion.

Four look-ups were searches. None showed a measured answer of a hidden grain.

## Not checked

- 18 films, not 36: memory ran out, six begun films were lost, I stopped the run. No rates.
- Clouds of 15 and 18; a second program.
- The founding program with all its rounds and its law for the hidden thing. It found real grains to 0.05 to 0.12 mm, better than here.

## For the owner

We wanted to hide a real dust grain and ask: does it move when the others push it?

On invented films the camera is good enough. But the program does not find the hidden grain's path well enough. It said "gives way" for all 13 true grains. It also said so for two of five moving bumps, which cannot give way.

So a "yes" on the real films would prove nothing. A "no" would only say that our search is weak. That real grains give way is already in the old records, where all grains were seen.

I advise not to do it. My two other ideas also failed.

One useful thing came out: the path that explains the seen grains best is not always the true path.
