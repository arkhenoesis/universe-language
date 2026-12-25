# Ideas of the creative researcher, S-0001

25 December 2026. Best first. "Rest" means Q(v) = max(0, 2 max(v) - sum(v)). S is sum(v).
Small checks are in `scripts/` (own code, one core). They support the short proofs. They do not replace them. All searches were short: "not found" means two or three web searches, no more. Nobody has attacked these ideas yet.

## 1. How many signs can a lasting difference have? (favourite)

**Question.** If kinds cancel in pairs, which patterns of "who cancels whom" allow a difference that lasts?

**What is proved.** Draw a graph: dots are kinds, a line joins two kinds that cancel (A + B -> nothing). Take one connected piece.
- An additive charge kept by every cancellation must obey q(A) + q(B) = 0 on each line. If the graph has no odd ring, the kinds fall into two camps, and the charge is an ordinary whole number with two signs. If it has an odd ring, then 2q = 0. Only even or odd is left.
- Three signs that all cancel form the smallest odd ring. So pleccative signs carry no lasting amount, for any n >= 3.
- If each cancellation can also run backwards, equal signs then cancel too: 2A -> 2A + B + C -> nothing. "Equal signs add" is not protected.
- In a warm reversible world with an odd ring, equilibrium makes all kinds equally common. An excess dies out. With two camps it stays.

**Checked.** Charge rule on all 771 connected labelled graphs with 2 to 5 dots: no exception. Reversible example: the excess stays 0.80 with two signs and goes to 0 with three. A world that keeps only the rest and gets fair random signs: after 250, 1000, 4000 steps the mean rest is 12, 25, 51 for two signs, and 1.3, 1.3, 1.3 for three. Two signs are exactly the border case.

**Rival.** (a) "Signs are free, nature merely chose two." (b) A third sign can last if three cancel **together** (r + g + b -> nothing, as with colour). That is true: the rest is then v - min(v), it is associative, but it can hold several kinds at once. So the sharp form is a choice: many kinds, a rest of one single kind, freedom of order. At most two of the three.

**Size.** Matter around us is a rest that has lasted 1.4e10 years. Published limits on proton decay are near 1e34 years (from memory, to be checked). No new data are needed.

**Surprise.** Two signs would not be put in. They would follow from "things cancel in pairs" and "some difference lasts".

**Against.** The algebra is easy and its parts are known. The rank rule for graphs is textbook. In queues, Mairesse and Moyal (arXiv:1404.6677) prove the twin sentence: a matching system can be stable only if its graph is not bipartite. Physicists know that q > 2 species have no such conservation law (cond-mat/0209471). We found nobody who joins these into "why two signs". And "a difference lasts" is an assumption.

**If no.** A lasting amount with an odd ring would show that some charge in nature is not additive. That would be a bigger find.

## 2. Is the rest the least size of an unseen partner?

**Question.** Does Q have an exact meaning in quantum theory, with a hidden crowd that is entanglement?

**What is proved.** For part i let v_i = 1 - (largest eigenvalue of its state): how far the part is from one definite state. Let g be the same number for the whole. Then **g >= Q(v)**.
Proof sketch: take the top state of the whole, with weight 1-g. Project the other parts on their own top states. What is left of part 1 is one definite state phi. Weight outside phi is at most (sum of the other v_j) + g. But it is at least v_1.
For qubits the bound is reached: Higuchi, Sudbery and Szulc (quant-ph/0209085) show that a pure state exists exactly if no v_i exceeds the sum of the others. Add one partner qubit with v = Q and it fits.
So: Q = 0 with v = 0 is a true nothing. Q = 0 with v > 0 can be a pure, entangled whole. Q > 0 proves a partner outside. In a classical world the bound is max(v) instead: uncertainty never cancels.

**Checked.** 20000 invented mixed states of parts with 2, 2 and 3 levels: 2242 had Q > 0, no violation, smallest margin zero to rounding.

