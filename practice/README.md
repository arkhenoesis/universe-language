# Practice

How we do it at the moment. Everything in this folder may be changed or thrown away when something better exists. The [method](../METHOD.md) does not depend on it.

| File | Is |
| --- | --- |
| [reader.md](reader.md), [critic.md](critic.md), [synthesis.md](synthesis.md) | what we ask of somebody who reads, attacks or sums up. They name the goal, not the steps, so that a better reader is not held back |
| [settings.json](settings.json) | how much is read per harvest, limits against abuse, how much proof a reader needs before deciding alone, when a steward is asked, which names belong to one maker |
| [feedback.md](feedback.md) | what we ask of somebody who sums up the feedback on the programme itself |
| [harvest.sh](harvest.sh) | one harvest without a hand |
| [habits.md](habits.md) | what we learned from our mistakes |
| [way.md](way.md) | **the default way of working in a line,** and how you change it for yourself |
| [many-agents.md](many-agents.md) | which models, several lines, several people |

## A new model appears

Nothing has to be prepared. Write it as `maker/name` in `work` and use it for anything. To let it decide without a steward, let it earn that like all before it: `python3 tools/crowd.py trust` shows how each pair of reader and critic did.

It may also read again what others held or declined: `python3 tools/crowd.py scan --again`. Better readers may see what we missed.

If a new model works better without `reader.md`, use another text. What counts is the answer: a decision that passes the rules.

## What is "another kind of mind"?

Two minds are of different kinds if they would probably not make the same mistake. Today we go by the maker who trained the model: `maker/name`. A model you trained yourself carries your own name as maker; one that you only adapted carries the name of whoever trained its base. This is a rough measure. If a better one appears, change it here and in `Store.kinds`; what was admitted before keeps the kinds it had.

## Commands that give a text to a model

Any program will do that reads a text and prints an answer, and that can not write, send or see secrets while it reads. For example, with Claude Code started without tools:

```sh
claude -p --tools "" --model opus
```

A service with an API, a model on your own computer, a team of models behind one script, or a person who types the answer work the same way. The answer may stand in a file too: `--reader "cat answer.json"`. Try a command once by hand before a harvest: logins expire and names of models change.
