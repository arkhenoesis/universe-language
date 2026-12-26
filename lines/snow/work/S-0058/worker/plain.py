"""S-0058, second reading of R. Plain loops, no numpy, straight from the csv files; shares no code with run.py. Written before the main number was seen.
usage: python3 -I plain.py MATERIAL"""
import csv, os, sys
from datetime import date, timedelta
folder = os.path.join(sys.argv[1], "gsod")

def summer_of(year):
    """list of day -> share of counting stations with thunder, and the number of counting stations"""
    first, yes, seen, counting = date(year, 6, 1), [0] * 92, [0] * 92, 0
    for name in sorted(os.listdir(os.path.join(folder, str(year)))):
        days = {}
        with open(os.path.join(folder, str(year), name)) as fh:
            rows = csv.reader(fh)
            head = next(rows)
            c_day, c_flag, c_hours = head.index("DATE"), head.index("FRSHTT"), head.index("TEMP_ATTRIBUTES")
            for row in rows:
                if "06-01" <= row[c_day][5:] <= "08-31":
                    flag = row[c_flag].strip()
                    if len(flag) != 6: raise ValueError("flag")
                    n = (date.fromisoformat(row[c_day]) - first).days
                    if n in days: raise ValueError("day twice")
                    days[n] = (flag[4] == "1", int(row[c_hours]))
        if len(days) < 80: continue
        thunder = hours = 0; work = []; end = []
        for n, (t, h) in days.items():
            if t: thunder += 1
            hours += h
            (work if (first + timedelta(n)).isoweekday() <= 5 else end).append(h)
        if thunder < 5 or hours / len(days) < 20 or abs(sum(work) / len(work) - sum(end) / len(end)) > 1: continue
        counting += 1
        for n, (t, h) in days.items():
            seen[n] += 1
            if t: yes[n] += 1
    return [yes[n] / seen[n] for n in range(92)], counting

def reading(years):
    level, normal = {}, []
    for y in years:
        s = SUM[y][0]; m = sum(s) / 92
        level[y] = [v / m for v in s]
    for n in range(92): normal.append(sum(level[y][n] for y in years) / len(years))
    smooth = []
    for n in range(92):
        t = 0
        for j in range(n - 13, n + 14):
            if j < 0: j = -j
            if j > 91: j = 182 - j
            t += normal[j]
        smooth.append(t / 27)
    mid = rest = 0; n_mid = n_rest = 0
    for y in years:
        v = [level[y][n] / smooth[n] for n in range(92)]; m = sum(v) / 92
        for n in range(92):
            name = (date(y, 6, 1) + timedelta(n)).strftime("%a")
            if name in ("Tue", "Wed", "Thu"): mid += v[n] / m; n_mid += 1
            if name in ("Sat", "Sun", "Mon"): rest += v[n] / m; n_rest += 1
    return (mid / n_mid) / (rest / n_rest)

SUM = {y: summer_of(y) for y in range(1990, 2025)}
print("stations that count:", *[f"{y}:{SUM[y][1]}" for y in SUM])
early, late = list(range(1990, 1998)), list(range(2010, 2025))
for t, ys in (("1998-2009", list(range(1998, 2010))), ("1990-1997 and 2010-2024", early + late), ("1990-1997", early), ("2010-2024", late)): print(f"{t}: R {reading(ys):.4f}")
