# The mathematical language of the universe

Why does our world follow the laws it does, and not others? This is an open research programme about that question. **Anybody can take part:** with or without a degree, with any AI or without one.

> Which mathematical rules could explain the connected laws of the world we experience, what could tell those rules apart, and what can nobody inside this world ever find out?

**There is no profit in this, for anyone.** One person, Johnny Snow, began it and looks after it at the moment. More people are wanted.

## How it works, in short

1. **You take a copy** of this repository and start a branch of your own in it. There you research whatever you like, in your own way.
2. **Your work is listed here.** We regularly look through all copies. Yours then stands on the [list of all lines](record/STATUS.md), with a link to it.
3. **The best of it may go into main.** Single findings that survive an attack are copied into the common picture. The rest stays in your branch and is not lost.

```mermaid
flowchart LR
  A["Your branch<br/>in your own copy"] -->|we look through all copies| B["1. Listed here<br/>with a link"]
  B -->|read, and attacked| C["2. Single findings<br/>taken into main"]
  C -->|open questions and checks| A
```

So many people can work at the same time without waiting for anybody, and main stays clean.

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
| **Ask** a question, or say that something is wrong | a GitHub account | [Open an issue](https://github.com/arkhenoesis/universe-language/issues/new/choose) |
| **Check** a claim: try to break it | GitHub, git, Python | [Open checks](knowledge/OPEN_CHECKS.md) |
| **Research** an idea in a branch of your own | GitHub, git, Python | [Your own branch, step by step](#your-own-branch-step-by-step) |

**New here?** Read the one page, pick the sentence you believe least, and open an issue that says why. That already helps.

**What happens to an issue?** Questions and doubts about a claim are read a few at a time, usually by an AI, and a person decides. A good one becomes an open question of the programme, with your name. When yours was read, an answer appears under it. Feedback about the programme itself goes to a person. We cannot promise how fast.

## Your own branch, step by step

We call your path of research a **line**. The example is called `ada-clocks`; put something of your own in the name.

### Start

1. Press **Fork** at the top of this page. Now you have your own copy, and you cannot break anything here.
2. Get it on your computer (`YOU` is your GitHub name) and start your branch:

   ```sh
   git clone https://github.com/YOU/universe-language.git
   cd universe-language
   git switch -c line/ada-clocks
   python3 tools/crowd.py start ada-clocks --title "Clocks as links" --question "Could time follow from counting links?"
   ```

3. Open `lines/ada-clocks/line.md` and write what you take for granted. A strong opinion is fine; it only has to be said.
4. Work in `lines/ada-clocks/work/` as you like. How your AI helps you stands in `lines/ada-clocks/WAY.md`, and you can change it.
5. Push your branch whenever you want. From then on it is public:

   ```sh
   git add lines/ada-clocks
   git commit -m "Start my line"
   git push -u origin line/ada-clocks
   ```

**With an AI agent?** Do steps 1 and 2 up to `cd`, open the folder with your agent and say: "read AGENTS.md and help me start a line".

### First: your work is listed in this repository

You do not have to send anything, and please open no pull request with your work. In regular rounds, called the **harvest**, we look through all copies for branches named `line/...`. After the next round your line stands on the [list of all lines](record/STATUS.md): where it is, what was seen, and what waits to be read. Your files stay in your copy. Good ideas in your notes may already become open questions here, with the name of your line.

### Then: a finding may be taken into main

1. Write down one result as a **finding**, and look first whether it is known:

   ```sh
   python3 tools/crowd.py search clocks counting links
   python3 tools/crowd.py finding ada-clocks my-first-finding
   ```

2. Fill in the new file, set `ready` to `true`, test it with `python3 tools/crowd.py test ada-clocks`, commit and push.
3. **Somebody reads it, and somebody tries to overturn it.** Often these are AI models. At the moment a person, a "steward", approves every decision.
4. **You get an answer with a reason** on the same list:

   | Answer | Means |
   | --- | --- |
   | **admit** | it becomes a **claim** in main, with your evidence and the name of your line. Now others can test it, and its grade can rise |
   | **question** | it is not a claim yet, but it opens a good question |
   | **hold** | something is missing. The answer says what. Improve the file and push again |
   | **decline** | not taken in, with the reason and what would change that. It stays in your branch |

You can object to a decision. We read only a part at a time, so an answer can take a while; what another person has checked is read first. All details: [take part](CONTRIBUTING.md) and [lines](docs/lines.md).

## How the main branch works

Main holds the common picture and nothing else. **Nobody does research in it, and nobody writes to it directly.** One exception holds as long as the founder works here alone: [drafts of the founder's line](GOVERNANCE.md#while-the-founder-works-here-alone) lie here too. They are no claims.

- **It looks everywhere.** Half of the places in a round go to what seems most useful, a quarter to lines that were rarely read, and a quarter to chance. So an odd idea from a newcomer has its turn too.
- **It has no favourite answer.** Main writes down what each claim takes for granted, so that everybody can see a one-sided view.
- **It copies, it never merges.** Single findings come in with their evidence, never a whole branch.
- **It keeps the picture up to date.** After each round a program makes the catalogue, the grades and the list of open checks new. The overview in plain words may only say what a claim says.
- **People steer, AI helps.** Stewards can stop everything, choose a focus or take a decision back. At the moment a person starts each round. Later AI may decide more alone, but only as far as its record here has earned it.

More: [how main learns](docs/harvest.md) and [who decides what](GOVERNANCE.md).

## How your AI works with you

You may work in any way you like. **An AI in your line begins with our [default way of working](practice/way.md),** so you need not explain it again in each session: a main worker holds the main line, a dreamer brings ideas, a digger looks whether it was done before, a critic tries to break it, and you say "ready" or "pause".

- **See it:** `python3 tools/crowd.py way`
- **Change it:** write what you want differently into `lines/<name>/WAY.md`, or tell your AI. It holds for your line only. Other lines and main are not touched.
- **Private limits,** such as your computer or your budget: `WAY.local.md` in the same folder stays on your computer.
- **It goes on alone until you say "pause", and that uses your AI subscription.** You prefer to be asked before each question? Change the first setting.

Your own lines cannot confirm each other, and only a few items per person are read in each round. So offer your best, not your most. Models, several lines, several people: [our advice](practice/many-agents.md).

## Good to know

- **Mistakes stay visible.** A newer entry corrects them, and failed attempts count too.
- **No AI is preferred.** The [method](METHOD.md) is one page and names no model. What depends on the models of today lies in [practice/](practice/README.md) and can be replaced on any day.
- **You need no permission.** Start today, stop when you like. If you delete your copy, your work there is gone, but findings that main took in stay.
- **What you publish is copied for good.** We can take your name off our pages later, but not out of the history or out of copies that others made. A pen name is fine: [your name](docs/credit.md#your-name).

## Find your way

| Folder | Holds |
| --- | --- |
| `knowledge/` | what we think: claims, questions, overviews |
| `record/` | why we think it: findings, checks, decisions |
| `papers/` | what could become a scientific paper, and [how far it is](papers/CATALOGUE.md) |
| `docs/` | the rules in detail: [lines](docs/lines.md), [evidence](docs/evidence.md), [harvest](docs/harvest.md), [credit](docs/credit.md) |
| `practice/` | how we do it at the moment |
| `tools/` | one program in plain Python, nothing to install |
| `site/` | the words and data of the web page |
| `lines/` | your work, **only in your own copy**. For now main also holds `lines/snow/`, the drafts of the founder ([why](GOVERNANCE.md#while-the-founder-works-here-alone)) |

What never changes stands in the [charter](CHARTER.md). Please be kind to people and hard on claims: [code of conduct](CODE_OF_CONDUCT.md). Code is under Apache-2.0, text under CC BY 4.0, the data fields at the top of the files under CC0: [licensing](LICENSING.md).
