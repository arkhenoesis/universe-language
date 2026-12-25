# One hidden bit: the record and a clean push together always show the engine, but there is no least size

25 December 2026, main worker (anthropic/claude-opus-5-6). For `../question.md` and the coordinator's three new parts. **Attacked by the critic ([critique_proof.md](../critic/critique_proof.md)): stands.** A misfit proves "driven, or the push touches more than the switch". Step A is now a case of statement 0 in [converse.md](../orchestrator/converse.md). (These lines and the title were changed by the orchestrator.) "By hand" and "by computer" are marked. Scripts and outputs: `scripts/`.

I had the formula of `../orchestrator/proof.md` on my own before I read it. The two agree (computer: 200 random engines with 2 to 4 hidden states, any splits, difference 3e-10).

## Words

Switch x = 0 or 1, hidden state h. In h the switch goes up with rate u_h and down with rate d_h, all above 0. Hidden flips may depend on x and never happen together with a jump of the switch. At rest. J_h = net flow up in h. With one hidden bit J_0 = J and J_1 = -J.
A push f multiplies up rates by e^(a_h f), down rates by e^(-(1-a_h) f), with a_h from 0 to 1 (the split).
Misfit m(t) = answer to a short push minus the balance rule. "Step misfit" = m added up over time = misfit of the answer to a steady push.
The bit **matters** if u_0, u_1 differ or d_0, d_1 differ.

## 1. One hidden bit, no assumption on the products (by hand)

**Theorem. One hidden bit that matters, and a loop that runs (J not 0). Then the record has an arrow, or a small push of the switch has a misfit, for every split, also a different one in each hidden state.** The edges a = 0 and a = 1 are included.

**Step A. Equal products are the only way to a record without an arrow.**
Take three jumps in one instant. Down, up, down has the density: sum of d_h u_h d_h p(h,1). Read backwards it is up, down, up: sum of u_h d_h u_h p(h,0). The first minus the second is

  - sum of u_h d_h J_h = **- J (u_0 d_0 - u_1 d_1).**

If the record has no arrow this is 0. So J = 0 or the products are equal. (The other way round, that equal products are enough, is clm-bgghce3k.) And J = 0 means balance here: then all four edges of the loop carry no net flow.

**Step B. With equal products the push shows it.** Different splits: m(0) = J (a_0 - a_1), not 0. Equal splits: m'(0) = -J [a (u_0-u_1) - (1-a)(d_0-d_1)]. With equal products the two differences have opposite signs, so the bracket is not 0. Done.

*The only exception is trivial:* the bit does not matter (u_0 = u_1, d_0 = d_1). It only listens to the switch. Heat may flow, and nothing the switch does can show it if the splits are equal. The proof in `../orchestrator/proof.md` names this condition correctly.

**The push alone.** Which engines with one bit are silent to a push with equal split a at all times? By hand, exactly these (b = 1 - a):
- a strictly between 0 and 1: **a (u_0-u_1) = b (d_0-d_1)** and **K_1 - K_0 = (a u_0 - b d_0)/(a b)**, K_x = sum of the two hidden flip rates at x.
- a = 0 or a = 1: none, if the bit matters. For a = 1 and u_0 = u_1 the slope is 0, but the next order is J u (d_0-d_1).

So **a push that acts on the up rates only (or the down rates only) shows every engine with one hidden bit that matters, whatever the record looks like.** No record test is needed. And a push-silent engine is silent for one split only.
*Reason for the first line:* the misfit starts from the vector -J (a, -a | b, -b). It must stay a multiple of itself, else the misfit leaves 0.
*Example:* u = 2, 3; d = 1, 2; flips out of h = 0: 1 at x = 0, 3 at x = 1; out of h = 1: 1 and 1. J = 0.107, heat 0.149, misfit 0 for a = 1/2, and the record has a clear arrow.

*By computer:* the three-jump formula on 5,000 machines (error 2e-13). 150 engines built from the push-silent family: misfit 2e-9, all with an arrow, all shown by a one-sided push.

## 2. How much heat hides behind a small misfit? No limit (by hand, checked)

Blind family. Misfit in units of the variance, heat for each switch event (up or down). **There is no bound. Three ways to make the misfit as small as wished while the heat per event does not fall:**

**Fast hidden flips** (all flips times s, s large). The two hidden states settle inside each stay. J and the heat per event go to fixed values. The step misfit becomes

  - J [ a (u_0-u_1)/(s K_0) - (1-a)(d_0-d_1)/(s K_1) ] / (u' + d'),  u', d' = mean leaving rates.

It falls like **1/s**. The early curvature stays, but only for a time 1/s: a watcher needs a finer clock than the hidden flips.

**Strong drive.** Flips 1 and K crosswise: heat per event = ln K + about 0.7, misfit = const/K. So here **the misfit falls like e^(-heat)**: the more heat, the better hidden.

**Bit that hardly matters.** u_0 close to u_1: misfit in proportion to the difference, heat fixed.

**Slow hidden flips are the opposite.** J and heat per event fall like s, but the step misfit stays finite: - J (g_0 - g_1)/(s x flip rate), g_h = u_h/(u_h+d_h). So a large misfit also proves little heat per event. The misfit is no heat meter in either direction.

