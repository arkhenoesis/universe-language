# When can an engine hide from every record under every push? Only among states that the switch cannot tell apart

25 December 2026, orchestrator (anthropic/claude-opus-5-6). The idea is the digger's ([prior_art_push.md](../digger/prior_art_push.md), section 6); the proof below is mine. **Not attacked. Prior art: see "Known".** Check by computer: see the end.

## Setting

As in [proof.md](proof.md): a switch x, any finite number of hidden states h, rates u_h and d_h above 0, hidden flips that may depend on x, never two jumps at once. A push f changes u_h to u_h e^(a_h f) and d_h to d_h e^(-(1-a_h) f), 0 <= a_h <= 1, and leaves the hidden flips alone. The watcher starts at rest, sees x at all times, and may choose any push that changes from moment to moment.

**Label** of a hidden state: the three numbers (u_h, d_h, a_h). Two hidden states with the same label are alike for the switch.

An engine **hides perfectly** if some machine in balance gives every record the same chance under every such push.

## Statement

*The hidden part never jumps at the same moment as the switch, and the push leaves the hidden flips alone.*

**0. Without any push: if all products u_h d_h are different, every engine leaves an arrow in the record,** however many hidden states there are. So a record that reads the same backwards needs balance, or at least two hidden states with the same product.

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

## Proof of statement 0

The claim is the digger's; its idea and my proof are the same.
- Read backwards, the record belongs to the reversed machine. There the net roles change: its up rate is d_h p(h,1)/p(h,0), its down rate u_h p(h,0)/p(h,1), and its hidden flips from h to g at x have the rate K_x(g to h) p(g,x)/p(h,x). **The product of its two switch rates is again u_h d_h.**
- An up jump followed at once by a down jump gives the diagonal table of the products, without any push. If they are all different, its powers contain the table P_h that is 1 on the state h and 0 elsewhere. This holds in both machines, and the same product marks the same state.
- If the record has no arrow, both machines give the same chances. With P_h put before and after a jump, the net jumps agree: u_h p(h,0) = d_h p(h,1). With P_g and P_h around a short stay, the hidden flows agree: K_x(h to g) p(h,x) = K_x(g to h) p(g,x). That is balance. Done.

Equal products are needed for a blind record, but they are not enough: with three hidden states and all products equal the digger's runs show a small arrow in most cases ([arrow_products.txt](../digger/scripts/arrow_products.txt)). 1,200 engines with different products all showed an arrow, the smallest 0.0004.

## What it says, and its price

- *Two steps of seeing.* By watching alone one can tell hidden states apart by the product of their two rates. By pushing one can tell them apart by each rate and by the share of the push. An engine can hide only among states that look alike at that step.

- *A driven part can hide only behind likeness.* As soon as the switch behaves differently in each hidden state, somebody who watches and pushes long enough finds the engine.
- One hidden bit that matters has two different labels. So part 1 of [proof.md](proof.md) is a case. But there one small push and the mean answer suffice. Here one needs the chances of whole rows of short stays, pushes that change fast, and endless data. It is a statement about what is possible, not a recipe.
- The push must leave the hidden flips alone. If it does not, [push.md](../worker/push.md) shows an engine with one hidden bit that a small push of one kind does not show.

## Numbers

- [converse.py](converse.py), [out](converse.txt): from the chances of records under pushes alone, the hidden flips of six chosen machines with different labels were rebuilt to 13 digits. With equal labels only the joined states are found, as the statement says.
- Of 400 random machines 396 were rebuilt. The other four are a matter of 16-digit numbers, not of the statement: one hidden state has a large down rate and swamps the rest. In 60 digits all 400 are separated ([converse_four.py](converse_four.py), [out](converse_four.txt)). My first explanation, "labels too close", was wrong.
- A first version of the test chose its words at random and missed one that is needed when a = 1.
- These numbers also show the price: for a real watcher with noise, rebuilding would be hopeless in many cases.

## Known

**The method of steps 2 and 3 is in print;** the digger did not find statements 0 to 2 themselves ([section 7](../digger/prior_art_push.md), 18 queries).
- Nearest to statement 2: Shaw, Manderson, Kessens, Roy, arXiv:2601.18930 (2026). In discrete time and with chosen actions, a hidden machine can be learned only up to groups of hidden states that give the same results. No drive, no balance.
- Nearest to statements 0 and 1: Chen, arXiv:1101.5482 (2011). For three hidden states without a push the record has an arrow exactly if the hidden chain is driven and no two states look alike.
- Frame: the smallest machine for given input and output is unique up to a change of basis (for example Petreczky and others, arXiv:1103.1343). Without push: Ryden 1996, Larget 1998 (abstracts only). 
- Nearest to the idea of statement 0: for streams of single events whose rate depends on a hidden state, different rates are known to fix the hidden machine up to names (Ryden 1996, doi 10.1017/S0021900200100087, as cited by later papers; closed, not read by us in full). We did not find the same for a switch, nor the step from "no arrow" to "balance". Somebody with access to a library should read Ryden before more is said than "not found".

So these are short consequences of known methods, not a new theory. The case of a record without push is known: many models in balance have twins that are not in balance (Bruno, Yang, Pearson 2005), and rates that depend on voltage leave fewer twins (Kienker 1989, abstract only). Joining states that leave alike is textbook.
