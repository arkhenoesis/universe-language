# The rule, written before the pages were drawn

**Pool.** Core pages, not named in any page's `corrects`, not on [the list of repairs](../../S-0020/repairs.md), with at least 4 numbers in digits in title, statement and scope. The program [draw.py](draw.py) decides, not a hand.

**What is used.** Title, statement, scope of the page. Beside them only: school arithmetic, unit conversion, fixed constants (speed of light, seconds in a year and the like), textbook rules for counts (limit from 0 of n). Never the record, never a paper, never another page. If something else is needed: "not testable".

**A link** is two or more numbers of the page that are tied to each other by the words of the page: a sum, a share, a difference, "times as many", a value and its limit, a value put into a formula that stands on the page, the same number said twice (title and statement), an error and the number of errors.

**Rounding.**
- A printed number stands for all numbers that round to it: half a unit of its last digit to each side. 250 may be rounded to tens or to ones: take the wider reading.
- With "about", "some", "nearly", "roughly": one full unit of the last digit or 10 percent, whichever is wider.
- A limit ("at most", "below") may also be rounded away from the value, one unit of the last digit.
- A whole count (5 of 12) is exact.

**Verdict for a link.** Calculate the interval that the other numbers allow. It meets the printed interval: **fits**. It does not: **does not fit**. If the words allow two readings and one fits: **fits in one reading**, and both are written down. This does not count as a fault.

**Sharp or blunt.** Double the tested number and halve it. If both would be noticed the link is **sharp**, else **blunt**. Only sharp links count as tested. So "it fits" always means: a factor of two would have been seen.

**Page.** "Does not fit" if one link does not fit. "Fits" if at least one sharp link and none that does not fit. Else "not testable".

**Is the rule good enough? Fixed now, for the five trial pages:** go on if at least 3 of 5 pages have a sharp link. Fewer: the direction is dropped or the pool is changed, and this is said.
