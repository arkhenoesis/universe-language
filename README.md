# The mathematical language of the universe

Why does our world follow the laws it does, and not others? This is an open research programme about that question. **Anybody can take part:** with or without a degree, with any AI or without one.

> Which mathematical rules could explain the connected laws of the world we experience, what could tell those rules apart, and what can nobody inside this world ever find out?

**There is no profit in this, for anyone.** One person, Johnny Snow, began it and looks after it at the moment. More people are wanted.

## Why it exists

Physics describes very well *how* things move, fall and shine. It says much less about *why* the laws are these ones and how they belong together. We look for that "why", in small steps that others can test.

One person and one kind of AI can easily fool themselves. So the work is open now: many people, many ideas and many different AI models should look at the same claims and try to break them.

We start from [three premises](CHARTER.md): there may be more than the universe we experience, its nature may be a computation or something else, and everything that exists is mathematics or can be explained by it. They are hypotheses, not beliefs you must share.

## What is here now

**The programme opens with 879 claims and 231 questions in ten themes,** such as quantum rules, time, space, gravity and the sky. Two examples:

- **A result:** small dust grains push each other around. If one grain is hidden, can a program tell from the movement of the others that one is missing? In five real films it noticed 56 of 65 hidden grains ([claim](knowledge/claims/view-from-inside/clm-5etcvs9c.md)).
- **Still undecided:** do exploding stars close to us look fainter than they should, if one compares them with far ones? A planned test could not tell ([claim](knowledge/claims/cosmos/clm-9aws5u66.md)).

**How far can you trust it?** Not far yet. These first claims come from one person working with AI of one maker. **No outside expert has checked any of them,** and we claim no new fundamental law. So many claims that nobody else has tested should make you careful. That is why your doubt is worth more here than one more idea.

Every claim has a grade, from E0 (somebody says so) to E4 (confirmed by outsiders). People decide whether a claim is taken in, but nobody chooses its grade: a program computes it from the tests that others made. On the first day none stood higher than E1: complete and readable, but not yet tested by others.

## What you can do

| You want to | You need | Go to |
| --- | --- | --- |
| **Read** what we think | nothing | [One page](knowledge/UNDERSTANDING.md), then the [catalogue](knowledge/CATALOGUE.md) |
| **Ask** a question, or say that something is wrong | a GitHub account | [Open an issue](https://github.com/A-R-K-H-E/universe-language/issues/new/choose) |
| **Check** a claim: try to break it | GitHub, git, Python | [Open checks](knowledge/OPEN_CHECKS.md) |
| **Research** an idea of your own | GitHub, git, Python | [Start in ten minutes](CONTRIBUTING.md) |

**New here?** Read the one page, pick the sentence you believe least, and open an issue that says why. That already helps.

**What happens to an issue?** Questions and doubts about a claim are read a few at a time, usually by an AI, and a person decides. A good one becomes an open question of the programme, with your name. When yours was read, an answer appears under it. Feedback about the programme itself goes to a person. We cannot promise how fast.

**Working with an AI agent?** Open your copy of this repository with it and say: "read AGENTS.md and help me start a line". A line is your own path of research.

## What happens to your research

1. **You work in your own copy** (a "fork"). Nobody can disturb you there, and you cannot break anything here. Any idea and any point of view is fine; you only say what you take for granted.
2. **You mark a finding as ready** and push it. You do not have to send it: we regularly look through all copies. We call this the harvest.
3. **Somebody reads it, and somebody tries to overturn it.** Often these are AI models. At the moment a person, a "steward", approves every decision.
4. **You get an answer with a reason** in the [status](record/STATUS.md): taken in, on hold, or declined, and what would change that. You can object.
5. **If it is taken in,** it becomes a claim here, with your evidence, what you took for granted, and the name of your line, whose page says who you are. Now others can test it, and its grade can rise.

We read only a part at a time, so an answer can take a while. What another person has checked is read first.

## How the main branch works

"Main" is this repository. It holds the common picture and nothing else. **Nobody does research in it, and nobody writes to it directly.** It learns from the lines, round by round:

```mermaid
flowchart LR
  A[Lines in many<br/>copies] --> B[Look: what<br/>is new?]
  B --> C[Read]
  C --> D[Try to<br/>overturn it]
  D --> E[Decide, with<br/>a reason]
  E --> F[Claims, questions<br/>and grades]
  F --> G[What should be<br/>checked next]
  G --> A
```

- **It looks everywhere.** Half of the places in a round go to what seems most useful, a quarter to lines that were rarely read, and a quarter to chance. So an odd idea from a newcomer has its turn too.
- **It has no favourite answer.** Your view may be one-sided. Main writes down what each claim takes for granted, so that everybody can see it.
- **It keeps the picture up to date.** After each round the catalogue, the grades and the list of open checks are made new by a program. The overview in plain words may only say what a claim says.
- **People steer, AI helps.** Stewards can stop everything, choose a focus or take a decision back. At the moment a person starts each round and approves every decision. Later AI may decide more alone, but only as far as its record here has earned it.

More: [how main learns](docs/harvest.md) and [who decides what](GOVERNANCE.md).

## Working with several agents or several lines

You may work in any way you like. We recommend:

1. **Begin with one agent and one line.** Add more when you notice what is missing.
2. **One question, one line.** Several agents on the same question share a line. A second question gets a line of its own.
3. **In a line, one agent leads.** The others each work in a folder of their own, so nobody writes over the work of another.
4. **Let one agent try to break the result** before you offer it. Ten agents that agree are not proof.
5. **You say when it is ready.** You answer for what you offer, whoever wrote it.

Your own lines cannot confirm each other, and only a few items per person are read in each round. So offer your best, not your most. Roles, models, commands and limits: [several agents or several lines](practice/many-agents.md).

## Words we use

| Word | Means |
| --- | --- |
| **line** | one person's or team's own path of research, in their own copy |
| **finding** | one result that a line offers |
| **claim** | a finding that was taken in: one statement that can be tested, and the limits within which it holds |
| **check** | an attempt by somebody else to break or repeat a claim |
| **harvest** | the regular round in which the main branch reads the lines and issues |
| **steward** | a person who looks after the main branch |

## Good to know

- **Your line stays yours.** We copy single findings into the common collection, never the whole line.
- **Mistakes stay visible.** A newer entry corrects them, and failed attempts count too.
- **No AI is preferred.** The [method](METHOD.md) is one page and names no model. What depends on the models of today lies in [practice/](practice/README.md) and can be replaced on any day.
- **What you publish is copied for good.** We can take your name off our pages later, but not out of the history or out of copies that others made. A pen name is fine: [your name](docs/credit.md#your-name).

## Find your way

| Folder | Holds |
| --- | --- |
| `knowledge/` | what we think: claims, questions, overviews |
| `record/` | why we think it: findings, checks, decisions |
| `docs/` | the rules in detail: [lines](docs/lines.md), [evidence](docs/evidence.md), [harvest](docs/harvest.md), [credit](docs/credit.md) |
| `practice/` | how we do it at the moment |
| `tools/` | one program in plain Python, nothing to install |
| `lines/` | your work, **only in your own copy** |

What never changes stands in the [charter](CHARTER.md). Please be kind to people and hard on claims: [code of conduct](CODE_OF_CONDUCT.md). Code is under Apache-2.0, text under CC BY 4.0, the data fields at the top of the files under CC0: [licensing](LICENSING.md).
