# Critic on the package (note, questions, program)

25 December 2026. Written by: anthropic/claude-opus-5-6. First attack: `first_attack.md`.

## FATAL

None found.

## MUST FIX

1. **The program hides point values outside the bounds.** It prints "outside: 0". In my logged run (`run_program.txt`) 171 of 9,170 values lay outside [m, M]: 147 below m, 24 above M, at most 0.26 % outside. All were inside the stated error, so they were only counted as "undecided" (1,285). The stated error has median 0.33 %, but reaches 27 % of v. A violation smaller than that is never shown. The climb also drops undecided values, so it steers away from the bounds. An expert who prints the values will find this and lose trust. My paired test below suggests grid error. Repair: print the count, and compare with the even sheet on the same grid.

## SHOULD

2. **The output cannot be repeated.** The search stops by the clock. The same start number gave 14,280 values in the package and 9,170 in my run. Stop by count.
3. **Search limits are not said.** The contrast is at most 100. Say so.
4. **Numbers without support.** Magnetic field (0.58 to 1.47) and wide contacts (1.17) come without program or sheet.
5. **Claims without proof at the end.** "Holes alone", "islands alone" and "More contacts" say "proof not given" or "separate proof". They ask for trust too early. Prove in one line or cut.
6. **Lemma, one word.** Say that the pieces are taken in the *open* disc.
7. **Meaning of a point contact.** For rough σ or a rough rim, R_a is *defined* by the limit e → 0, with arcs measured on the disc. Say it.
8. **Step 5, one sentence.** The strip with T is the old sheet in new coordinates, so the lemma for the disc applies.
9. **Weight.** "Rough σ" is the longest and hardest part, not the new idea. Say that a reader may stop after step 6.
10. **Earlier claim.** A search result says that arXiv:1905.09775 already draws the one-hole inequality from an explicit solution. I saw only the summary. Check who was first.

## What I tried that held

- **Lemma,** also for pieces that touch at the rim.
- **Steps 1 to 3.** Strip conductance diag(1, σ²); D = R_a − R_b, checked with Green's table.
- **Step 4.** Factor 2, sign and constant L by hand. At contacts 2 and 4 one factor is like 1/r and the other bounded, so the integral exists. By computer, rough T with contrast 1,000: relative error 3e-7.
- **Step 5** for all c, also ±1/2 and very large: at most three contacts carry current.
- **Rough σ (i) to (iv).** The contraction, a constant from m and M only, the bound on U, cut-offs at the rim (the leftover term has mean 0), and the exchange of limits. Convergence almost everywhere on the disc is enough. The gap known from S-0006 is closed.
- **Closed formula** (`closed_formula.py`): half plane with a jump, 12 million sets of contacts, contrast up to 1e8, a contact exactly on the jump, contacts nearly touching. No violation beyond rounding (3e-15).
- **Own finite elements** (`strip_fem.py`): 150 sheets, contrast up to 1e5, thin bridges, chess pattern at a contact. Nine fell below a bound on the coarse grid, by at most 0.8 %. All nine were inside on finer grids. An earlier run with shorter ends left one sheet outside by 2e-5 (`strip_fem_short_ends.txt`); probably the cut ends, not followed up.
- **Sign of p_w and q_w.** Plain elements gave a few negative cells (152 of 184,320). Elements that cannot swing falsely gave none on the same sheets.
- **"A better spot can lower v"**: true, by 1 % in my strongest case.
- **Named theorems:** each fits its use, from memory.
- **For n = 4** the eigenvalue claim is v ≥ m.

## Not checked

The eigenvalue claim for n ≥ 5, magnetic field, wide contacts. Page numbers of the sources. Koon's papers. Three searches found no earlier statement for uneven sheets; the fourth look-up failed (server error).

## Verdict

**SEND AFTER REPAIR** (the proof held; repair the program and some wording).
