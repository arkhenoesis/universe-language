# Review of our way of working

25 December 2026. Reviewer: anthropic/claude-opus-5-6, the **same model** as the agents, started by their lead. I took no part in the work, but this is not an outside review. I checked no proof.

**Mark: 5 of 10.** The craft inside is good. But nobody outside has tested anything, nature was never asked, and the owner has no fixed place in the steps.

## What I counted

From the 12 records, `findings/`, `git ls-files` and `git log`.

| What | Count |
| --- | --- |
| Time from first to last research commit | 00:58 to 08:37, one night |
| Iterations | 12, with 14 questions (S-0010 held three) |
| Stopped at the gate | 5 questions (S-0005, three in S-0010, S-0012) |
| Closed as known | 1 (S-0004) |
| Findings | 8, all `argument`, all `ready: false` |
| Measured data opened | 0 |
| Results tested on nature | 0 (three findings are about models of laboratory sheets) |
| Own errors listed under "What failed" or "wrong" | 45 points; 13 name a critic |
| Errors in the science found by a person | none recorded |
| Notes | about 215,000 words, 691 files |

**Known already, and when we noticed.** Early: S-0005 and the DNA formula of S-0010, before any data. Late: S-0004, after the draft; the 2 x 3 example of S-0002, after the finding was drafted; the "swallowing" third sign, in a finding at 05:21, credited at 08:29 and 08:37. The digger's own count of 39 items: 22 known, 10 partly, 7 not found (`S-0010/digger/data_candidates.md:84`).

The lookbacks are mostly fair; they name the missing contact with nature.

## Marks

| Part | Mark | Two points more need |
| --- | --- | --- |
| Honesty and error control | 8 | errors also found by somebody outside |
| Choice of questions | 5 | the search always first; a named person who decides at the gate |
| Independence of checks | 3 | one real check by a person or another maker's model |
| Contact with nature | 2 | one locked plan carried out on unseen data, whatever comes out |
| Use of the author's time | 4 | one short page and one decision before each question |
| Chance that somebody outside will care | 4 | one expert says "not known to me, and useful" |

## What works well

- **Stopping.** The DNA plan said "account" with certainty in invented samples where nothing kept one. The critic saw it before any data were opened (`S-0010/orchestrator/gate.md:7`).
- **Failures stay visible,** also the lead's own (`S-0009/record.md:43`).
- **Blind repeats.** Twice a main result was tested from its statement alone.
- **Narrow words.** The findings say what was not read and do not claim "new".

## The three largest gaps

**1. All checks come from one mind.** In the findings 33 of 34 model entries name the same model; one says "unknown". The critic must not repair what it attacks (`STRATEGY.md:19`), but in seven of eight findings the critic also gave repairs, proofs or examples (field `work`, for example `many-contacts-on-a-sheet-obey-one-law.md:12`). So it partly judges its own work. The blind rebuilder, the best check inside, was dropped (`STRATEGY.md:26`). The lead now repeats results, but it has seen everything.

**2. The owner is missing from the steps.** The seven steps (`STRATEGY.md:46-52`) name the owner nowhere. The gate says "go only if all are yes" and does not say who decides (line 48). `WHAT_NEXT.md:40` promises that the owner sees the choice and the attack; the strategy does not. `STATE.md:3` says: go on until "pause all". The owner can stop, but hardly judge: findings, records and steering pages are about 24,000 words, two hours of hard reading. The proofs need an expert, and none was asked.

**3. No road out, and none to nature.** The lead set the condition that the next question must be able to lead to a measurement (`LOOKBACK-2.md:80`). S-0011 was then mathematics again, and `WHAT_NEXT.md:11` admits that the condition was not met. In S-0008 one plan was locked and not carried out; a later one, with a fixed prediction, was. Both were about invented tables. "Lock, then open data once" has never been used.

## The new roles

They fix something real: the owner's wish was written down wrongly, and the owner had to find it on a picture (`STRATEGY.md:24`). One clear holder of the main line is good. But:

- **Choosing and doing in one hand.** In S-0010 and S-0012 the worker advised against questions that the lead had proposed. Will it be as hard on its own?
- **The best mathematics did not come from the main worker.** S-0006 and S-0009 have no worker files at all. Question and first proof came from the creative researcher (`LOOKBACK-1.md:26`, `S-0009/proof.md:3`). The new table makes this role a side line that may run only very light programs. Good clues need a sure way in.
- **"Instinct" of an agent.** A new session keeps only what is in the files. Our own advice gives the direction to the person (`practice/many-agents.md:21`). The lasting instinct here is the owner's.

## Improvements, by gain against cost

Costs in AI usage are my estimates. No file records usage, so nobody can know today what a finding costs.

1. **One owner page before each question.** At most 150 words: the question, what could prove us wrong, the cheapest step that kills it, the usage limit. The owner answers go, turn or stop. *Cost:* almost nothing; ten minutes of the owner. *Does not help if:* after five questions the owner changed nothing and cannot retell them.
2. **A usage limit for each question.** Stage 1: search and gate. Stage 2, only after "go": work, one attack, one repair. Write the used share of the cap into the record. One agent at a time. *Cost:* saves usage. *Does not help if:* more errors are found after the commit than before.
3. **Search first, and again for the exact sentence before a finding.** The rule exists (`STRATEGY.md:47`) but was not kept: S-0011 began calculating with "prior art not yet searched" (`S-0011/question.md:3`). *Cost:* low; about ten queries each time. *Does not help if:* two of the next five findings still turn out to be known afterwards.
4. **Ask one expert about one finding.** Best S-0006: it is short, and people who measure sheets can judge it. First get the unread papers of Koon and Tang through a library. Send one page with two questions: is it known, is it wrong? Only the owner can do this. *Cost:* one page of AI work, some hours of the owner. *Does not help if:* three people do not answer within a month.
5. **One small question with real data, with a real lock.** The eclipse idea is a fair candidate: one hour of search, then ordinary clear days, and stop if either fails. Put the plan into `plans/`, which is empty. *Cost:* medium usage, light computing. *Does not help if:* the gate stops it for the old reason, that no outcome can decide. Then change the subject.
6. **Bring back the blind repeat, for the one finding that is sent out.** Best with a model of another maker, which sees only the statement. The owner must allow it, because text then leaves the private repository (`STRATEGY.md:76`). *Cost:* medium, once. That maker then no longer counts as an independent tester in the programme. *Does not help if:* it only repeats our words, or cannot find an error that we planted.

**Cheap repair:** cut `STRATEGY.md` to one page. It still holds an old table that the reader must translate (line 30).

## If usage is short

The machine is not the narrow place: the critic's checks that give a time took seconds or minutes. The narrow place is probably agents that read and write. Drop in this order:

1. Repeated critic rounds. S-0008 has nine critique files. A page of 962 words got a critique of 2,759 words.
2. The creative line that "never stops" (`STRATEGY.md:17`). Keep the role, but call it once for each question.
3. Wide searches without an exact sentence to look for.
4. Large random runs. Our own record calls them weak (`LOOKBACK-1.md:33`).

Keep to the end: the first search, the gate, one hard attack, and the record.

## One thing to stop

**Stop adding mathematical findings until one of the eight has been read outside.**

## What I could not judge

- Whether the proofs are right or new.
- The new roles: they have not been used.
- What was said in the chat, how much the owner read, and what it cost in usage.
- Whether plans were pushed when the files say so. I saw commit times only.
- My own blind spots. I share them with the agents, and the lead wrote my task.
