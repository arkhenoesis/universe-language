"""Invented mother cells. How do crossings in one mother cell look in its four daughters?
Model: anthropic/claude-opus-5-6. No measured data; 20.5 and 38.5 are printed averages."""
import random
random.seed(34)
PAIRS = 10

def mother(true_mean, false_pieces):
    """Return (switches summed over 4 daughters, places seen, places seen in two daughters)."""
    seen = {}
    for pair in range(PAIRS):
        n = 1 + sum(random.random() < (true_mean / PAIRS - 1) / 4 for _ in range(4))
        for _ in range(n):                      # a true crossing joins one strand of each side
            place = (pair, random.random())
            a, b = random.choice((0, 1)), random.choice((2, 3))
            seen[place] = {a, b}
    whole = int(false_pieces) + (random.random() < false_pieces % 1)
    for _ in range(whole):                      # a misread piece: two switches, one daughter
        pair, d = random.randrange(PAIRS), random.randrange(4)
        for _ in range(2):
            seen[(pair, random.random())] = {d}
    total = sum(len(s) for s in seen.values())
    return total, len(seen), sum(len(s) == 2 for s in seen.values())

print("true  misread  per daughter  half the sum  share of places with a mirror")
for true, false in ((20.5, 0), (38.5, 0), (20.5, 18)):
    r = [mother(true, false) for _ in range(4000)]
    t, p, m = (sum(x[i] for x in r) / len(r) for i in range(3))
    print(f"{true:4}  {false:7}  {t/4:12.1f}  {t/2:12.1f}  {m/p:10.2f}")
print("map length if a daughter shows 19.3 crossings:", 19.3 * 100, "cM")
print("map length if a mother cell shows 20.5 crossings:", 20.5 * 50, "cM")
print("19.3 x 50 =", 19.3 * 50, "  12.4 x 50 =", 12.4 * 50, "(printed: 962.5 and 614.8)")
