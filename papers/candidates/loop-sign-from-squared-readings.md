---
title: "How many loads show the sign of a loop when only squared readings can be seen"
stage: "searched"
kind: "article"
theme: "method"
claims: ["clm-2vxyrh44", "clm-zrgx3cvc", "clm-9nf2mxkk", "clm-qcrehaua", "clm-7tfdsb33", "clm-w4xr6jfh", "clm-evyqwa4w", "clm-qd42zpje", "clm-jf3butbz", "clm-2mxug89y", "clm-j4zg3fah", "clm-qtk7vqwc", "clm-722u6aws", "clm-hhmwbv8m", "clm-m945anay", "clm-bmwd2g93", "clm-ktg5zstc", "clm-defjjfrd"]
sources: []
potential: 2
novelty: 2
soundness: 3
readiness: 3
odds: 22
weeks: 9
waits_for: ["unread-works", "outside-reader", "text", "yes"]
overlaps: ["small-proofs-that-a-model-is-too-small"]
agreed: []
links: ["https://arxiv.org/abs/1703.00539", "https://arxiv.org/abs/1811.00465"]
judged: {"model": "anthropic/claude-opus-5-6", "date": "2026-12-26"}
---

# How many loads show the sign of a loop when only squared readings can be seen

## In short

A network of n real parts forms a ring. One can switch loads on and off at the parts and read only squared signals between them. The product of the links round the ring has a sign. **Result:** without loads no reading shows the sign unless one knows how many hidden modes there are; exactly n − 2 loads at once are needed and enough. Extra unknown links do not spoil it, if one may choose the next load after each answer: at most 2n − 4 settings, each with a certificate. The error that can be borne shrinks like the n-th power of the weakest link. A fixed list of settings chosen at random works too; every fixed list that is told beforehand along one chain can be fooled. In the complex case real loads never tell a network from its mirror image.

**Why this rank:** complete and exact, but a known theory stands close and the owner of the problem is still to be found.

## Why it matters

Often only strengths can be measured, not signs or phases. The result says what extra knobs give the sign back, and at what precision.

## Who would read it

People who identify networks from outside: electrical engineering, vibration, quantum graphs; mathematicians of inverse problems. Journals: Inverse Problems, SIAM Journal on Matrix Analysis, Linear Algebra and its Applications.

## What speaks against it

The strongest objection: *who has this problem?* The set-up (one fixed shift, real, exact loads, only squares) is tidy and private. Recovering signs of minors from squares is a known theme ("signed" determinantal problems); an expert may point there.

## Is it in print

**Day:** 26 December 2026, 1 look-up, summaries only. **Words:** principal minors, matrix up to signs, cycle signs, determinantal process, sample cost.

Nearest works: [Urschel, Brunel, Moitra and Rigollet, arXiv:1703.00539](https://arxiv.org/abs/1703.00539): the signs of cycles decide what minors must be known, and the cost grows with the length of the cycles. **Very near in its mathematics.** Also [Brunel, arXiv:1811.00465](https://arxiv.org/abs/1811.00465) for tables with signs. They read minors of the table itself; we read squares of entries of an inverse and may switch loads. **Not read:** both in full.

## What is missing

1. **Could kill it:** read arXiv:1703.00539 and translate: a load switched to infinity strikes out a part, so squared readings with loads may be minors in disguise. 2 days.
2. Find one real device with such a ring and loads. Without one the paper is pure mathematics. 3 days.
3. Choose the core (n − 2 loads; adaptive recovery; error exponent). 2 days.
4. Rebuild the proofs blind; text. 4 weeks.

The steps add up to about 5 weeks; the card says 9, rounded up, with some room for corrections.

## Where it comes from

Six of the first records and two older results. Three natural ideas failed: fixed scalar tests, a told chain, and a whole curve of one mixing ratio.

Records of the claims: B-P57, B-R738, U-0001, U-0002, U-0007, U-0008, U-0009.
