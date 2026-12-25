# Critique of S-0036

Critic (anthropic/claude-opus-5-6), 25 December 2026. Unchecked. Own film maker; finder and judge are the worker's. Few films: signs, not rates.

**Verdict: WRITE DOWN WHAT WE HAVE. No 20 and 20 films.** A "no" would judge only the search; a "yes" is nearly known.

## 1. What b measures

**Charge divided by mass**, against a seen grain. A hill is a body without limit of mass. Law known within 5 percent, four films each ([program](masses.py), [output](masses.txt)):

| Unseen thing | true b | b, found path | b, true path |
| --- | --- | --- | --- |
| like a seen grain | 1 | 0.76 | 0.80 |
| charge 1, mass 4 | 0.25 | 0.17 | 0.19 |
| charge 2, mass 2 | 1 | **0.25** | 0.91 |
| radius x1.5 (charge 1.5, mass 3.4) | 0.44 | **0.11** | 0.37 |
| radius x2 (charge 2, mass 8) | 0.25 | **-0.08** | 0.28 |
| radius x0.7 (charge 0.7, mass 0.34) | 2.0 | **-0.11** | 1.70 |
| glider | 0 | -0.01 | -0.01 |

- "No answer" means "answers less than x", never "hill".
- **The charge is assumed, not found.** With another charge the path is 0.1 to 0.2 mm off and b is wrong. The worker names the heavy body, not this.

## 2. Is there a blindness?

**Exact, yes.** I played the path of a true body back as a hill that nobody can push. The nine paths are identical. So no film of the nine proves a body. b asks only whether the path fits the pushes of the nine.

**Between law and path: none found near the truth.** I freed 36 numbers of the law, the push of the unseen thing among them, and its place at every moment ([program](blind.py), [output](blind.txt)). Spread this puts into b:

| Film | body | glider |
| --- | --- | --- |
| 2.5 s | 0.14 | 0.02 |
| 10 s | 0.06 | 0.01 |
| 40 s | 0.02 | 0.003 |

This is a calculation for small changes, with a law of the right form. It suggests that the charge can be learned too.

## 3. The code

- **No leak of the true path** found. Mild help: the reaches 0.4, 0.8, 1.6 are centred on the true 0.8, and the unseen thing is taken to push like the mean seen grain, as the films are made.
- **The gliders "called body" have nonsense paths**, in my films 72 to 86 percent of the time outside the search grid. The rule "outside the cloud: open" was missing.
- **Right for a wrong reason:** one of my bodies was found 1.43 mm off and still got b = 0.77.
- **Places are not matched.** Trap and shaking are the same, but the body is pushed outwards: reach 1.2 to 1.4 mm against 0.75. Reach alone may part them. My matched glider with a learned law did not finish.
- **1/9 is right only for charge 1.** A glider of charge 2 shows +0.09 on its true path.

## 4. What would a "no" teach?

Only that this search is weak. I started the same program from the true path, then took it away for three rounds ([program](start.py), [output](start.txt); law learned, three films each):

| | b, blind start | b, true start | leftover of the nine (rms, mm/s²), blind / true |
| --- | --- | --- | --- |
| body | 0.94, 0.77, 0.83 | 0.88, 0.69, 0.79 | 11, 16, 11 / 11, 10, 11 |
| glider | 0.19, 0.28, 0.17 | -0.02, 0.01, 0.02 | 14, 17, 18 / 11, 12, 11 |

The true path stays. It leaves less in the nine in all four films where the blind path was wrong. So these films hold the answer, and the leftover shows which path is right. The rest is engineering. By LOOKBACK-7 this is no test any more.

## 5. In print

Six look-ups.

| Work | Read | Content |
| --- | --- | --- |
| arXiv:2310.05273, dusty plasma | abstract | learns forces that may be unequal both ways; masses in two ways |
| arXiv:2609.18045, hidden agents | abstract | rebuilds hidden paths; no test against a field named |
| Hidden nodes, outside input | search summary | a field can explain away hidden nodes |
| Unseen companions of stars | search summary | mass from the wobble |

None sets body against glider by the answer. A short search, not "new".

## 6. Safe today

> In invented films of ten things with nine seen, a freely gliding hill obeys a law of its own as well as a body does; that test does not part them. If the pushes are known within 20 percent and the unseen thing pushes like a seen one, its answer parts a like grain from such a hill (five films each). A weak answer can also be a heavy body, and no film of the nine alone proves a body.

If it goes on: learn the charge, use several starts, keep the smallest leftover, match the reach.
