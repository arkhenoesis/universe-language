---
title: "If each jump has only one way and the product of up rate and down rate differs in every hidden state, a switch shows an arrow of time in its record exactly if something behind it is driven"
type: "argument"
result: "positive"
ready: false
assumes: []
depends: []
corrects: ["clm-bgghce3k"]
answers: ["qst-tzx85afv"]
evidence: ["work/S-0011/orchestrator/converse.md", "work/S-0011/orchestrator/proof.md", "work/S-0011/worker/push.md", "work/S-0011/record.md", "work/S-0011/critic/critique_proof.md", "work/S-0011/critic/check_zero.py", "work/S-0011/critic/check_zero.out", "work/S-0011/critic/check_push.py", "work/S-0011/critic/check_push.out", "work/S-0011/digger/scripts/arrow_products.py", "work/S-0011/digger/scripts/arrow_products.txt", "work/S-0011/orchestrator/converse.py", "work/S-0011/orchestrator/converse.txt", "work/S-0011/orchestrator/check_worker.py", "work/S-0011/orchestrator/check_worker.txt", "work/S-0011/digger/prior_art_push.md", "work/S-0012/worker/idea.md", "work/S-0012/orchestrator/check.py", "work/S-0012/orchestrator/check.txt", "work/S-0032/critic/own_findings.md", "work/S-0032/orchestrator/repeat.txt"]
plan: null
work: [{"part": "idea of the main statement, search of the literature", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "case of one hidden bit, size of the sign, side effects of a push", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "question, proof, own check, writing", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}, {"part": "critic, conditions, counterexample, correction of the older claim", "model": "anthropic/claude-opus-5-6", "tool": "Claude Code"}]
---

## Statement

Let a switch at rest go up with rate u_h and down with rate d_h, constant and above 0. Here h is one of finitely many hidden states, each with a chance above 0. The hidden state may change at rates that depend on the switch, but never at the same moment as the switch. **Every jump, also a hidden one, has only one way, there and back.**

**If all products u_h d_h are different, the record of the switch has an arrow exactly if something behind it is driven.** ("Arrow": read backwards, the record does not have the same chances. "Driven": not in balance, so that heat flows.) So an engine without an arrow needs at least two hidden states with the same product.

With two hidden states and equal products the record never has an arrow, although a loop may run and heat may flow. Even then the record may show the engine in another way, by the law of its stay times. In random cases of this kind that happened in a little less than half.

A push that acts on the switch alone narrows the hiding place further: an engine that hides from every record under every such push needs at least two hidden states that are alike in up rate, down rate and share of the push.

## Scope

**One way for each jump is needed.** If the switch can go up by one way and come down by another, only the sum of the rates shows in the record. Example with one hidden state: way A up 1, down 1; way B, with fuel, up 3, down 1. A flow of 1/3 runs around the two ways and gives heat 0.366 per unit of time, and the record has no arrow. The proof speaks of the joined rates.

A proof about model machines with constant rates and endless records without missed jumps. **The arrow can be as small as one likes at a fixed heat, and a record without an arrow never proves balance,** since the watcher cannot see whether the products differ. Even if they differ clearly, the arrow fades when the hidden flips are fast: with one hidden bit and hidden flips s times faster it falls like 1/s^2, while the heat stays. So no number of jumps excludes an engine unless the speed of the hidden flips is known to be bounded. Equal products are needed for a blind record, but with three or more hidden states they are not enough.

The sentence on pushes holds if the push leaves the hidden flips alone, in all machines that are compared. If it may also change them it is false: then a machine in balance can give the same answers as a driven one. The switch alone cannot confirm a clean push.

## Why

1. Read the record backwards. It belongs to the reversed machine. Its up rate in state h is d_h p(h,1)/p(h,0) and its down rate is u_h p(h,0)/p(h,1), where p are the chances at rest. So **the product of the two rates is again u_h d_h.**
2. An up jump followed at once by a down jump marks each hidden state h by the number u_h d_h. If all these numbers are different, sums of rows of such quick pairs pick out one single state h, by the same sum in both machines.
3. If the record has no arrow, both machines give the same chances. Picking out h before and after a jump gives u_h p(h,0) = d_h p(h,1). Picking out g and h around a short stay gives the same for the hidden flips between g and h. That is balance.
4. The other direction is known: a machine in balance has no arrow.

The smallest case can be checked in one line. With two hidden states, "down, up, down" in one instant minus "up, down, up" is -J (u_0 d_0 - u_1 d_1), where J is the flow around the loop.

For pushes the same method works, with the two rates and the share of the push in place of the product.

Computer: 1,200 driven machines with two to four hidden states and different products all showed an arrow, the smallest 0.0004. A second program compared rows of quick jumps with the flow on every edge in 2,485 machines and found no break.

Wrong if: a driven machine with all products different, and every hidden state visited, has a record without an arrow.

## Corrects

Our claim clm-bgghce3k says of the case with two hidden states and equal products that no longer record shows the engine. That is right for the arrow only. By the law of the stay times the record alone excludes balance in 44 to 49 percent of random cases of this kind (two programs, 12,000 and 20,000 machines). For the rest a balanced machine with the same whole record was built in all 925 cases tried; that it always exists is not proved.

## Known before

This follows from known methods in a few steps. A hidden machine can be learned from its records only up to hidden states that look alike from outside. This is known without inputs (Kienker 1989, Ryden 1996, Larget 1998: abstracts or later papers only) and, in discrete time, with chosen inputs (Shaw and others, arXiv:2601.18930). For streams of single events whose rate depends on a hidden state, different rates are known to fix the hidden machine up to names (Ryden 1996, as cited by later papers). For three hidden states with other kinds of results, the record has an arrow exactly if the chain is driven and all three look different (Chen, arXiv:1101.5482). Many balanced schemes have driven twins with the same record (Bruno, Yang, Pearson 2005). A push can show a drive that a record hides (Netz, arXiv:2310.08886) and can miss it (Altaner and others, arXiv:1604.08832).

We did not find the statement for a switch, with the product in place of the rate, nor the step from "no arrow" to "balance". Somebody should read Ryden 1996 (doi 10.1017/S0021900200100087) in full before more is said than "not found".
