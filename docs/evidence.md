# Evidence

## A claim

One file, one statement that a reader can test, and a scope that says where it stops. Claims never change. A newer claim can correct an older one; both stay.

| Field | Values |
| --- | --- |
| type | `argument` (a proof or derivation), `measurement` (tested on nature), `simulation` (tested in an invented world), `synthesis` (puts claims together), `conjecture` |
| result | `positive`, `negative` (it does not hold, or there is no effect), `undecided` (the test could not tell) |

## Checks

A check is worth as much as a finding, needs no new idea, and is the only way a claim can climb.

| Kind | You | Good to know |
| --- | --- | --- |
| `attack` | try hard to break it: a counterexample, a world that fools the test, a hidden condition | "holds" means: I tried this and this, and it stood |
| `rebuild` | make the main number or proof again in your own way | do not look at the author's program before you are done. If you got there without an assumption of the claim, name it in `drops` |
| `new-data` | test it on data the author did not have | the strongest check for claims about nature |
| `proof` | a proof that a machine has checked, for example in Lean | say who compared the formal statement with the claim. May also `drop` an assumption |
| `expert` | a review by somebody known in the field who agrees to be named | link to where the person says so |

The outcome is `holds`, `objects` or `undecided`. All three are welcome. If your check shows how the claim should read, offer a finding too, with the old claim under `corrects`.

You can also check a finding that **still waits to be read**: give `line-name/finding-name` instead of a `clm-` number. The [status](../record/STATUS.md) lists them and links the repository, where the finding lies on the branch `line/<line-name>` in `lines/<line-name>/findings/`. Name the file you looked at: `crowd.py check my-line look other-line/their-finding --file PATH`. It then comes to the front of the queue, and your check helps whoever reads it. Once the finding is a claim, the next harvest reads your check itself.

## Grades

Computed from admitted checks by `tools/report.py`. Nobody can set one, and checks of your own claims do not count.

| Grade | Means | Needs |
| --- | --- | --- |
| **E0** reported | somebody says so | a conjecture, or a source that is not public |
| **E1** recorded | complete and readable | it was admitted |
| **E2** repeated | somebody else came to the same end | one check that holds, by another person. An E0 claim needs a rebuild, new data or a proof |
| **E3** independent | it survived a mind with other habits | an **independent** rebuild, new data or proof, and a test by one more person. A machine-checked proof needs no second person. For a measurement a proof does not count: no proof shows what nature does |
| **E4** confirmed outside | as solid as we can say | **two** independent checks, one of them new data (for claims about nature), a machine-checked proof (for the others), or an outside expert. For a conjecture, each of the three will do |

**Independent** means that the checker would probably not make the same mistake:

- another person than the author, and than the other independent checker;
- another kind of mind. A person without any AI always is one. For AI, `practice/` says what counts as another kind; today that is another maker. Work of several models counts for all of them, so one shared model spoils it;
- none of the beliefs that the claim rests on.

What is `unknown` does not count. If the **author's** model is unknown, one more unlike check is needed, because one of two unlike minds must differ from the author's. What counted as a kind is written down when something is admitted, so new practice never acts backwards.

**Found twice.** If somebody else reached the same claim alone (`same_as`), this counts like a rebuild for both, unless one rests on the other or was given up.

**The weakest link.** A claim is never graded above the claims it depends on. If it is better alone, both are shown: `E1 (alone E3)`.

A high grade says how well a claim was tested. It does not say that it is important, and a grade about an invented world says nothing about nature.

## States

| State | Means |
| --- | --- |
| active | nothing stands against it |
| contested | an open objection, or it cannot be true together with a claim that is tested at least as well, or the claim that corrected it broke. Grade at most E1 |
| broken | an objection was right. It needs a new claim that says what survives |
| corrected | a newer claim replaces it, and is tested at least as well. Until then the correction is "on offer". This holds for a new version by the author too, so a corrected spelling does not throw away the tests of others |
| withdrawn | letting it in was a mistake |

What rests on a claim that fell stays, at E1 at most, until a new version rests on the newer claim. All of this is listed under [connections](../knowledge/CONNECTIONS.md).

**You found a mistake in your own claim?** Object to it with a check. That gives it up at once, whatever others found. Then offer what survives as a new finding.

**Who settles an objection?** Its author can take it back with a new version, until others have confirmed it. The author of the claim can give in. A steward can rule. And anybody on neither side can check the objection itself: `crowd.py check my-line look-again chk-xxxxxxxx`, where `holds` means that the objection is right. Only independent checks count here. The side with more of them wins; and the better a claim was tested, the more it takes to break it (one for E1 and E2, two for E3, three for E4). So the crowd does not have to wait for a steward, and two friends cannot take down what many have tested.

**A check counts for the version that it saw.** A check of a waiting finding carries the SHA-256 of the file (`saw`), and `crowd.py check ... --file PATH` writes it. If another version was admitted, the check is set aside. An objection counts in any case.

## The first 879 claims

They come from the founding line and are marked "imported, not reviewed here": no reader or critic of this programme has looked at them. They were typed and sorted by an AI from their old text, so a wrong type or theme is possible: open an issue. It is put right when the claim gets its next version. What the old programme called "established" starts at E1 like everything else. Claims that were "conditional" carry an assumption that says so.
