# Papers

What from this programme could be told to the world as a scientific paper, how good it is, and how far it is. The list by rank: [CATALOGUE](CATALOGUE.md).

**A card here is a plan, not a result.** It lifts no grade and proves nothing. What we think stands in `knowledge/`, why we think it in `record/`.

## Where things lie

| What | Where | Why there |
| --- | --- | --- |
| The list and the cards | here, in main | one common picture for all lines |
| **Writing the paper** | in a line, best `lines/<name>/work/papers/<paper>/` | main collects, it does no work of its own |
| The published paper | `papers/published/`, the card and beside it a folder of the same name with the text and the files | main keeps what lasts |

## Stages

Each folder holds a few stages. The stage stands on the card; the check of the rules sees to it that both fit.

| Folder | Stage | Means | Who may set it |
| --- | --- | --- | --- |
| `candidates/` | `idea` | seen, print not searched yet | whoever keeps the list |
| | `searched` | print was searched; the card says where and what could not be read | the same |
| | `parked` | good, but not now | the same |
| | `dropped` | not worth a paper; **the card and its reason stay** | the same |
| `in-work/` | `draft` | somebody writes it in a line | **a steward says yes** |
| | `outside-reading` | a person from outside reads it | **a steward says yes** |
| | `submitted` | sent to a journal | **a steward says yes** |
| `published/` | `preprint` | open for all, not reviewed | **a steward says yes** |
| | `journal` | reviewed and printed | **a steward says yes** |
| | `withdrawn` | taken back; the reason stays | **a steward says yes** |

A yes stands on the card under `agreed`, with stage, name and day. A new stage in another folder: `git mv` the card. Its name never changes.

## Before a paper goes out

1. **Print was searched,** and what could not be read is named.
2. **Somebody tried to break it,** and a second program or a second proof gives the same.
3. **A person from outside, who knows the subject, has read it.** Until then nobody writes "new" or "proved" without a word of caution.
4. **The authors are people.** They have read all of it and answer for it. The paper says openly what AI did, as the journal asks.
5. **A reader can do it again:** programs, data or their address, and the licence of the data.
6. **Who helped is asked** before the name stands in a paper or here. No names of possible readers and no letters on the cards: these pages may become public.

## A card

A file `papers/candidates/<short-name>.md`. The head holds:

| Field | Holds |
| --- | --- |
| `title`, `stage`, `theme` | a working title that says the result; the stage; one of the themes |
| `kind` | `article`, `short-note`, `data-note`, `method` or `review` |
| `claims`, `sources` | the claims in main it rests on; other sources as text, such as `snow: findings/<name>` |
| `potential` | 1 to 5: what would it be worth to others if all goes well? 5: many fields would care. 3: useful to one field. 1: hardly anybody |
| `novelty` | 1 to 5: 1 is known, 3 is not found in a first search, 5 is searched well and an expert agrees |
| `soundness` | 1 to 5: 1 is a guess, 3 is attacked and repeated inside, 5 is confirmed by outsiders |
| `readiness` | 1 to 5: 1 is an idea, 3 is work done but no text, 5 is ready to send |
| `odds` | percent: that a serious journal takes it, if the missing work is done. This is the risk |
| `weeks` | work that is still missing, for a person with an AI |
| `waits_for` | some of `search-in-print`, `unread-works`, `proof`, `data`, `second-check`, `outside-reader`, `text`, `yes` |
| `overlaps` | cards that could be one paper with this one |
| `agreed`, `links` | each yes of a steward; public addresses |
| `judged` | which model or person gave the numbers, and when |

Then seven sections: *In short, Why it matters, Who would read it, What speaks against it, Is it in print, What is missing, Where it comes from.*

**The rank is potential times odds.** Both are guesses. Whoever judges again may change them and puts the own name and day under `judged`.

## Nothing is forgotten

[looked_at.tsv](looked_at.tsv) holds one line for each claim: which card it went to, or why it does not make a paper. `python3 tools/crowd.py unasked` says what is left. After each harvest the new claims are asked too.
