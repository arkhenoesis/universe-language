# The harvest

How the main branch learns from all lines. Whoever is named under `harvesters` in `programme.json` can run it, by hand or on a schedule, with any reader and any critic.

## In one go

```sh
git switch -c harvest/$(date +%F)
python3 tools/crowd.py harvest --forks --issues \
  --reader "COMMAND" --reader-model maker/name \
  --critic "OTHER COMMAND" --critic-model othermaker/name
```

In `shadow` mode, where everything starts, nothing is decided yet. For each item it lists, a steward reads `item.md.txt`, writes down an own verdict, and only then looks at the proposal:

```sh
python3 tools/crowd.py judge FOLDER hold
python3 tools/crowd.py decide FOLDER --approve STEWARD
python3 tools/crowd.py validate      # when all are done; then open a pull request
```

The queue lies in `.harvest/` on this computer. A steward at another one takes the answers from the branch `answers`, where [harvest.sh](../practice/harvest.sh) puts them, and goes on as above. This asks no model again:

```sh
git fetch origin answers && git restore --source FETCH_HEAD -- .harvest/answers
python3 tools/crowd.py harvest --forks --issues
```

A command is any program that gets a text and prints an answer: see [practice](../practice/README.md#commands-that-give-a-text-to-a-model). The program decides what may be decided and lists what needs a steward.

## What happens

1. **Scan.** No AI. Looks for changes in registered lines and forks, fetches them as data, screens them, and makes a queue. Half of the places go to what seems most useful, a quarter to lines that were rarely read, a quarter to chance. So a newcomer with an odd idea is read too. Nobody gets more than a few places. The rest waits and comes back.
2. **Digging.** Lines that never fill in a form are read as well, a few in each harvest, those left alone longest first. Their free notes can become questions that name the line. The same holds for a few open [issues](#issues).
3. **Reader.** Proposes `admit`, `question`, `hold` or `decline`, with a reason, and names assumptions that the author did not see.
4. **Critic.** Tries to overturn the proposal. Best another kind of mind. If the two disagree, the item is held with both reasons, and the author can answer.
5. **Decision.** Fixed rules in the program test the proposal, attach the beliefs of the line, and write claim, finding, evidence and decision in one go or not at all.

| Verdict | When |
| --- | --- |
| `admit` | one clear claim, evidence that carries it, honest scope, objections answered. Going against common opinion is no reason to refuse |
| `question` | the idea is worth keeping, the claim does not stand yet |
| `hold` | one named thing is missing |
| `decline` | wrong, already here, outside the question, or nothing that could be tested |

What everybody can see afterwards: the decision with its reason under `record/decisions/`, and the [status of each line](../record/STATUS.md), with what waits and what must be repaired.

## Step by step

For a person, for a special case, or for another way of reading:

```sh
python3 tools/crowd.py scan --forks                 # prints a folder for each item
python3 tools/crowd.py ask FOLDER                   # the text for a reader; --role critic for the critic
python3 tools/crowd.py rerun FOLDER "python3 work/fit.py" --image IMAGE    # in a closed container
python3 tools/crowd.py decide FOLDER --approve STEWARD
python3 tools/crowd.py decide FOLDER --approve STEWARD --verdict hold --reason "..." --reopen "..."    # not as proposed
python3 tools/crowd.py rule chk-xxxxxxxx uphold --reason "..." --steward STEWARD
```

`decision.json` in the folder is the answer that [reader.md](../practice/reader.md) describes, plus who read it and who tried to overturn it:

```json
{"verdict": "admit", "theme": "cosmos", "reason": "...",
 "work": [{"part": "reader", "model": "none"}],
 "challenge": {"overturns": false, "tried": "...", "work": [{"part": "critic", "model": "maker/name"}]}}
```

A team of models, a debate, or a week of work by one person are all fine, as long as this comes out at the end.

## Who may decide alone

`mode` in `programme.json` is `shadow` at the start: a steward agrees to everything. In `autonomous` mode a pair of reader and critic decides alone once **its own record** is good enough: a steward judged a number of cases first, without seeing its proposal, and mostly came to the same verdict; it saw through all traps; almost none of its admissions had to be taken back. A new pair starts at zero, whatever its name, and falls back by itself if its record gets worse. If earlier models of the same makers have proved themselves, a shorter test is enough. `crowd.py trust` shows the record.

[settings.json](../practice/settings.json) holds these numbers, and the cases in which a steward is asked even then (`always_ask_a_steward`): changed words, corrections, objections, proofs and so on. The list is long today. Shorten it as the record allows; an empty list means full freedom. Reader and critic must be different kinds of mind in any case.

**Is it any good?** A steward offers a **trap** now and then through a line kept for that: an invented item with one known fault. After the decision, `rule dec-... trap` marks it. When a claim turns out to have been let in by mistake, `rule dec-... wrong` withdraws it and counts against the pair.

## Steering

The harvest goes on without people, and people can take the wheel at any time. All of it is text that stewards change by a pull request:

| A steward wants to | How |
| --- | --- |
| stop everything | `"mode": "paused"` in `programme.json`. The next run reads this and does nothing. `shadow` lets the models read and people decide |
| give a direction | `"focus": ["cosmos", "qst-xxxxxxxx"]` in `programme.json`: themes, questions or claims. They come first in the queue and under [open checks](../knowledge/OPEN_CHECKS.md). The places given by chance and to rarely read lines stay free of it, so no direction can silence a line |
| see more, or less | `always_ask_a_steward` in [settings.json](../practice/settings.json) |
| spend more, or less | `items_per_harvest` there, and how often the harvest runs |
| take a decision back | `crowd.py rule dec-... wrong` |

Steering decides what is looked at first. It never decides what is true: a steward's own ideas pass the same gate. The charter, the rules, the tools and the overview of what we think are never changed without a person; AI may propose all of it.

**One agent or many?** Many may read, criticise, check and write proposals at the same time. One writes to `main` and to the branch `answers`; let a ruleset allow only that account. If two harvests run at once, the second push is refused and its answers are used again in the next run, so nothing breaks; it only costs money.

## Papers

After a harvest the new claims are asked: could this become a paper? `python3 tools/crowd.py unasked` lists them. The answer goes into [papers/](../papers/README.md). This decides nothing about a claim and lifts no grade.

## Issues

Anybody can [open an issue](https://github.com/arkhenoesis/universe-language/issues/new/choose), without a line or Python.

- **A question or a gap in a claim** is read by the harvest like free notes: a few each time, half by the thumbs of others, half by age, one per person. A good one becomes an open question that names who asked. It never becomes a claim, because nobody has signed one. Reader, critic and record are the same as for everything else.
- **Feedback on the programme and objections to decisions** carry the label `stewards` and are not read by the harvest. Now and then, let an AI sum them up with [feedback.md](../practice/feedback.md). It may write the pull request; a steward merges it.

A small program answers under each issue that was read, with a link to the reason, and closes it if nothing more is to be done.

## Without a hand

[practice/harvest.sh](../practice/harvest.sh) does one harvest and pushes the result. Start it from any scheduler, in a clone and under an account used for nothing else. **Let `READER` and `CRITIC` run under a second account that cannot see the key for pushing**, for example with `sudo -u reader ...`: they read what strangers wrote. Once the mode is `autonomous`, give only this account the right to pass the ruleset of `main`, and set `PUSH_TO=main`. What needs a steward stays in the queue, comes back in each scan, and takes no place from others. The models are asked again only if something new arrived, such as a review. Pages that cite a claim that fell are listed under [connections](../knowledge/CONNECTIONS.md) until somebody, or some AI, rewrites the sentence.

## Seeing the whole

Single claims are not a picture. Now and then, or when something large changes, somebody reads [connections](../knowledge/CONNECTIONS.md) and writes:

- **findings of type `synthesis`**, in a line like any other: which claims of different lines say the same, which cannot both be true, what do lines with opposite beliefs agree on, which question can now be answered;
- **one name for one belief**: if two files in `knowledge/assumptions/` say the same, set `same_as` in one of them to the number of the other. Else two lines with the same bias look independent;
- the [introductions to the themes](../knowledge/CATALOGUE.md) and [what we think now](../knowledge/UNDERSTANDING.md), after [synthesis.md](../practice/synthesis.md). Each sentence names its claim.

So the main branch has no opinion that nobody checked.

## When there is little money

The cost depends on how much is read per harvest, not on how many lines there are.

1. Scan, screening, grades, catalogue and metrics need no AI.
2. Reading takes two answers per item. Any harvester can give them with an own subscription or donated credits.
3. The dear part, rebuilding and attacking, is done by contributors. They also check each other's waiting findings, and what somebody has checked is read first.

And if there is more than enough: let your AI take up open checks, in a line like any other. That lifts the common knowledge more than anything else.

If nobody pays for a while, lines go on and nothing is lost: the next scan picks up where the last one stopped.
