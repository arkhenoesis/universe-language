# S-0019: what counts, written before my own calculation

Main worker, 25 December 2026, anthropic/claude-opus-5-6.

## The claim

[clm-kmm94wtp](../../../../../knowledge/claims/why-quantum/clm-kmm94wtp.md), exact words:

> In a real quantum world every step that leaves all answers of a complete question alone is undone by doing it twice. In a complex world some such step is not. So a silent step (a phase) removes real numbers, also in a world that only jumps. Quaternions and larger balls pass.

Scope on the page: "Finite worlds of density matrices with at least two levels. Elementary proof."

## What I had seen before

Not a clean start. To choose, I read the page and the founding record U-0179 (SHA-256 as named in the claim). The record holds the short proof, so I saw it. I also had a first idea of a counterexample to one reading (R2 below) when I wrote this page. No program had run.

## Parts

- **P1** real world: every such step, done twice, is nothing.
- **P2** complex world: some such step, done twice, is not nothing.
- **P3** so a silent step removes real numbers.
- **P4** quaternions and larger balls have a silent step too.

## Key words and fair readings

- **step.** R1: an undoable change (the record defines it so). R2: any change that quantum theory allows, also one that loses something. The page and its scope do not say which. The theme page explains it as "a step that changes no answer of one complete question", also without "undoable".
- **leaves all answers alone.** For every state each answer has the same chance before and after.
- **complete question.** Its answers are single sharp states, with no finer question behind it. If a finer one exists, P1 fails; the record says so itself. No fault then.
- **undone by doing it twice.** Twice is the same as nothing, for every state.

## Outcomes

- **BROKEN:** P1, P2 or P4 fails under R1, for some finite number of levels.
- **NARROWER THAN STATED:** all parts hold under R1, but P1 or P3 fails under R2, by an example inside the scope as the page gives it.
- **HELD:** all parts hold under R1 and under R2.
- A missing word is called a missing word, not an error of the proof.

## The three likeliest weak places

1. "Every step": steps that lose something, such as a look whose result is forgotten.
2. "Each step is an orthogonal table": true for all level numbers, also for two levels, where the states form a disc?
3. What rests on it: does the core claim clm-s862emys repeat the sentence without "undoable"? Do measured steps, which always lose a little, still speak against real numbers?
