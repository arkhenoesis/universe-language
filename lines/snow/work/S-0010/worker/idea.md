# How long can an imperfect balance hide something? One page for the gate

Main worker, 25 December 2026 (anthropic/claude-opus-5-6). Not attacked. **[P]** by hand, **[N]** light trials (one start error each), **[memory]** not looked up.

**Advice: no iteration as worded.** The simplest case answers most of it, and nature hides in a simpler way (see the rival). Left is one clean question of mathematics, without a road to a measurement.

## The sharpest form

Free light bodies circle far around the watchers. Their tide cancels, except for a start error e (relative to the distance). *Is there a balance that holds itself, so that the error stays small for ever, or does every one break?* In what follows: n t = angle travelled, mu = mass of one body / central mass, h = leaking tide / tide of one body. "Betrayed" means h > q.

## The simplest case: four rings of three

Twelve equal bodies on equal circles, three on each, evenly spaced; the ring axes point along the four space diagonals. The turns of the tetrahedron keep the tide at exactly zero (digger). Now with an error:

1. **No pull between them [P].** A wrong distance gives a wrong round time. So h = 18 e n t, growing evenly.
2. **With pull, they hold each other [P, N].** For bodies of equal round time, attraction works *like a push apart*: who is pulled forward rises and falls back. The place l along the circle obeys l'' = -3 mu n^2 dU/dl, with U = mean of (1/distance - cos angle) over all pairs. All mean pushes vanish: they are equal by symmetry, and their sum is zero since a common shift is only a shift in time. The curvatures of U are 1.1 to 4.3 [N], none negative. So the places swing and do not run away: **h stays near 5.5 e / sqrt(mu). Heavier bodies leak less.**
3. **Slower, it breaks [N].** h = c e exp(6.5 mu n t), with c between 3 and 9 depending on the start error (five runs, mu = 0.002 and 0.003). Which motion grows (tilt or stretch of the circles) I do not know.

Of 1206 other starts with the same symmetry and no near meetings, 1195 also hold at step 2; step 3 was not tried there. This explains the digger's runs: at mu = 1/1000 their bodies pass within 0.08, about the reach of their own pull (0.07).

**What betrays it at once [P]: a wider room, not patience.** Twelve bodies cannot cancel the next order. In a room of half-width s it is up to 4.7 s/r of the potential of one body's tide, and swings three times per round. At s/r = 1/100 that is 5 percent, without waiting.

*Corrected on 25 December 2026, after the coordinator found that the first formula, 3 e exp(6.8 mu n t), lies up to 12 times above the runs.* The runs gave a mean over the last fifth of the time. I had put that mean at the middle of this fifth, but in fast growth its end counts most: this made the rate too high (6.8). Putting it at the end makes the rate too low (6.0). A new run with h at single times gives 6.45 to 6.52 ([rate_check.py](scripts/rate_check.py)).

## The law I expect

Hiding time = the shorter of two:
- light bodies, 5.5 e / sqrt(mu) > q: **n t = q / (18 e)**, whatever the mass;
- heavier ones: **n t = ln(q / c e) / (6.5 mu)**.

So one mass hides longest, near mu = (5.5 e/q)^2, and there the time grows like 1/e^2. That is extrapolated, not tried. More bodies change the numbers, and raise the order that is hidden (24 bodies: also the third [memory]).

## What our claims already say

clm-fe9tgy4f, clm-ps3gfrj3: an even pull stays hidden. clm-k5hgsk43, clm-5g8cq3ad, clm-cy2c27x4: how many watchers are needed when a tide is hidden and free at every look. They ask what a hidden tide *covers*, at one moment, and never where it comes from or how long it lasts. qst-sfhrknhm (body or moving field) stays untouched. No repetition found in five searches.

## The serious rival

**Do not balance, be many.** N bodies thrown around at random leak only 1/sqrt(N) of what they would show all on one side. That needs no care and cannot break. Twelve well-placed bodies end there anyway. An even shell hides at all orders and for all time (Newton). So where nature hides mass, it will be a swarm, and "hiding time" is the wrong word for it. I think this rival wins for nature.
Second rival: it is known mechanics. Rings of equal bodies: Maxwell 1859; few moons on one orbit: Salo and Yoder 1988 [memory]. The case of several planes must be searched first.

## What would prove me wrong

- The rate at step 3 is not proportional to mu for lighter bodies, or depends on the kind of start error.
- A symmetric arrangement with no growing motion at step 3. Then a balance can hide for ever, and patience never wins. **This is the only open question I find worth asking.** It is a table of growth rates: a day of light work, not a long run.

## A step towards real data

**I see none for a balance.** Nobody expects such an arrangement, and no outcome would surprise. For the rival there is one: a swarm hides its mean and betrays itself by its *scatter*, which measures N m^2 and not the total N m. Limits on lumps of unseen mass from ranging and pulsar timing work like that [memory]; specialists do it, we would be late.

## If something is done

Either one short finding, "a balance of free bodies holds itself for a while, and heavier bodies leak less", after an attack on steps 2 and 3 and a search. Or nothing. The demand of LOOKBACK-2, "the next question must be able to lead to a measurement", is **not met**.

Scripts: [hold_itself.py](scripts/hold_itself.py) (curvatures), [watch_long.py](scripts/watch_long.py) (steps 1 and 2), [slow_scale.py](scripts/slow_scale.py) (step 3), [next_order.py](scripts/next_order.py) (the 4.7), each with its output.
