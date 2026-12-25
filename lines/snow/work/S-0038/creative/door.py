"""Invented pages behind a door. Seconds, one core.
A page is copied 4 times. Each copy may slip UP (says too much) or DOWN (says too little).
After each copy a reader looks and takes out some slips. How many of 65 pages end
too bold, how many too modest? Then a new reader may imagine modest pages, and a judge
who wants to see the stronger sentence in the record clears most of those.
The rate of slips up is set so that about 13 of 65 pages end too bold, as in S-0020."""
import random, pathlib, re
random.seed(38)
PAGES, COPIES, UP, RUNS = 65, 4, 0.235, 2000

def world(down, see_down, imagined=0.0, judge=0.8):
    bold = []; modest = []
    for _ in range(RUNS):
        b = m = 0
        for _ in range(PAGES):
            u = d = 0
            for _ in range(COPIES):
                u += random.random() < UP
                d += random.random() < down
                u -= sum(random.random() < 0.5 for _ in range(u))
                d -= sum(random.random() < see_down for _ in range(d))
            b += u > 0
            m += d > 0 or (random.random() < imagined and random.random() > judge)
        bold.append(b); modest.append(m)
    bold.sort(); modest.sort()
    q = lambda x: f"{x[RUNS//2]:3d} ({x[RUNS//20]}-{x[-RUNS//20]})"
    t = sum(x >= 13 for x in modest)/RUNS; f = sum(x <= 6 for x in modest)/RUNS
    return f"bold {q(bold):13s} modest {q(modest):13s} true {t:.2f} not {f:.2f} undecided {1-t-f:.2f}"

print("middle of 2000 runs (nine tenths of the runs); true: 13 or more modest, not: 6 or fewer")
for name, a in [
    ("door sees one side, slips even       ", (UP, 0.0)),
    ("door sees both sides, slips even     ", (UP, 0.5)),
    ("one side, slips down 10 times rarer  ", (UP/10, 0.0)),
    ("one side, slips down 30 times rarer  ", (UP/30, 0.0)),
    ("no modest page, 1 in 5 imagined, judge", (0.0, 0.0, 0.2, 0.8)),
    ("no modest page, 1 in 5 imagined, none ", (0.0, 0.0, 0.2, 0.0)),
]:
    print(name, world(*a))

# our own list: rows, and the two whose text says the page could say MORE (read by hand)
t = (pathlib.Path(__file__).parents[2]/"S-0020"/"repairs.md").read_text()
rows = re.findall(r"^\| (clm-\w+)", t, re.M)
print("rows in repairs.md:", len(rows), "| could say more:", [r for r in rows if r in ("clm-2apu5a6m", "clm-b3jx6ymj")])
