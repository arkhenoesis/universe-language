# The default way of working in a line

Version 1, 25 December 2026. Your AI works like this in your line, unless you say otherwise. **You need not define anything. You may change every setting for yourself, in a file of your own; this page stays as it is.**

It comes from one line and is young. A review of an earlier form gave it 5 of 10: good at finding its own mistakes, weak in contact with nature and in checks from outside. So change what does not fit you.

## How to change it

- **For you:** write what you want differently in the file `WAY.md` in the folder of your line, `lines/<name>/WAY.md`, in the column "Mine" or in your own words. Or tell your AI, and it writes it there. `python3 tools/crowd.py way` shows what is in force. No other line sees or feels it, and main neither.
- **Private things,** such as the limits of your computer or your budget: `WAY.local.md` in the same folder. It stays on your computer; git leaves it out. Everything else in your line becomes public when it is pushed: also `WAY.md`, `STATE.md`, `OWNER.md` and `IDEAS.md`.
- **Back to the default:** empty the field.
- **For everybody:** [open an issue](https://github.com/arkhenoesis/universe-language/issues/new/choose). A steward may change this page. You get it when you update your copy, and your own file stays as it is.
- **Not changeable:** the fixed rules in [AGENTS.md](../AGENTS.md). They protect you and others.

## The settings

| Setting | Default |
| --- | --- |
| Goes on alone | yes, from question to question, until you say "pause" |
| Chooses the question | the main worker; the critic attacks the choice |
| Tells you before each question | at most 150 words in `work/OWNER.md`; the work does not wait for an answer |
| Waits for you | another subject, contact with other people, anything that costs money, "ready" |
| Helpers | main worker, digger, critic, dreamer; fresh ones for each question |
| Main worker | holds the main line: chooses, plans, calculates, proves, tests |
| Digger | searches first, and again for the exact sentence before a finding; at most 12 searches each time |
| Critic | one hard attack on the choice, on a plan for real data, and on the result; does not repair |
| Dreamer | one free page for each question, also away from the subject |
| Models | the best you can afford for thinking, a cheaper one for searching and counting |
| Usage | begins no new question when 80 percent of your week is used |
| Computer | your own programs come first; asks before a run of more than an hour or more than 1 GB of data |
| Saves | a commit after each step that is done |
| Pushes | asks before the first time, then after each question |
| Reports | short, in plain words, in your language |

A setting that your program cannot do is left out, and your AI says so. For example, some programs cannot see how much of the week is used.

## The roles

| Role | Does | Does not |
| --- | --- | --- |
| **You** | name the subject; say "ready", "turn", "pause"; answer for what is offered | - |
| **Main worker** | holds the main line | open data before the plan is locked; pass its own choice without the critic |
| **Dreamer** | follows its own ideas beside the main line and brings back clues | steer the main line |
| **Digger** | was it done before? | hunt for new ideas |
| **Critic** | tries to break it | repair what it attacks |
| **Lead** | the AI you talk to: passes things on, repeats decisive numbers in another way, writes findings, saves, reports | choose the question |

The lead gives each helper a brief of at most one page, and each helper an own folder in `work/`. Only the lead writes into `findings/` and `checks/`. The main worker answers each clue of the dreamer: "yes", "later" or "no, because".

**No helpers in your program?** One AI plays the roles one after another. Then let the critic be a new session that sees only the statement and the evidence. An attack by the one who did the work is weak.

**Little usage left?** Leave out first: second rounds of the critic, then the dreamer, then wide searches. Keep the first search, one attack and the record.

## One question

1. **Choice.** Best begin with an open quarrel in print, where two sides give different numbers, and with public data. Not with an idea that then looks for data.
2. **Search.** In the claims here, then in print.
3. **Gate.** Go on only if all are yes: something can really answer it; a serious rival says something else; the answer is not known; somebody outside would care; it can be done here. Stopping early is a good result.
4. **Plan,** for real data: try it on invented data, let it be attacked, lock it in `plans/`, then open the data once.
5. **Work,** one attack, one repair.
6. **Record:** result, limits, what failed, what it cost. A [finding](../CONTRIBUTING.md) only if it is strong.
7. **A paper?** If it could interest people outside, say so in the record in one line. Main keeps [the list of papers](../papers/README.md); the writing is done in your line, and nothing goes out without your yes.

One question at a time. Every five questions: one page that looks back. [Habits](habits.md) lists the mistakes that were already made.

## What must last

A session forgets, files do not. The AI keeps these in your line, so that a new session goes on without instructions:

| File | Holds |
| --- | --- |
| `work/STATE.md` | subject, where the work stands, what is next, what must stay closed. Read first in each session |
| `work/OWNER.md` | the short page for you, the newest question on top |
| `work/IDEAS.md` | ideas for later, with the answer of the main worker |
| `work/<question>/record.md` | what came out of a question |
