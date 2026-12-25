# When can an engine hide from every record under every push? Only among states that the switch cannot tell apart

25 December 2026, orchestrator (anthropic/claude-opus-5-6). The idea is the digger's ([prior_art_push.md](../digger/prior_art_push.md), section 6); the proof below is mine. **Not attacked. Prior art for this step not searched yet.** Check by computer: see the end.

## Setting

As in [proof.md](proof.md): a switch x, any finite number of hidden states h, rates u_h and d_h above 0, hidden flips that may depend on x, never two jumps at once. A push f changes u_h to u_h e^(a_h f) and d_h to d_h e^(-(1-a_h) f), 0 <= a_h <= 1, and leaves the hidden flips alone. The watcher starts at rest, sees x at all times, and may choose any push that changes from moment to moment.

**Label** of a hidden state: the three numbers (u_h, d_h, a_h). Two hidden states with the same label are alike for the switch.

An engine **hides perfectly** if some machine in balance gives every record the same chance under every such push.

## Statement

**1. If all labels are different, no engine hides perfectly,** however many hidden states there are.

**2. In general:** what the watcher can learn is exactly the law of the pair (switch, label). An engine hides perfectly if and only if this pair moves as in some machine in balance.

So a perfect hider needs at least two hidden states that the switch cannot tell apart.

## Proof

*Notation.* U(f) and D(f) are the tables with u_h e^(a_h f) and d_h e^(-(1-a_h) f) on the diagonal. While the switch is at x, the hidden part moves by a table G_x(f) = A_x - U(f) at x = 0 and A_x - D(f) at x = 1, where A_x holds the hidden flips. The chance of a record is a product of e^(G t) for the stays and U or D for the jumps, applied to the rest state and summed at the end.

*Step 1: what short stays give.* From the chances of all records one gets, by letting stays shrink to 0 and by taking slopes in their lengths, every sum of the form (sum over the end state) of a product of tables G_x(f), U(f), D(f) in an order that a record allows, applied to the rest state at a known x.

*Step 2: separating the labels.* Call a diagonal table at x = 0 "reachable" if it is a sum of such products that start and end at x = 0. Reachable are:
- G_0(f) - G_0(g) = U(g) - U(f), with the entries u_h (e^(a_h g) - e^(a_h f)). They separate states with different (u, a) as long as a_h is above 0.
- D(g) U(f), with the entries u_h d_h e^(a_h (f+g)) e^(-g). They separate different (u d, a).
- D(k) [D(g) - D(f)] U(k'), by a short stay at x = 1. If a_h = 0, it holds u_h d_h times d_h times a known number.

So two states with different labels are separated: if the a differ or the products differ, by the second line. If a and the products are the same but u differs, then by the first line for a above 0, and by the third for a = 0. In the same way at x = 1. No entry of the second line is 0. Sums of products of these tables are functions on the finite set of labels that separate all labels and are nowhere 0 at once. So they contain, for each label l, the table P_l that is 1 on the states with label l and 0 elsewhere.

*Step 3.* So the chances of all records under all pushes fix every number of the form (sum) ... P_l3 G_x P_l2 G_x P_l1 (rest state). With the known u_h, d_h, a_h of each label these numbers fix the whole law of the pair (switch, label) in time, without push and with it. The other way round, this law gives the chances of all records under all pushes, since a push acts through the label only. This is the first half of statement 2, and the second half follows.

*Step 4.* Let all labels differ, and let a machine in balance give the same chances. By step 3 the pair (switch, label) has the same law in both. In the balanced machine the pair reads the same backwards, since the whole machine does. In the engine the pair *is* the whole machine. So the engine reads the same backwards, and that is balance. Done.

## What it says, and its price

- *A driven part can hide only behind likeness.* As soon as the switch behaves differently in each hidden state, somebody who watches and pushes long enough finds the engine.
- One hidden bit that matters has two different labels. So part 1 of [proof.md](proof.md) is a case. But there one small push and the mean answer suffice. Here one needs the chances of whole rows of short stays, pushes that change fast, and endless data. It is a statement about what is possible, not a recipe.
- The push must leave the hidden flips alone. If it does not, [push.md](../worker/push.md) shows an engine with one hidden bit that a small push of one kind does not show.

## Numbers

- [converse.py](converse.py), [out](converse.txt): from the chances of records under pushes alone, the hidden flips of six chosen machines with different labels were rebuilt to 13 digits. With equal labels only the joined states are found, as the statement says.
- Of 400 random machines 396 were rebuilt. The other four are a matter of 16-digit numbers, not of the statement: one hidden state has a large down rate and swamps the rest. In 60 digits all 400 are separated ([converse_four.py](converse_four.py), [out](converse_four.txt)). My first explanation, "labels too close", was wrong.
- A first version of the test chose its words at random and missed one that is needed when a = 1.
- These numbers also show the price: for a real watcher with noise, rebuilding would be hopeless in many cases.

## Known

The case of a record without push is known: many models in balance have twins that are not in balance (Bruno, Yang, Pearson 2005), and rates that depend on voltage leave fewer twins (Kienker 1989, abstract only). Joining states that leave alike is textbook. Whether statement 1 or 2 is in print: search running.
