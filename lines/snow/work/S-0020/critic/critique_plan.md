# Attack on the plan of S-0020

Critic, 25 December 2026, anthropic/claude-opus-5-6. No core page was compared with its record. Scripts with output: [test_programs.py](test_programs.py), [rules.py](rules.py), [tells.py](tells.py).

## Verdict: GO WITH CONDITIONS, for the list only. The count does not pass the gate.

## Faults, heaviest first

**1. The main number depends on the reader.** I judged the trial pages before I read the worker's table (but the form had already told me clm-r7c44gr7).

| Page | Worker | I | My reason |
| --- | --- | --- | --- |
| clm-r7c44gr7 | false | false | same |
| clm-axnuecvm | wider | **false** | "no small hidden turn"; by the record's definition turns of one place are always hidden, only not counted |
| clm-x2ms3jw6 | wider | **false** | the factor 1e118 needs the Planck energy as scale; with 1 TeV the record's formula gives 1e70 |
| clm-g5an6782 | clean | **wider** | "strong" has a threshold in the record, none on the page |

*False*: worker 1 of 4, I 3 of 4. A judge may clear two of mine ("unclear word", "natural means Planck"). The form allows both. With "a check of five lines" almost any missing parameter becomes *false*.

**2. "Common" can come from false alarms.** `width.py` assumes there are none. The plan accepts 2 of 12 repaired pages condemned; that fits up to 44 percent false alarms. In a simple model (`rules.py`, readers find 90 percent): 6 real losses and 10 percent false alarms give "common" in 68 percent of cases. No loss at all and 15 percent: 38 percent.

**3. The other outcomes say little.** With no loss at all and readers who find 80 percent, "rare" comes in 27 percent of cases. If readers miss 40 percent, "no count" comes in 56 percent. For the worker's own bet (6), good readers and no false alarms, "between" comes in over 90 percent.

**4. The controls are too easy, on both sides.** A cut page has one clean hole and all else put back. A real page may have several blurred ones. A repaired page is fuller than a real one, so it is condemned less often. Both flatter the readers. Maker, readers and judge are one family: a loss it does not see is never planted.

**5. The quote check catches invention, not shortening.** Invented quotes and a hole in the middle were stopped. These passed: a condition cut off the end, a "not" cut off the front, two words, a heading. A true quote with plain instead of typeset signs was thrown out.

**6. Hiding has gaps.** The key lies two folders above a reader's files; "open nothing else" is only a request. The control "calculated to measured" keeps its old KIND line, a tell. If both forms of a claim get a hit, the judge meets the same record with two nearly equal pages.

**7. Use.** I see nobody outside who would care. Inside, the list has value.

## What must not be committed

Packets, records, answers, `judge.json`, key, `controls.json`. The last is the worst: false sentences under real claim numbers. `form.md` **already quotes a record**, and the branch is pushed after each question.

## What held

65 is right. No page or file name shows a claim number or the words core, cut, repaired. The two forms never reach the same reader. Length and record size of the other claims are close to the core pages.

## Conditions

1. No count, no "rare" or "common", no share. Drop steps 1 and 6.
2. Two strong readers, apart, read all 65. Each hit carries a repaired sentence. The judge tries to clear it.
3. One grade: "the page needs this word". Report where the readers differ.
4. Quotes: whole sentences; typeset signs made equal; void hits saved and sent back once.
5. "Clean" is written as "two readers of one family found nothing".
6. Working files stay outside the repository. Before the push, record quotes in `form.md` and in the list go out, or the owner says yes.
7. Stop after 20 pages, drawn by seed, if fewer than two hits stand.
