---
title: "No finite set of evenly spaced looks can rule out a machine that runs in continuous time"
stage: "searched"
kind: "short-note"
theme: "records-and-time"
claims: ["clm-jr8hsy7u", "clm-q2pd2fj3", "clm-gueep54n", "clm-xhgzr4yn"]
sources: []
potential: 2
novelty: 2
soundness: 3
readiness: 3
odds: 24
weeks: 4
waits_for: ["unread-works", "outside-reader", "text"]
overlaps: []
agreed: []
links: ["https://arxiv.org/abs/1911.02225", "https://arxiv.org/abs/2311.02596", "https://arxiv.org/abs/1708.08494"]
judged: {"model": "anthropic/claude-opus-5-6", "date": "2026-12-26"}
---

# No finite set of evenly spaced looks can rule out a machine that runs in continuous time

## In short

Some tables of chances for one step cannot come from a process that runs in continuous time without memory. One might think such a table proves steps in time. It does not: for every finite chain with positive chances and every number of evenly spaced looks there is a finite machine in continuous time, with hidden states, that gives exactly the same joint chances. A worked case: one walk with eight visible states needs hidden parts; for every fifth look 96 states do it exactly, and for the walk itself at least 35 are needed.

**Why this rank:** useful warning, likely an easy exercise for a specialist.

## Why it matters

It settles a tempting wrong idea: "the record fits only a clock with ticks".

## Who would read it

People who fit Markov models to sampled data. Journals: Statistics and Probability Letters, Journal of Applied Probability.

## What speaks against it

*Obvious to an expert:* store the whole future in the hidden state and let a many-stage clock tick. Our machine is exact only at finitely many looks and grows with their number. The case of one walk is private.

## Is it in print

**Day:** 26 December 2026, 1 look-up, summaries only. **Words:** embedding problem, hidden states, phase-type clock, sampled chain. Many works ask when one table comes from continuous time without memory, for example [arXiv:2311.02596](https://arxiv.org/abs/2311.02596); hidden states were not seen there, but [arXiv:1708.08494](https://arxiv.org/abs/1708.08494) counts hidden states and steps needed to make a map in continuous time. **That is near.** Also near: works on the embedding problem of Markov chains and on the inverse eigenvalue problem ([arXiv:1911.02225](https://arxiv.org/abs/1911.02225)).

**Not read:** the full texts of the works named here, except where the card says otherwise.

## What is missing

1. **Could kill it:** ask whether "phase-type clocks" give this in one line. 1 day.
2. If not, a three-page note with one small example. 1 week.

The steps add up to about 1 week; the card says 4, rounded up, with some room for corrections.

## Where it comes from

Two records; an earlier impossibility for the same walk without memory was the start.

Records of the claims: U-0128, U-0135.
