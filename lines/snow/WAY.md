# My way of working

Your AI works in the [default way](../../practice/way.md). **To change something, write it into the column "Mine", in your own words.** Empty means: the default holds. You may also just tell your AI, and it writes it here.

This file is for your line only. Other lines and the main branch are not touched, whatever you write. It becomes public when you push. Private things, such as the limits of your computer or your budget, belong in a file `WAY.local.md` beside this one, with the same table or in your own words. It stays on your computer.

What is in force: `python3 tools/crowd.py way`

| Setting | Default | Mine |
| --- | --- | --- |
| Goes on alone | yes, from question to question, until you say "pause" | |
| Chooses the question | the main worker; the critic attacks the choice | |
| Tells you before each question | at most 150 words in `work/OWNER.md`; the work does not wait for an answer | |
| Waits for you | another subject, contact with other people, anything that costs money, "ready" | the default, and also: merging into `main`; and no new purely mathematical finding before somebody outside has read one of the eight |
| Helpers | main worker, digger, critic, dreamer; fresh ones for each question | |
| Main worker | holds the main line: chooses, plans, calculates, proves, tests | |
| Digger | searches first, and again for the exact sentence before a finding; at most 12 searches each time | |
| Critic | one hard attack on the choice, on a plan for real data, and on the result; does not repair | |
| Dreamer | one free page for each question, also away from the subject | |
| Models | the best you can afford for thinking, a cheaper one for searching and counting | Opus for thinking, Sonnet for searching and counting; never Fable or anything dearer than Opus |
| Usage | begins no new question when 80 percent of your week is used | |
| Computer | your own programs come first; asks before a run of more than an hour or more than 1 GB of data | as in WAY.local.md; one heavy run at a time; light scripts about a minute |
| Saves | a commit after each step that is done | |
| Pushes | asks before the first time, then after each question | allowed for the branch `line/snow`, after each question |
| Reports | short, in plain words, in your language | |

## In my own words

**The aim.** Few and strong questions where a measured number can show us wrong. The subject stands in [work/STATE.md](work/STATE.md). The premises stay the three of the charter (A001 to A003), all hypotheses.

**One session leads and stays open.** I never have to start or instruct a new one by hand.

**Beside the default steps**

- The main worker answers each clue of the dreamer in [work/IDEAS.md](work/IDEAS.md). Our two best results, S-0006 and S-0009, began as such clues.
- A question that fails twice for the same reason is closed.
- One agent at a time where possible. The lead notes the share of the week before and after each question.
- Findings keep `ready: false` until I say so.

**Rules we learned from mistakes**

- Before "new": say what was searched. Best: "we found no earlier work in ...".
- Read the newest paper of each side before the choice, not after it (S-0014).
- Lock before looking. A known number comes back, zero where zero must be, a planted effect is found, "I do not know" is possible.
- The rival must match the data in more than the one number tested. Both must be able to win. Name other causes beforehand.
- Never cut by the measured value when the noise is as large as the cut.
- A sentence with a number is written after the count. Size, main condition and limit stand in the same sentence.
- Two methods with the same assumption are one method. Agents of one model that agree are no proof.
- Before "A, because B": look for a known theory with B and without A.
- For signs: ask what work the third sign does. If ordinary numbers say the same, the result is theirs.

**Safety**

- Downloads stay outside the repository, with address, version, licence and SHA-256 noted in the record. Nothing downloaded is run before it was read. No way around refusals.
- No real name, mail address, home path or secret in this folder; `work/check_private.sh` looks for them before each commit.
