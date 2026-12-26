# S-0062, attack on the conclusion

26 December 2026, critic (anthropic/claude-opus-5-6). Own [reader](concl_read.py). Outputs: [main](concl.txt), [single stars](concl_odd.txt), [more plants](concl_more.txt), [halves](concl_half.txt). All splits are looks.

**Holds with changes.** M and its word stand.

## 1. The plan

Kept (file times: lock 11:00, first test file 11:03, result 11:26). My reader gives the same 37 stars and M. The word is the first that fits.

## 2. Is M blind? No, but it shrinks a loss

Borders found anew after planting.

| Planted in all stars | M (99 percent) | Word |
| --- | --- | --- |
| last 2 lose 0.1 | +0.044 (-0.028 to +0.116) | **cannot tell** |
| last 2 lose 0.2 (raw records: the same) | +0.112 (+0.039 to +0.185) | found |
| first 2 gain 0.1 | +0.076 (+0.012 to +0.139) | found |
| fade over 5 pulses, 0.20 down to 0.04 | +0.096 (+0.024 to +0.168) | found |
| last 2 divided by 2.8, early half of the window only | +0.280 (+0.207 to +0.354) | found |

- Dimmed pulses under 0.2 count as silence.
- The last row in a quarter of the stars: found in 2 of 40 trials; in half: 38 of 40.

## 3. Number of stars

Truly silent among usable: 26 of 55, 37 of 80, 53 of 108, always about half. So the number hangs mostly on how many stars are usable (noise, window). The word does not:

| Window border, share of the peak | Stars | M |
| --- | --- | --- |
| 2 percent | 37 | +0.005 |
| 5 (lock) | 37 | -0.005 |
| 10 | 40 | -0.008 |
| 20 | 45 | +0.002 |

## 4. Stars that only grow weak

43 stars: +0.063 (95 percent: +0.009 to +0.117; 99: -0.009 to +0.135). Next pulse alone: +0.112, p 0.005. Against silent stars: p 0.06. One of many looks. **May be said:** "a small brightening after is possible there; we cannot tell".

## 5. Own arrows

Swap test, 200,000 draws, all 80 usable stars:

| Star | A | p | p times 80 |
| --- | --- | --- | --- |
| J1741-0840 | -0.36 | 0.000015 | 0.001 |
| J1646-6831 | -0.33 | 0.000025 | 0.002 |
| J0758-1528, J1903+0135, J1001-5559 | +0.20, +0.78, -0.25 | 0.0025, 0.006, 0.014 | 0.2, 0.5, 1: may be chance |

- **No fault found in the two.** Four windows, both halves of the window, all quarters of the record: always below 0. Quiet part clean.
- **New look: the halves of the record agree.** A in the first against the second half, 37 stars: rank correlation +0.58 (p 0.0002), 29 with the same sign; without the two +0.51 (p 0.002). Quiet part: -0.06. Odd against even bursts: +0.50, but only +0.19 (p 0.1) in all usable stars.
- The locked word "own" did not fit (p 0.053): a hint only.

**Sentence:** "Two of 80 usable stars, J1646-6831 and J1741-0840, are weaker after a silence than before it, more than chance allows even after counting all 80; one record each."

**In print:** J1741-0840 has two papers of its own (arXiv 1710.09548, 2409.20128); searched by word, no comparison of brightness. J1646-6831: only a mention in a table.

## 6. Other measures

One pulse +0.033, three -0.026, logarithm of the ratio -0.011, early half -0.010, late half +0.005: none is clear. Pulses 2 and 3 only: -0.055 (p 0.02), reverse.

## 7. Sentences

| Sentence | Judgement |
| --- | --- |
| "Played forward or backward, these silences look the same on average" | too strong: only brightness of two pulses was compared. Say "On average the two pulses before and after a silence are equally bright" |
| "Striking single stars are not the rule among these stars" | true, but add: **the 41 stars with something in print were left out**, and one star in four could still do it |
| "A common arrow below about 0.07 can still hide" | too weak: say "a dimming of the last two pulses by about 0.1 can still hide" |
| "The stars differ more than their errors allow" | true; add the halves, as a look |

## 8. Done before?

Five searches, other words: single stars only, no count over many.

## 9. Proposed finding: worth it, as a modest "no"

**Title:** In 37 slow pulsars, pulses before and after silences are equally bright on average, to within 8 percent

**Statement:** In 37 bright, slow pulsars that fall truly silent, the first two pulses after a silence minus the last two before it average -0.005 of the star's mean pulse (99 percent interval -0.072 to +0.061); 18 of 37 stars are above 0. Fading before and a bright return, printed for single stars, is not the rule here: planted at about printed size in half of the stars, it was found in 38 of 40 trials.

**Limits:** Stars with such behaviour in print were left out. About 1,000 pulses each, one radio band, southern sky. A dimming of the last two pulses by 0.1 can hide, and so can a strong arrow in one star of four. Single stars may differ: two do, in one record each.

**Readers:** people who study why pulsars fall silent; people who model their emission.

## Not checked

Interference by eye; push time; the two papers in full; other records.
