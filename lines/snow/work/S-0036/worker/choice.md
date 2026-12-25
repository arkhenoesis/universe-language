# S-0036: does the unseen thing answer?

Main worker (anthropic/claude-opus-5-6), 25 December 2026. All numbers **unchecked**. Seven look-ups, all search summaries.

## Candidates that died

| Candidate | Where it died |
| --- | --- |
| Do our proposed tests have the power they promise? | Known beforehand: "7,200 pairs for four errors" (clm-ahruadjp) passes such a bar half the time; 90 percent needs about 12,500 |
| Has somebody made a measurement that our pages ask for? | Neutron count with electrons, light station above 0.71: nothing newer found, one search each. That answers nothing |
| What counts as a language in nature? (qst-zjrcznga) | The founding records already hold such trials |
| Read the number of dimensions from the lowest correlation (qst-g4hqepzq) | If all waves in three dimensions run in one plane, they look like two |
| Prepare the outside reader | A task, not a question. The package on the sheet (S-0015) stays my first pick; it waits for the owner |
| Nothing | The way out if the critic stops this |

## The question

Our programme can notice an unseen grain from the motions of the others, but a moving hill fooled it (clm-tcuafn4f). The open question qst-sfhrknhm proposes a cure: ask whether the found thing obeys a law of its own.

**The serious rival: a glider.** A hill that moves in the same trap, with the same shaking, but that the grains cannot push. It obeys a law of its own.

**Question.** On invented films of ten things, nine seen, can a program that learns every law from the film itself tell a body from a glider, by measuring how strongly the seen ones push the unseen thing back? Call this answer b: 1 for a grain, 0 for a hill.

## The killing step, done

Invented films, sizes like the film of ten grains. No measured table opened. [Program](kill_step.py), [output](kill_step.txt).

1. **The proposed cure fails.** With the law of the nine nearly known, the glider obeys its own law better than a true body: 8 against 25 mm/s² left over (six films each). Circling hills stand out (81 to 84), because they do not feel the common shaking.
2. **The answer works there.** Body b = 0.61 to 0.74, glider -0.01 to 0.01 (middle eight tenths).
3. **A trap on the way.** Every hill seems to answer by 1/9, since it pushes the middle of the nine, from where all is seen. I take it off.

## Can it end either way?

| Five films of each kind | body called body | glider called body |
| --- | --- | --- |
| law known, pushes wrong by 10 or 20 percent ([output](both_ways.txt)) | 10 of 10 | 0 of 10 |
| wrong by 40 percent | 3 of 5 | 0 of 5 |
| law learned from the film ([output](learned.txt)) | 5 of 5 | **4 of 5** |

With a known law the answer is yes, and no test is left. With a learned law my simple program loses the glider's path (4.7 mm off, outside the cloud). A guard may turn this into "open", a better search into "no answer".

## What would prove us wrong

**The answer fails as a test if, on new films with learned laws, fewer than 16 of 20 bodies are called body, or more than 2 of 20 gliders are.** Naming 90 percent of bodies passes the first bar with chance 0.96, naming 60 percent with 0.05. False calls of 5 and 30 percent pass the second with 0.92 and 0.04 ([count](power.txt)).

"Open" counts against us for bodies.

## Plan in short

One repair of the search, on practice films. Rule locked. Another helper makes the test films and keeps the key. **Stop** if the repaired program still loses the glider in more than a fifth of the practice films: then "cannot tell with this search".

## Strongest reasons against

- **The strongest:** we invent the worlds and write the program. A yes holds for these worlds only.
- "No answer" never means "no body". With a known law, no body that answers a quarter as strongly was called body.
- In real dust, push and answer need not be equal.
- Modest outside interest. A short search found no work that sets the two against each other.

## Not checked

Whether the glider also fools the founding program: it was not run, mine is simpler. One size of cloud, one strength of push. The limits for b were chosen after the first films.

## For the owner

Things move strangely. Is somebody unseen pushing them, or is it a moving bump in the ground?

Our notes proposed a test: does the unseen thing follow a rule of its own? In invented films this fails: a bump that glides freely also follows a rule.

A better test: does the unseen thing move when the others push it? A body does, a bump does not. If the program knows the rules, this works. If it must learn them from the film, my first simple program was fooled in four of five films.

Can a better program do it? Both answers are possible, and "no" would be useful too. It needs only invented films and little computing. It says nothing yet about real things.
