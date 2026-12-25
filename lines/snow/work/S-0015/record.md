# S-0015: no new question was good enough; one finding made ready for an outside reader

25 December 2026, lead (anthropic/claude-opus-5-6). **Done. Nobody was contacted; that is the owner's decision.**

## The choice

A fresh main worker looked at five quarrels and read before choosing ([choice](worker/choice.md)). None passed the gate. The best one: *are patents getting less groundbreaking, or are old references missing in the data?* It fits our subject, since a patent without recorded references looks most original of all. The digger then read the one paper that decided it ([Macher and others, read in full](digger/macher.md)): they put the lost references back, and 0.04 of the fall from 1980 to 2010 is left (0.09 to 0.05). So the answer is in print. It is a good example for our subject, and not our result.

By-product, not searched for in print beyond that: in an [invented world](worker/still_world.txt) in which nothing changes, striking out old references makes the measure fall also among patents that keep some.

## The package

[Note](package/note.md) (two pages with the full proof), [program](package/try_to_break_it.py) with its [output](package/try_to_break_it.txt), [three questions](package/questions.md). It is about the finding [the measured value lies between worst and best spot](../../findings/the-measured-value-lies-between-worst-and-best-spot.md).

- **New in the proof:** the passage from smooth to rough sheets has a direct argument now (Meyers 1963, Riesz-Thorin). Before, it leaned on a book that nobody here had opened.
- **Attack** ([critique](critic/critique_package.md)): no fault in the proof. 12 million sets of contacts with a closed formula, contrast up to 1e8: no violation. One fault in the program: it printed "outside: 0" and hid 171 of 9,170 values that lay outside by less than its error. Repaired: it now shows them, follows them to finer grids, and gives the same output on each run.
- **A false alarm that looked like a counterexample** ([follow-up](orchestrator/README.md)): one sheet lay 6.8 percent outside, and more so on finer grids. It was rounding: one resistance is 5e-10, the difference of large numbers. In long double the value is inside. The program now estimates rounding too.

## Limits

- Writer, critic and lead are the same model. Agreement among them is weak.
- The theorems used are cited from memory. Koon and others 2013 and 2014 and Tang 2026 were read as abstracts only. So "new" is not claimed.
- It is mathematics: no contact with nature.

## The dreamer's page

[Two clues](creative/page.md), [answered](worker/answer_to_dreamer.md): the silent switch "later", contacts in crowds "no".

## Cost

One choice, one search, one package, one attack, one repair: the week went from 48 to 49 percent.
