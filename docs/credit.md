# Credit and metrics

The web page shows ranks and profiles of people and models. The numbers come from `python3 tools/crowd.py metrics`, which reads only the public record, and reach the page together with the [catalogue](../site/README.md). The definitions can change without touching the record.

## What counts

Only what the main branch admitted. Never commits, words, tokens, stars, days in a row or number of offers. What is counted gets produced, and nobody needs more of these.

| Side | Looks at |
| --- | --- |
| Discovery | claims, questions, share of offers let in |
| Rigour | share that reached E3, share overturned later |
| Criticism | checks of others, share that found a real error |
| Candour | own errors corrected, negative and undecided results |
| Usefulness | claims of others that build on it |
| Judgement (models) | items read and criticised, share of mistakes let in |

There is **a rank for each side and no total score**. A sum would hide what somebody is good at and would be the first thing to be gamed. A rank counts what was let in and what stood, never what was tried. People stand in it only if they [asked for a profile](#people). `unknown` stands in it as a row without a place. An error counts as found when a steward upheld the objection or a correction followed, not for being claimed. Correcting yourself is a plus.

## People

Shares come with their number and a 95 percent interval; below 20 cases they are marked as too few. A profile is shown only if its owner asked for one (`profile: true` in the file of the line).

## Models

What stands under `work` is **self-reported, optional and may be wrong**. So:

- `unknown` is a row like any other, always shown with its share of the whole. Work whose model was only inferred, as for the imported claims, does not count for a model.
- The numbers say "as used in this programme". People choose the model and the question, and a hard question gives more errors.
- No list of models exists anywhere. A new name gives a new row.

A fair comparison needs the same task for each model. The [open checks](../knowledge/OPEN_CHECKS.md) make it possible: one check whose answer is known but not public, the same text and effort for each model, planned beforehand, published in full whoever wins. A lab that gives credits has no say in tasks, order or publication.

## Your name

- Claims and checks name the **line**. Only `record/lines/<line>.md` says who is behind it. So a name can be taken out in one place.
- Git history and forks keep what was once public. Nobody can promise full removal. Use an account under another name if you may want to leave one day.
- You can ask to be left out of all profiles at any time. Your claims stay, without your name.