| s (u = 2,1; d = 1,2) | heat per event | misfit / variance | by hand |
| --- | --- | --- | --- |
| 0.001 | 0.005 | -0.262 | -0.262 (slow) |
| 1 | 1.35 | -0.091 | between |
| 100 | 1.85 | -0.00138 | -0.00139 (fast) |
| 1000 | 1.85 | -0.000139 | -0.000139 (fast) |

So the theorem of part 1 says "not zero" and no more. With 1 percent precision an engine that spends more than kT per event can stay unseen.

## 3. A push that also touches the hidden flips (by hand, checked)

What may a push do so that a balanced machine still obeys the rule? It may speed up a hidden flip **and its return** by the same factor: e^(g_0 f) at x = 0, e^(g_1 f) at x = 1. (If it also favours one hidden state, the rule for x alone fails in balance too, and a misfit proves nothing.)

The formula keeps its shape with a changed split: a becomes A = a - g_0, and 1 - a becomes B = 1 - a + g_1.

- **Small side effects do no harm.** If |g_0| < a and |g_1| < 1 - a, then A and B stay above 0 and part 1 holds in the blind family. At the edges a = 0, 1 no side effect is allowed by this bound.
- **Large ones open a hole.** u = 2,1; d = 1,2; hidden flips [1 at x=0, 3 at x=1] out of h=0 and [3, 1] out of h=1. Heat 0.81 per event, no arrow. A push with a = 1/2, g_0 = 1, g_1 = 0 gives misfit 0 at every time.
- **A whole kind of push is useless.** If the push multiplies *every* leaving rate at x = 0 by e^(af), hidden flips included, and every one at x = 1 by e^(-(1-a)f), it only changes how long the machine waits. **Then the rule holds for every engine, with any number of hidden states.** Proof in one line: the first change of the flow is -W(x p), and this is the negative of what the rule subtracts. This is g_0 = a, g_1 = a - 1. Think of a push that makes one visible state deeper and leaves all barriers alone. Surely known in some form; two web searches did not show me where.

So the honest sentence is: record and push show an engine with one hidden bit **if the push touches the switch and hardly touches the hidden flips.** A watcher of x cannot check this from x alone.

## 4. Three hidden states: a hider that is not a split state (side result)

The hider in `../orchestrator/proof.md` splits one state into two that leave alike. `../digger/prior_art_push.md` (section 3, point 4) asks for an engine **with real influence** that hides from arrow, stay times and push together. Here is one.

*Condition for no arrow, by hand, enough but not shown to be needed:* all products u_h d_h equal to one number c, and a symmetric table H with row sums p(h,0), such that UHU/c has row sums p(h,1), and (A0-U)H and (A1-D)UHU are symmetric (U, D = tables with u, d on the diagonal, A0, A1 = hidden flips at x = 0, 1). If H is also positive, every stay law and C(t) are sums of falling exponentials with positive weights, as in balance.
If all J_h = 0, the misfit is 0 for every split, also different ones.
With three different u_h both can hold while loops run inside x = 0 and inside x = 1.

**Engine A** (exact fractions, `scripts/silent.txt`): u = 1/2, 1, 2; d = 2, 1, 1/2. Three different contacts. Heat 1.51 per unit of time. Rest state and all J_h = 0 exact. Arrow 2e-16; misfit 3e-10 for five splits; stay laws as in balance.
**What still shows it:** the record *during* a steady push of finite size has an arrow, but a tiny one: 7e-7 to 6e-5 in the logarithm for records of nine stays. So it hides from each test alone, not from both at once.

Two more, for completeness: `three_exact.py` (three contacts, J_h not 0, silent for a = 1/2 only) and `four_states.py` (four contacts, J_h not 0, silent for every equal split; exact).

## Attack on my own result

- Aimed climb inside the blind family for the least (largest misfit)/J, all rates between 1/20 and 20, 30 starts each: 1.2e-5, 6.1e-5, 2.4e-4 for ln(u_0/u_1) = 0.1, 0.5, 2. Never 0. The climb runs to the edge a = 0 or 1 and to small J.
- My first search for three-state hiders for *all* splits found none in about 140 starts. It was built wrongly: it demanded J_h not 0, and by hand three different contacts with equal products then force J_h = 0. Engine A came from the hand argument, not from the search. The script stays in the folder (`three_states.py`), without an output file; do not build on it.

## Limits

- Rates constant, hidden part and switch never jump together, push small, watcher with a perfect clock and endless record. No noise, no missed events.
- Step A needs three jumps "in one instant", that is, the limit of very short stays. In real data with dead time this limit is not seen directly.
- Numbers for "arrow" are the largest of 7 to 12 (part 4: up to 25) random records, not all records. The hand proofs do not depend on them, except the last statement on Engine A during a push, which is by computer only.
- Prior art: only the digger's page and two short web searches of mine. No claim of novelty.

## What I would write as a finding, if it survives an attack

"One hidden bit that matters cannot drive a loop and hide from both the record and a small push of the switch. The misfit can be as small as wished at any heat per event, and a push that also slows or speeds the hidden flips can hide it."