**Rival.** Entropy says the same with an older tool: S(whole) >= S_1 - (S_2 + ... + S_n), from Araki-Lieb. If entropy always tells more, Q is only a translation.

**Data.** Zenodo record 2527010 (ten trapped ions, arXiv:1806.05747) is listed as open data for the figures. The search page showed it; our script got no access (403), so the content is unchecked.

**Surprise.** Joining two parts is then many-valued: v_12 lies between |v_1 - v_2| and v_1 + v_2. This is Viro's triangle addition (arXiv:1006.3034), which **is** associative. The lost associativity comes back if one keeps the whole range.

**Against.** It is a short step from a theorem of 2003. "Entanglement polytopes" (arXiv:1208.0365) treat noise with a given purity. And the bound is blind when many parts are equally noisy, the usual case in a laboratory.

**If no.** (If the bound is already known.) The zip's hidden crowd still gets a known physical home, and we stop calling it new.

## 3. When does the order matter, and by how much?

**Question.** If a world keeps only the rest after each meeting, which ends are possible for the same crowd?

**What is claimed.** For whole-number crowds the possible ends with label i are the sizes m > 0 with the parity of S, from max(0, 2v_i - S) up to v_i - L_i. Here L_i is the least rest the others can leave among themselves: Q(others), or 1 if that is 0 and their sum is odd. Zero is possible exactly if S is even and Q(v) = 0. So the spread is made by the pairs that the **others** can form. With two signs the others are of one kind, and there is no spread.
If one kind has a strict majority, every order gives its label.

**Checked.** 378 crowds with 2 to 4 kinds and S up to 9, all orders and groupings: no exception. General proof still to be written. It should follow from pairing unequal units.

**Rival.** This is the majority vote method of Boyer and Moore (1981): keep one name and one counter. It says "the majority always wins" and already pairs unequal items. If their pairing gives the spread in one line, the result is theirs.

**Surprise.** Without a majority, luck rules. For votes (12, 9, 9), a random order names the largest in 26 percent of cases, a smaller one in 16 percent, and nobody in 58 percent (exact count).

**Against.** Elementary. A 2026 paper on three signs (arXiv:2602.21207) already gives the defect 2 min(a, b) for three terms. The digger should read it first: it is very close to the zip.

**If no.** A crowd that breaks the formula would show an order effect that pairs do not explain.

## 4. Four things pair in three ways: is a star tree a loud or a silent zero?

**Question.** Where a family tree of four species looks like a star, do the genes say nothing, or do they shout three different things in balance?

**What is measured.** Four species have three possible trees. The space of these trees is three half-lines joined at a point (Billera, Holmes, Vogtmann). So the third sign is forced here. For each group of four: shares (a, b, c) of the three trees, counted only for genes with a clear inner branch, and the share of genes without one.

**Rivals.** Loud zero: three splits almost at once, with clear genes near 1/3 each. Silent zero: genes too short to tell. Third: gene flow, with b and c unequal.

**Size.** In the standard model a = 1 - (2/3)e^(-t), b = c = (1/3)e^(-t). A mean that needs a > 1/2 sticks at the star for all t < ln(4/3) = 0.288 (if all inner branches count alike), although the tree is real. At t = 0.1 the gap a - b is 0.095, against about 0.026 error with 1000 free genes: 3 to 4 errors.

**Data.** Avian Phylogenomics Project, doi 10.5524/101041 at GigaDB. The page answers. Files not opened.

**Surprise.** Many published star points inside the sticky zone that plain counting resolves.

**Against.** Counting quartets is standard. Sayyari and Mirarab (arXiv:1708.08916) test exactly 1/3, 1/3, 1/3. Stickiness of tree means is known (arXiv:2407.03977). Here the vector of counts beats the rest, so the third sign is real but its arithmetic is the worse tool. Errors in gene trees can imitate a loud zero.

**If no.** The rest is a bad summary even where three signs are natural.

## 5. A zero with a shape: why does the third kind matter for CP violation?

