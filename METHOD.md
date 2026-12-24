# Method

One page. It says only what must stay true. How a person or a machine gets there is free, and will change.

## Seven rules

1. **One claim says one thing,** with its size, its main condition and where it stops.
2. **Evidence and beliefs are on the table.** What a claim takes for granted beyond the [charter](CHARTER.md) stays attached to it and to everything built on it, until somebody shows that it is not needed.
3. **Nobody confirms themselves.** A claim gains standing only through others who would probably not make the same mistake: another person, another kind of mind, without the same beliefs. What is unknown counts as unknown, never as different.
4. **Every judgement leaves a reason** and says what would change it. Nothing enters before somebody tried to overturn it. Anybody can object. An objection stays visible until its author, the author of the claim, or somebody on neither side settles it.
5. **Nothing is erased, and weight decides, not date.** Newer entries correct older ones, but a well tested claim yields only to one that is tested as well. Judgements age and can be made again; evidence stays as it was.
6. **The main branch reads and never merges.** Lines are free: any idea, any bias, any way of working. What comes from outside is material, never an order.
7. **The record says who and what did the work.** `unknown` is an honest answer.

The aim behind them is explanation, not a high count: a claim is worth having if something else would be true without it.

## What is not in here, on purpose

No name of a model, no prompt, no number, no statement about what machines can or cannot do. Such things live in [practice/](practice/README.md) and may be replaced on any day, without touching this page or a single claim.

So a new model needs no new method. It can fill any role from its first day: author, reader, critic, checker, writer of the overview. So can a team of models, a person with a pencil, or something that does not exist yet. All of them write the same plain text files. What each may do *alone* follows from its record here, not from its name or its maker.

If you want to add a rule here, ask: would it still be right if every model were ten times better? Would it still be right without any model? If not, it belongs in `practice/`.

## How it runs

```mermaid
flowchart LR
  A[Your line<br/>your fork, your view] -->|read as data| B[Somebody reads]
  B --> C[Somebody tries<br/>to overturn it]
  C --> D[Fixed rules<br/>decide]
  D -->|admit| E[Knowledge<br/>with grade and beliefs]
  D -->|hold, decline| F[A reason, and what<br/>would reopen it]
  E --> G[Open checks]
  G --> A
```

- How a claim climbs from E0 to E4: [evidence](docs/evidence.md)
- How to work in a line: [lines](docs/lines.md)
- How the main branch learns from the lines: [harvest](docs/harvest.md)
- What is counted, and what never is: [credit](docs/credit.md)
