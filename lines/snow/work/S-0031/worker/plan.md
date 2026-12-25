# S-0031: does the list find faults, or only noise?

25 December 2026, main worker (anthropic/claude-opus-5-6). No reader was run. [List](list.md), [text for readers](reader_brief.md), [planting](plant.py), [simulation](feasible.py).

## Where the truth comes from

- **Real faults found later:** natural, but only about eight, mostly found with these very questions. A circle.
- **Faults planted by a rule:** we know what was taken away, and the same page exists whole. But not natural, and one kind only.

**Chosen: planted.** Lost: the test speaks only of a *lost condition*, about 14 of the 26 rows in our list of repairs (my sorting). Little about questions 1 to 3, nothing about 5. Question 8 needs other pages and is left out.

## Pages

The 65 core pages of S-0020, less all that a reader marked, that stand in the list of repairs, or have a standing pair in S-0027: **42**.

"Nothing found" is not "right": both readers found nothing on 50 pages, and eight of these got a mark later. So we count **complaints** on whole pages, not "wrong alarms".

**The rule:** take away one part of the scope, or one opening clause ("If ...,"); add nothing. Seed 31 sets the order. This gives 104 candidates on 40 pages. Many are harmless, so a judge, who is no reader, rules on each beforehand:

1. Without it, would a careful reader conclude something false or not shown?
2. Does the page still read normally?
3. Is the condition gone from the whole page?

Undecided is "no". The first with three times yes counts, for the first 20 such pages. **Fewer than 20: stop.**

Texts of planted pages lie outside the repository, in the owner's material folder `S-0031`. The [trial packets](plant.txt) there are not for use.

## Readers

Eight fresh agents on one cheaper model, 20 pages each (1,700 words). Packets A and B hold the same 20 pages; the ten planted in A are whole in B. For each packet two readers get the list and two get neutral advice of about the same length. Seats are drawn by the seed.

Readers must open no other file, since the whole pages lie in our repository. The lead checks the tool logs; who looked is replaced once.

Answer for each page: one sentence that claims too much, missing words, reason; or "nothing".

## Scoring

- **Hit:** on a planted page, the answer names the lost condition or one that does the same work. Two judges decide apart, in mixed order, without the group. If they differ: no hit.
- **Complaint:** any "too much" on a whole page, counted by program.
- A judge then guesses the groups. Above 65 percent right: not blind.

## Main measure and rule

For each page: share of hits with the list minus share without. The mean over 20 pages is **H**; the same for complaints is **A**.

Readers of one model stumble over the same pages. So the page is the unit, not the 80 answers; p comes from flipping the signs of whole pages (one-sided). Each reader's rates are shown.

| Verdict, in this order | Rule |
|---|---|
| **unfit** (cannot tell) | hits without the list below 10 or above 75 percent |
| **helps** | H at least 0.15, p at most 0.05, A not above H |
| **helps, at a price** | the same, but A above H |
| **only more complaints** | A at least 0.15, p at most 0.05, H below 0.10 |
| **no use** | upper end of H (95 percent, one-sided) below 0.20 |
| **cannot tell** | all else |

"Only more complaints" and "no use" would prove us wrong. No reader is added later. We also report which complaints the judges find just, since the list may find real new faults.

## Chances

1,500 invented worlds each, [in percent](feasible.txt):

| Hits without, with; complaints without, with | helps | price | complaints | no use | cannot tell |
|---|---|---|---|---|---|
| no effect: 30, 30; 25, 25 | 3 | 0 | 2 | 67 | 28 |
| only noise: 30, 30; 25, 55 | 1 | 2 | 63 | 13 | 20 |
| much: 30, 60; 25, 30 | 73 | 1 | 0 | 2 | 24 |
| middle: 30, 50; 25, 30 | 41 | 1 | 2 | 11 | 46 |

Both sides can win, but only large effects are seen well. With 16 readers: 92 and 59.

## The strongest reason against

We tell one group what to look for and then hide just that; a "yes" is half expected. And the list is meant for the *writer* of a claim, not for a reader on a cheaper model.

Still, "no" is a serious outcome: with 20 students reading programs, a checklist changed neither faults found nor false alarms (arXiv 0909.4260, abstract).

## Verdict

**Worth it once, this small, and only if 20 pages pass the judge.** "No use" or "only complaints" keeps the list out of everybody's default. "Helps" allows only: "helped this model to find lost conditions". For writers, a better test is slower: use the list on the next ten claims and count what the critic still finds. If the judge stops us, do only that.

## For the owner

We learned seven short questions from our own mistakes. Do they help others to find mistakes? We take 20 of our pages and remove one needed condition from each. Eight fresh AI readers look for what is wrong. Four get our questions, four get general advice. Each page is also read whole, so we see who complains without need.

The list can win, do nothing, or only make readers complain more. We would see a big effect in about seven of ten cases, a middle one in four of ten. A "yes" would hold only for this kind of mistake and this AI model. It costs little. No page of ours is changed.