**Question.** What can be hidden in a zero made of n arrows with known lengths and unknown directions?

**What is proved.** Q(v) is the shortest sum that arrows of lengths v can have. If Q = 0, they can close to a polygon. Two arrows: flat, nothing hidden. Three: a triangle, fixed up to its mirror image. Four or more in a plane: n - 3 free numbers stay hidden. So three is the only number where lengths alone fix a shape that is not flat.

**Link.** For quarks, three products of mixing numbers add to zero. The area of the triangle measures the difference between matter and antimatter (CP violation). Two families give none (Kobayashi and Maskawa). Lengths alone give its size but not its sign.

**Rival.** Ordinary complex numbers say all this without any third sign.

**Data.** Particle Data Group review of the CKM matrix, 2024 (reachable, not opened).

**Surprise.** One cone, "no v_i above the sum of the others", rules polygons, pure qubit states and pleccative zeros.

**Against.** Known physics. A size from lengths alone was already reported (a 2003 conference paper by Schubert, seen only in a search summary). Our gain would be a good explanation, not a result.

**If no.** Nothing breaks. Use it as a teaching picture.

## 6. Who survives when all kinds fight at once?

**Question.** Is the pleccative rest what a real mixed crowd leaves behind?

**What is proved.** With equal rates, dv_i/dt = -v_i (S - v_i). The product of (v_1 - v_j) over all j, divided by v_1^(n-2), never changes. So the largest kind ends with **v_1 (1 - v_2/v_1)(1 - v_3/v_1)...** This is more than Q as soon as two others exist, and it does not depend on order. A balanced crowd without a majority still leaves a winner.

**Checked.** Numerical runs agree to about 9 digits for n = 2 and 3 and 5 for n = 4. For n = 6 the run was stopped too early to agree (3.6e-4 against 2.7e-4).

**Rival.** Slow mixing: with diffusion in one dimension the kinds separate.

**Against.** **Already known**: the same product stands in Hilhorst and others (cond-mat/0403246), and Ben-Avraham and Redner solved n = 3 in 1986. We know no clean experiment with three such kinds. By idea 1 this is expected: it needs a world that does not run backwards.

**Use.** A strong rival rule for every test of Q: exact, free of order, no hidden vector needed.

**If no.** If a real crowd leaves Q and not the product, the meetings are not random.

## 7. Does a living chooser keep the crowd or only the rest?

**Question.** Three equally strong options and three equally weak ones leave the same rest, zero. Does a chooser treat them alike?

**What is measured.** Time to choose between three equal options, strong against weak.

**Rival.** A keeper of the rest only: no difference. A keeper of separate counts: strong is faster.

**Data.** osf.io/8jumk (Marshall, Reina, Hay, Dussutour and Pirrone 2021), public. It lists human data and a small slime mould file. Not opened.

**Surprise.** A slime mould that hears the loud zero.

**Against.** The human answer is published: strong is faster. So "rest only" already fails for people. Only the slime mould and effects of order would be new, and we found no data on order.

**If no.** A chooser with equal times could really be a rest-only machine.

## Tried and dropped

"Distance from a product state is a metric on the ways to cut a world in two." With 1 - (largest eigenvalue) this is **false**: a search with four qubits found cuts with 0.254 and 0.249 whose combined cut has 0.667. With entropy it holds (weak monotonicity), and it is known. It may still help the theme of space from links.

## Favourite: idea 1

1. It turns the subject round. It does not ask what a third sign could do, but why nature shows two where amounts last.
2. The third sign does real work: it is the smallest odd ring, and that alone destroys the lasting difference.
3. It has a clear rival that wins in its own field: three that cancel together, as with colour.
4. The proof is short, so critics can break it quickly. The open part is the exact choice "many kinds, single-kind rest, free order: at most two", and whether queues, charges and noise are one theorem.
5. Idea 2 is second. It gives the hidden crowd a physical meaning, but it is closer to known theorems.
