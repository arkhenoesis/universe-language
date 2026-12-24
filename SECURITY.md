# Security

Lines are written by strangers, and machines read them. We expect attacks.

**One rule above all: whoever reads strangers' text must not, at the same time, be able to write, send, or see secrets.** This holds for any model, however clever, and for scripts.

| Danger | What stands against it |
| --- | --- |
| Code in a line runs on our machine | the harvest reads files as data from a bare git store. It never checks out, imports or runs them. `rerun` uses a container without network, rights, or a view of our files |
| Text gives orders to a reader | its answer is only a proposal. Approval is never part of the answer; it is given by a steward on the command line. Fixed rules test every answer |
| Files that programs or agents load by themselves | refused by name; everything fetched gets the ending `.txt` |
| Orders hidden in an issue | read under the same wall and by the same powerless reader as a line. The reply under it is written by a program with fixed words. That program sees only what is on `main` |
| Somebody rewrites a claim or a decision | the check of pull requests refuses any change of what was admitted, also from stewards. To take out something for legal reasons, a steward has to pass the ruleset openly |
| Signs that nobody can see | refused, also when written as an escape |
| Text that breaks or dresses up our pages | taken over as plain text: no HTML, links, pictures or @names |
| Huge or tricky repositories | limits on size, time and number of files; no links, no submodules; only named hosts over https. A fault in one line never stops the others |
| Somebody takes a name, or copies a finding | a name belongs to whoever was seen first; copies raise a warning |
| A pull request changes the rules it is tested by | the rules come from the main branch, without secrets. The workflow file itself could be changed in a pull request, so everything needs the agreement of a steward. This works only while "Require review from Code Owners" is switched on for `main` |
| One person with many accounts | E3 needs several persons, and accounts can lie. As long as `strong_check` stands in `always_ask_a_steward`, a steward sees what lifts a claim to the top. There is no complete answer to this |
| An account is deleted and its name taken by somebody else | stewards set the line to `resting` when they learn of it |

No automation here uses a secret. Keep it like this. If a bot is added later, it may open pull requests and nothing else.

Report a weakness in private: "Report a vulnerability" on the Security page of the repository.
