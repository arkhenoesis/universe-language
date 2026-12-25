# Our eight findings under the eight questions

25 December 2026, critic (anthropic/claude-opus-5-6). Own cases: [own_cases.py](own_cases.py), [own_cases.txt](own_cases.txt). No finding was changed.

| Finding | Verdict | Where | Question |
| --- | --- | --- | --- |
| no-arrow (switch) | NEEDS A WORD | main | 4, 6 |
| with-odds | NEEDS A WORD | title | 6 |
| three-signs (wide open sums) | NEEDS A WORD | title; one side sentence is wrong | 6, 8 |
| sizes-with-differences | NEEDS A WORD | title | 6 |
| measured-value (van der Pauw) | HELD | one side sentence needs a word | 8 |
| many-contacts | HELD | | |
| uneven-hall | HELD | | |
| two-state-parts | HELD | | |

I call a title faulty only if a simple case makes it false as it stands.

## Each finding

**no-arrow.** The proof joins all ways of a jump into one rate; the page says "driven" means that heat flows. With two ways these differ. *Case:* one hidden state. Way A: up 1, down 1. Way B, with fuel: up 3, down 1. Chances 1/3 and 2/3, flow 1/3 around A and B, heat 0.366 per time. No memory, so no arrow. Two hidden states, products 2 and 0.75: heat 0.549, arrow 5e-15. *Repair, in the statement:* "Every jump, also a hidden one, has only one way, there and back."

**with-odds.** The statement held. The title leaves out free grouping. *Case:* equal signs add; of two different signs the larger keeps the difference. Every sum has one sure answer, never above the total, and all three signs cancel. Only grouping fails: (A1 + B1) + C1 = C1, but A1 + (B1 + C1) = A1. *Repair of the title:* "If equal signs add, grouping is free, and ...". The simple case with new kinds held; I read its proof again.

**three-signs.** The statement held; I read N3 again; the rule groups freely in 4,096 triples. The title leaves out "can cancel" and "finitely many". *Case:* plus, minus, and a C that swallows both: single answers, free grouping, three signs. *Repair:* "three or more, but finitely many, signs that can all cancel need ...". *Wrong side sentence:* "more than two kinds come only in pairs. That is for single answers". There only two kinds exist. Write: "That is for sums with several answers and exactly one opposite for each value."

**sizes-with-differences.** The first half of the statement held. The title fails by the same C, with whole sizes. "Otherwise" says too much. *Case:* sizes 2, 3, 4, ...; 3 - 2 is no size. By Neumann's fact the values are the whole numbers, each kind a step times its size; the value 1 gets no name. No number of kinds works. *Repair:* "Finitely many signs that group freely and can all cancel are exactly two, if differences of sizes are sizes; for some other sizes three or more can occur."

**measured-value.** Statement and proof speak of the same thing; the conditions stand in the statement. I went through steps 1 to 6 and found no gap. The scope says that it fails in a field "with one field direction", "in our numerical examples". A reader may think that averaging helps. Our Hall finding shows that it does not, and by hand. *Repair:* add "also after averaging over both field directions". The title does not say "point contacts"; the statement does. A remark, not a fault.

**many-contacts.** Held. Ring of five by my own code: 1.0365 for quartets, 0.9506 for all five. "Only through four or more contacts on the rim": 4,000 even sheets each with 0 to 3 rim contacts stay below the border, with 4 or 5 they lie on it. Remark: "contacts inside make the law a weaker test" means inside *instead of* on the rim. An added contact never weakens it. I read the proof but did not derive Fact A and Lemma B again.

**uneven-hall.** Held. The order of choices is right: first outline and contacts, then the sheet. The line's program gives 1.130 and 2.12 again. The "only" about averaging first fits the table (1.10 against 1.25). That five programs come from one model is said on the page.

**two-state-parts.** Held. My own linear programmes give 0.5, 0.8, 0.95, and 0.9 when the first two are both reached. No whole of 3,000 random three-bit wholes passed 1 - Q. Remark: "one purest whole" in the title means one best spectrum; the scope says that many wholes can share it.

## The questions

- **Helped most: 6.** It hit four findings. Each time the smallest case had one to three signs or states.
- **Helped: 8,** twice: one page of ours describes or limits another.
- **Helped: 4,** once: the two ways of a jump were joined before the rate came.
- **Small remark only: 1.** In no-arrow, "smallest 0.0004" and "falls like 1/s^2" are two different measures of the arrow. The page does not say so.
- **Never: 2, 3, 5, 7.** Where 3 could hit, the pages already say it.
- *Missing question:* "Is the title still true if I read only the title?"

## For the owner

Four of the eight pages stand as they are, but one of them should get a few more words at the side. The other four need a few words in the title or in the main sentence. No proof fell.

The most important one is the page on the switch. It forgets that a switch can go up by one way and come down by another. Then it can use fuel all the time, and its record still shows nothing. One sentence repairs this.

Three titles on signs leave out a condition. The text below them has it. Please let nobody outside read these four pages before the words are in. Only one AI model read all this.
