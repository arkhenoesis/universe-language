# Lines

A line is the independent work of one person or group. It lives in your fork of this repository, on a branch `line/<name>`, in the folder `lines/<name>/`. Nobody else uses this folder, so updating your fork never gives a conflict.

```text
lines/ada-clocks/
  line.md        your question, and what you take for granted
  WAY.md         how your AI works with you: only what differs from the default
  findings/      one file per claim you offer
  checks/        one file per claim of others that you tested
  plans/         plans written before you looked at the data
  work/          anything, no rules
```

**Why not a branch in this repository?** GitHub lets only people with write access create branches, and nobody can give that to hundreds of strangers. A fork is a branch that you own.

**Names.** Put something of your own in front: `ada-clocks`, not `clocks`. A name belongs to whoever the harvest saw first.

**Update your fork** to see new claims, on GitHub with "Sync fork", or:

```sh
git remote add programme https://github.com/arkhenoesis/universe-language.git    # once
git pull --no-rebase programme main
```

Your line stays as it is. A new [default way of working](../practice/way.md) comes along with the update; what you wrote into your `WAY.md` still wins. The harvest does not read `WAY.md`.

## The head of a file

Each file starts with a head between two `---` lines, one `name: value` per line. Values are JSON: `"text"`, `true`, `["a", "b"]`. The tool writes it for you, and `crowd.py test` tells you what to repair.

| Field in a finding | Meaning |
| --- | --- |
| `ready` | `true` when you want it read |
| `type`, `result` | see [evidence](evidence.md#a-claim) |
| `assumes` | what this claim takes for granted beyond the charter, besides what `line.md` says. One full sentence each, or an `asm-` number |
| `depends`, `corrects`, `answers`, `related`, `same_as`, `contradicts` | `clm-` and `qst-` numbers of the main branch |
| `evidence` | files in your line, for example `["work/fit.py", "work/fit.txt"]`; at most 1 MB each and 5 MB together. Larger data: give its address and SHA-256 in the text |
| `plan` | a file in `plans/` that a harvest saw before the result |
| `work` | who or what did it: `part`, `model`, `effort`, `tool`, `hours` of people, `cost`, or anything else that may matter later. Write a model as `maker/name`, for example `anthropic/claude-opus-5-6`. `[{"part": "all", "model": "none"}]` means no AI, `"unknown"` that you do not know |

A field of your own begins with `x_`.

**A new version** of a finding is simply the changed file. If the old one is already a claim, the new one corrects it: it replaces the old one as soon as it is tested as well. To give the old one up at once, object to it.

## Bias

Welcome. What you list under `stance.assumes` sticks to all your claims on the main branch, and to whatever others build on them. An independent rebuild or proof that does without it takes it off again; leaving it out of the next version does not. A reader who finds an assumption that you did not name adds it.

## Register

You need not: harvests also look through the forks. Registering makes sure that every harvest reads you. Send a pull request that adds **one file**, `record/lines/<name>.md`:

```text
---
id: "ada-clocks"
person: "ada"
repository: "https://github.com/ada/fork"
---

One sentence about the line.
```

`person` is your account name as GitHub writes it. More fields if you need them:

| Field | For |
| --- | --- |
| `folder` | another folder than `lines/<name>`; `""` for the whole repository. The harvest then reads the default branch |
| `branch` | another branch |
| `title`, `question`, `stance` | if the repository has no `line.md` |
| `status` | `"resting"` when nobody needs to look any more. Your claims stay |
| `profile` | `true` if you want a public [profile](credit.md#people) |

**Your research is already somewhere else?** Register that public repository (GitHub, GitLab or Codeberg) with `folder: ""`. The harvest reads notes, programs and tables there and may turn ideas into **questions** that name your line. Only you can turn something into a claim, by offering a finding in a folder `findings/` there. The tool writes and tests it from a copy of this repository: `python3 tools/crowd.py finding PATH/ my-finding`, then `python3 tools/crowd.py test PATH/`. For another host than GitHub, put a file into that repository that names your GitHub account and open an issue; a steward then registers it.
