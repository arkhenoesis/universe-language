import sys, runpy, io, contextlib, math, csv, os
from datetime import date, timedelta
P, M = sys.argv[1:3]; sys.argv = ["plain.py", M]
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path(P)
SUM = g["SUM"]; ys = g["early"] + g["late"]
lev = {y: [v / (sum(SUM[y][0]) / 92) for v in SUM[y][0]] for y in ys}
nor = [sum(lev[y][n] for y in ys) / 23 for n in range(92)]
ref = lambda j: -j if j < 0 else 182 - j if j > 91 else j
sm = [sum(nor[ref(j)] for j in range(n - 13, n + 14)) / 27 for n in range(92)]
A = {y: [lev[y][n] / sm[n] for n in range(92)] for y in ys}
def r(y, a, b): m = [A[y][n] for n in range(92) if a(n)]; w = [A[y][n] for n in range(92) if b(n)]; return math.log(sum(m) / len(m) / (sum(w) / len(w)))
allf = []
for y in ys:
    v = [r(y, lambda n: (n + s) % Q < 3, lambda n: Q // 2 <= (n + s) % Q < Q // 2 + 3) for Q in (6, 8) for s in range(Q)]; allf += v
    if y in (2021, 2023):
        wd = lambda n: (date(y, 6, 1) + timedelta(n)).weekday()
        cnt = []; fl = 0
        for f in os.listdir(f"{M}/gsod/{y}"):
            k = [q for q in csv.DictReader(open(f"{M}/gsod/{y}/{f}")) if "06-01" <= q["DATE"][5:] <= "08-31"]; cnt.append(len(k))
        t = r(y, lambda n: wd(n) in (1, 2, 3), lambda n: wd(n) in (5, 6, 0))
        print(y, "R by the plain program %.2f" % math.exp(t), "| files", len(cnt), "with all 92 days", sum(c == 92 for c in cnt), "| false weeks of 6 and 8 days, every start, R from %.2f to %.2f" % (math.exp(min(v)), math.exp(max(v))), "| lowest and highest daily share %.2f %.2f, mean %.2f" % (min(SUM[y][0]), max(SUM[y][0]), sum(SUM[y][0]) / 92))
s = (sum(x * x for x in allf) / len(allf)) ** .5
print("one summer, false weeks: sd of log R %.3f; of %d values, as far out as 0.71: %d, as 0.65: %d" % (s, len(allf), sum(abs(x) >= -math.log(.71) for x in allf), sum(abs(x) >= -math.log(.65) for x in allf)))
