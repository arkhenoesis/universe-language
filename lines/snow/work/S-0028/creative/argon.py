"""How well can ice of known age tell two half-lives of argon-39 apart?
Invented ice, invented errors. No measured value is used, only the two printed half-lives."""
import math, random
A, B = 268.0, 302.0            # years, the two printed half-lives
def left(t, h): return 0.5 ** (t / h)
def read(f, h): return -h * math.log2(f)
print("true age | share left if 268 | if 302 | ratio | age read with 268, if 302 is true")
for t in (100, 300, 500, 700, 1000):
    a, b = left(t, A), left(t, B)
    print(f"{t:8d} | {a:17.3f} | {b:6.3f} | {b/a:5.2f} | {read(b, A):6.0f}")
random.seed(28)
ages = (300, 450, 600, 750, 900)
def fit(own, shared, count, truth, n=4000):
    """Which half-life fits better? own: error of each sample; shared: old air unlike
    today's, one factor for all; count: error of the counted years, one factor for all."""
    right = 0
    for _ in range(n):
        s, c = random.gauss(0, shared), random.gauss(0, count)
        y = [math.log(left(t * (1 + c), truth)) + s + random.gauss(0, own) for t in ages]
        def chi(h): return sum((v - math.log(left(t, h))) ** 2 for v, t in zip(y, ages))
        right += (chi(truth) < chi(A + B - truth))
    return right / n
print("\nfive invented samples, ages", ages)
print("own error, old air, count -> right verdict if 268 true, if 302 true")
for o, s, c in ((.10, 0, 0), (.10, .05, .02), (.15, .05, .05), (.10, .05, .10), (.15, .10, .10)):
    print(f"{o:.2f} {s:.2f} {c:.2f} -> {fit(o,s,c,A):.2f} {fit(o,s,c,B):.2f}")
