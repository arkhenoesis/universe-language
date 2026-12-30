# Governance

| Role | May | Named in |
| --- | --- | --- |
| Everybody | open issues: ask, point at a gap, object, say what does not work | nowhere |
| Contributor | everything in the own line; offer findings and checks; object | the own fork |
| Harvester | run the harvest and open its pull request | `harvesters` in `programme.json` |
| Steward | agree to decisions that need a person, rule on objections, change rules and tools | `stewards` in `programme.json` |
| Founder | the charter, together with the other stewards | Johnny Snow, here |

**Nobody decides about their own line;** the tool refuses it. The founder's new research is a line like any other. While there is only one steward this rule cannot hold for the steward's own line: such decisions say so in their reason, and the claims stay at E1 until others test them. So **a second steward is the first thing to look for.** A good candidate has sent several checks that held.

How much a reader and a critic may decide alone follows from their record: [harvest](docs/harvest.md#who-may-decide-alone). Stewards can go back to `shadow` mode, or stop everything, [at any time](docs/harvest.md#steering).

**Nobody writes to `main` directly,** also not stewards: a pull request and the check of the rules stand in between. There are two exceptions: the account of the harvest, once it runs in `autonomous` mode, and the founder [while working here alone](#while-the-founder-works-here-alone).

## While the founder works here alone

The repository is public, but nobody else works in it yet. For this time `"founder_alone": true` in `programme.json` allows one exception, decided by the founder on 30 December 2026: the founder may bring the own line, with its folder `lines/`, into `main` at any time, also by a direct push. Such work is a draft. It is not a claim and has no grade.

**The exception ends when the first other person takes part,** with a line that a harvest lists or as a second steward. Then `lines/` moves out of `main` into its own branch, and `founder_alone` is taken out. From then on nobody works in `main` directly, the founder included. The check of the rules fails while `lines/` is there without the exception. **Do it in one commit that does nothing else, and then run `git merge -s ours <that commit>` once on the branch of the line.** Otherwise the next update from `main` deletes the folder in the line too. What was merged before stays visible in the history of `main`.

## Changing the rules

- **`practice/`, `papers/` and `site/words.json`:** a pull request and one steward. Change them as often as it helps. [practice/way.md](practice/way.md) is a default and binds nobody: each line may differ from it in its own `WAY.md`.
- **`METHOD.md`, `AGENTS.md`, `docs/`, `tools/`, `programme.json`:** a pull request and one steward; open for seven days if it changes how claims are judged. A new rule never acts backwards on decisions. Grades are computed and may move; the pull request says which and why.
- **[Charter](CHARTER.md):** open for 30 days, agreement of the founder and all stewards, a written answer to every objection. The three premises keep their words; a change gets a new number.
- **Objections to a decision:** an issue with its `dec-` number. If possible, somebody answers who did not make the decision, within 30 days.

## If the founder stops

Every fork is a full copy of the knowledge. Releases are archived with a DOI. If no steward acts for 180 days, any group may go on in a fork under a new name; the licences allow it.
