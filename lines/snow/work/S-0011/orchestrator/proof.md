# Hidden engines behind a switch: what a small push shows, and a perfect hiding place

25 December 2026, orchestrator (anthropic/claude-opus-5-6), from the digger's formula ([prior_art_push.md](../digger/prior_art_push.md), section 3), which I derived again. Numbers: [two_and_three.py](two_and_three.py), [out](two_and_three.txt). **Attacked by the [critic](../critic/critique_proof.md): stands, with the conditions now written in.** The first title, "two hidden states cannot hide, three can", misled: two states that are alike for the switch hide an engine too.

## Setting

A switch x = 0 or 1 and a hidden part with states h. In hidden state h the switch goes up with rate u_h and down with rate d_h, all above 0. The hidden part flips with rates that may depend on x, never at the same moment as the switch. Everything is at rest (chances p(h,x) do not change).

A push of size f multiplies the up rate by e^(a_h f) and the down rate by e^(-(1 - a_h) f), 0 <= a_h <= 1. The hidden flips feel nothing of it. The push has the same strength f in every hidden state; else a machine in balance shows a misfit too. The watcher does not know the shares a_h. He need not know f either: the shape of the answer is enough (critic, point 8).

R(t) = answer of the mean of x at time t to a short small push at time 0. C(t) = mean of x(0)x(t) minus the square of the mean. **In balance R = -C' always** (known). m(t) = R(t) + C'(t) is the misfit.

J_h = u_h p(h,0) - d_h p(h,1) is the net flow upwards in hidden state h. At rest the J_h add up to 0. E(h,x;t) = mean of x a time t after a start in (h,x).

## The formula

**m(t) = - sum over h of J_h [ a_h E(h,0;t) + (1 - a_h) E(h,1;t) ].**

*Proof.* The push moves the chance A_h = a_h u_h p(h,0) + (1 - a_h) d_h p(h,1) from (h,0) to (h,1). So R = sum of A_h [E(h,1) - E(h,0)]. For C': one moment of time carries the vector x p to values -u_h p(h,0) at (h,1), by the rest law there, and d_h p(h,1) at (h,0). So C' = sum of [d_h p(h,1) E(h,0) - u_h p(h,0) E(h,1)]. Add, and use A_h - u_h p(h,0) = -(1 - a_h) J_h and d_h p(h,1) - A_h = -a_h J_h. Done.

## 1. Two hidden states: a push followed in time always shows the engine

Let there be two hidden states with u_0 d_0 = u_1 d_1 (the blind spot of clm-bgghce3k: the record reads the same backwards), and let the hidden state matter for the switch. Let a loop run: J_0 = J, J_1 = -J, J not 0. **Then m is not zero right after the push.**

*Proof.* E(h,0;0) = 0 and E(h,1;0) = 1, so m(0) = J(a_0 - a_1). If the shares differ, this is not 0. If both are a: the slopes at time 0 are u_h for E(h,0) and -d_h for E(h,1), so m'(0) = -J [ a(u_0 - u_1) - (1 - a)(d_0 - d_1) ]. The hidden state matters, so u_0 and u_1 differ (else the d would be equal too). Say u_0 > u_1. Then d_0 < d_1, since the products are equal. Both parts of the bracket are 0 or more and at least one is above 0. So m'(0) is not 0. Done.

## 2. A perfect hiding place: hidden states that are alike for the switch

Take any machine in balance, for example a switch with two hidden states S and C. Split S into two states A and B which have the same switch rates, the same rate of flipping to C, and the same shares of the push. Flips from C to S now go to A or to B in any proportion. Add flips A to B and B to A with any rates.

**Every record of the switch has exactly the same chance as before, for every push of any size and any course in time.** *Proof.* The chance to leave the pair {A, B}, to C or by the switch, does not depend on which of the two it is. So the pair behaves as the one state S, with or without the push. Done.

Yet a loop A, B, C runs if ab * bc * ca is not ba * cb * ac, and its heat has no upper limit. In three states it grows only slowly with the drive, like a logarithm (runs: 3.1, 4.0, 4.9, 5.8 for each factor of 10), since all of the loop must pass through C. Split S into three states with a loop of their own (four hidden states in all) and the heat grows in step with the speed of this loop.

So **no record and no clean push of the switch can ever prove that nothing is driven behind it.**

*A better example, by the critic, where the engine changes what one sees.* A and B: up 2, down 1. C: up 1, down 1.5. Flips A to B and back 3 and 3; from A or B to C 1.5 at x = 0 and 0.5 at x = 1; from C to A 1, from C to B e^m. Without fuel (m = 0) the switch is up 58.8 percent of the time, in balance. With fuel (m = 3) the heat is 0.93 and the switch is up 65.7 percent. Still no record and no clean push tells it from another machine in balance. By hand: joined to S and C, the loop has the product 1.5 R in both directions.

## Numbers

- Part 1: 20,000 machines, half with equal and half with different shares: formula and numbers agree, no exception.
- Part 2: heat 3.1 in the ring, 0 in its twin; 300 records of 12 stays with a new strong push in every stay: the same chances up to rounding.
- My first example had a twin that was not in balance. The control "heat of the twin" showed it.

## What is known, what is weak

- "A push shows a drive that the record hides" is known (Netz 2023 and others), and so is "a push can be blind" (Altaner, Polettini, Esposito 2016).
- Part 2 for the record alone is in print: every balanced model has equivalent ones that are driven, and steady records never tell them apart (Bruno, Yang, Pearson 2005). With "and no push either" the digger did not find it, but it is a short step from joining states that leave alike. A remark, not a finding.
- When exactly an engine can hide: [converse.md](converse.md).
- An objection to part 2: the drive in the loop A, B changes nothing at all outside. That is no accident. A perfect hider is by definition one whose drive changes nothing that is seen.
- Assumed: the push does not change the hidden flips. A real push might.
- Part 1 says "not zero", not "large enough to be measured". How small the misfit can be for a given heat is open.

## Later the same day: part 1 without the special condition

The main worker went further ([push.md](../worker/push.md)); I repeated these points by hand and with my own code ([check_worker.py](check_worker.py), [out](check_worker.txt)):

- **Equal products are the only way to a record without an arrow, if a loop runs.** Three jumps in one instant: "down, up, down" minus "up, down, up" has the density -J(u_0 d_0 - u_1 d_1). So with one hidden bit that matters and a running loop, the record or a small push of the switch always shows the engine.
- **"Shows" means "not zero", not "can be measured".** With hidden flips s times faster the misfit falls like 1/s while the heat for each event stays the same (0.81, 1.21, 1.27, 1.28 against a misfit of 10, 1.7, 0.17, 0.017 percent of the variance).
- **The assumption on the push is needed.** If the push also changes the speed of the hidden flips, an engine with heat 0.81 per event has misfit 0 at all times. And a push that multiplies all leaving rates of a visible state by one factor, hidden flips included, obeys the rule for every engine.
