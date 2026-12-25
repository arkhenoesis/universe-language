# S-0020, plan: how many core pages say more than their record?

Main worker, 25 December 2026, anthropic/claude-opus-5-6. Not carried out. See [form](form.md), [draw.py](draw.py), [check_quotes.py](check_quotes.py), [width.py](width.py) with [output](width.out).

## What is counted

71 core pages. Out: four seen before (clm-qd9bwk8k, clm-s862emys, clm-24ewwq7j, clm-mkm5h8km), one without a record at hand (clm-pt7vmg5d), one whose record has 1.3 MB (clm-pec7rxmq). **65 are left,** and all are read.

**Loss that matters:** a sentence of the page, the false conclusion a careful reader draws from the *whole* page, a case they could really meet, and the sentence of the record that forbids it.

- **false:** by the record the conclusion is not true there. *This is the main count.*
- **wider:** the record limits itself, the rest is open. Counted apart.

## Test of the form: four pages, not core

| Page | Result |
| --- | --- |
| clm-r7c44gr7 | *false*, side: a middle distance became a limit |
| clm-axnuecvm | *wider*: "two-state places" is missing |
| clm-x2ms3jw6 | *wider*: rests on a neutrino mass and an estimate that was not repeated |
| clm-g5an6782 | clean |

So *wider* may be nearly everywhere and would prove nothing as main count.

**A blind spot, seen in S-0019.** For clm-kmm94wtp the lost word stands in the record. For clm-s862emys the decisive sentence of `record.md` lacks it too; only the proof file has it. That "twice" was calculated (clm-zheqcecr) stands only in a program. Our comparison cannot find such cases: **the count is a floor.**

## Steps

1. **Maker** (strong) gets 24 other claims, drawn by seed, none sharing a record with a core page. From 12 that fit it makes two forms each: *repaired* (conditions put back) and *cut* (one taken out).
2. **Lock:** plan, form, seed and the SHA-256 of the key, before any reading.
3. **Eight cheap readers,** 12 items each: 65 core, 12 cut, 12 repaired, 6 seen. No marks, no claim numbers; the two forms of a claim go to different readers. Packets lie outside the repository; readers may open nothing else. Only the lead has the key.
4. **Script:** a hit whose quotes are not in page and record is void.
5. **Judge** (strong, not the maker) gets all good hits, unmarked, and tries to clear each page. "Undecided" does not count.
6. **Cold reading:** the maker reads 12 core pages without a *false* hit, drawn by seed. Its hits go to the judge and are reported apart.

Seen items are reported apart. Expected: a hit on clm-kmm94wtp, none on clm-qd9bwk8k and clm-zheqcecr.

## Rival

"Pages are only short, the scope says enough, the two cases were bad luck."

## Numbers fixed beforehand

k = core pages with at least one *false* loss that stands.

| Outcome | Condition | We recommend |
| --- | --- | --- |
| **rare,** rival wins | k ≤ 3, and at least 11 of 12 cuts found and upheld, and the cold reading adds none | repair these pages, leave the rest |
| **common,** rival loses | k ≥ 10 | go through all pages; until then a note on each |
| **between** | all else | repair; read 60 others, drawn |
| **no count** | fewer than 8 cuts found and upheld, or 3 or more repaired pages condemned | only the list, for human eyes |

"Found" means the planted loss itself, not another hit. "No count" goes before all others. Also reported: main or side sentence, *wider*, where it was lost. My bet: k = 6, between 2 and 12.

## Uncertainty

| k of 65 | If random draws | Really there, if 9 of 12 cuts are found | if 11 |
| --- | --- | --- | --- |
| 3 | 1–13% | 3–11 | 3–7 |
| 6 | 3–19% | 6–18 | 6–12 |
| 10 | 8–26% | 10–28 | 10–19 |

(95 percent; 66 or 70 pages change little.) We read all 65, so the main doubt is what readers miss. Losses cut by hand may be easier than real ones. Core pages are no random part of the 879: no percentage is carried over.

## Cost

Estimate, 3.3 bytes a token, each text once: readers 0.42 million tokens, maker with cold reading 0.10, judge 0.15. **Together about 0.7 million.** Repeated context is extra.

**One maker for all:** the AI that wrote the pages, the readers and the judge. What one overlooks, all may overlook. Agreement lifts no grade. Anybody can check a hit by its two quotes; "clean" cannot be checked so.

## What comes out

A list: page, false conclusion, sentence of the record, proposed wording. We change no claim. The public links to two records were dead, so the owner should agree before quotes are published.

## Strongest reason against

*Repair costs as much as counting. Just compare 70 pages and mend them. That short texts by AI drop conditions is, as I remember, already in print.*

Mostly true. The list is the main gain and would come without controls. Controls and cold reading add about 0.2 million tokens. They buy one thing: to say "clean" with a known doubt, and so to decide about 808 other pages. This is upkeep, not a finding about nature. "Left out silently" is only a picture here.

**Gate:** passes, weakly. Weakest point: who outside would care? For repairs alone, drop steps 1 and 6 and claim no number. The digger should first look for printed counts.

## For the owner

Your programme has 879 short pages. An AI made them from long old reports. Nobody has compared them.

By accident we found a page that lost an important word. So it says too much.

Now we want to compare the 65 most important pages with their reports. Eight helpers read. We mix in pages with mistakes made on purpose, to see how much the helpers overlook. A stronger helper then tries to defend each page.

You get a list: this page, this wrong idea, this sentence in the report, this better wording. We change nothing ourselves.

All helpers are the same kind of AI. They may all miss the same thing. You can check each hit yourself.

It teaches us nothing about nature. It keeps the house clean.
