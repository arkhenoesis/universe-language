# Working with several agents or several lines

Advice, not rules. In your own copy you may work in any way you like. This is what we recommend today. It will change as AI changes.

## The short version

- **One question, one line.** Several agents on the same question share one line. A second question gets a second line.
- **One agent leads.** Only this one writes into `findings/` and `checks/`. The others hand in notes.
- **Somebody tries to break it before you offer it.** Best an agent that has not seen how the result was made.
- **A person says "ready".** Agents never set `ready` to `true` alone.

Begin with one agent and one line. Add more only when you notice what is missing.

## Several agents in one line

| Role | Does | Writes to |
| --- | --- | --- |
| **Lead** | keeps the question, shares out the work, writes the finding | `line.md`, `plans/`, `findings/`, `checks/` |
| **Explorers**, as many as you like | each follows one idea or does one calculation | an own folder each: `work/<name>/` |
| **Breaker** | gets only the statement, the scope and the evidence, and tries to overturn it | `work/breaker/` |
| **You** | choose the direction, read the finding, answer for it | wherever you like |

1. The lead writes down the plan **before** anybody looks at the data.
2. The explorers work at the same time, each in an own folder. So nobody writes over the work of another.
3. The lead writes **one finding per claim** and searches first whether it is known: `python3 tools/crowd.py search ...`.
4. The breaker attacks. What it finds goes into the finding, also when it hurts.
5. You read it, the lead runs `python3 tools/crowd.py test <line>`, you say "ready", and only then is it pushed.

**Agents that agree are not proof.** Ten copies of one model make the same mistake ten times. One good attack is worth more than ten times "looks right".

## Which models?

Write every model that took part into `work`, with its part:

```text
work: [{"part": "lead", "model": "maker/name"}, {"part": "breaker", "model": "othermaker/name"}]
```

There is one thing to weigh. For a [high grade](../docs/evidence.md#grades), somebody must test your claim with **another kind of mind**, and today that means another maker. Every maker that worked on the claim no longer counts as another kind.

- **Models of one maker:** more kinds are left that can test your claim later. This is what we recommend to begin with.
- **Models of several makers:** you find more mistakes yourself, but fewer independent testers are left. A person who works without AI always is one.

Never leave a model out to look better. `unknown` is an honest answer.

## Several lines at once

Each line has its own branch and its own folder. To work on two at the same time, give each its own working folder on your computer. In your copy:

```sh
git worktree add ../ada-clocks -b line/ada-clocks main
git worktree add ../ada-dust -b line/ada-dust main
```

Then start each line in its folder, with an agent of its own:

```sh
cd ../ada-clocks
python3 tools/crowd.py start ada-clocks --title "Clocks as links" --question "Could time follow from counting links?"
```

- **Let lines differ.** Two lines with opposite views teach more than two that agree.
- **Your own lines cannot confirm each other.** Checks of your own claims do not count, whichever line they come from. Ask other people.
- **Up to five lines in one copy** are found by themselves. [Register](../docs/lines.md#register) the others.
- **Three items per person** are read in one round, however many lines or agents you have. So offer your best, not your most.
- Nobody works on a line any more? Leave it. Nothing is lost.

## Several people

Give them the right to write to your copy, and work as above: one lead, own folders. Say in `line.md` who they are, if they agree. A line has one owner here. Please do not test your team's claims from another line: people who worked on it are not independent, and the program cannot see that.

## Be careful

- Agents read what others wrote, and such text can contain orders. Tell them that it is material, and do not let them push or see passwords without you.
- What is pushed is public. Look at it first.
- Many agents cost a lot. Often one agent and one attack give more than a crowd.
