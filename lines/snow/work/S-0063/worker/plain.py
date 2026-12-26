"""Second program, plain loops, written from the text of the rule before the result was seen. Shares no code with run.py or the critic's programs;
shares the data and the orbit table. Gives H, H of the fresh comets, H without each comet, and the numbers for users. Usage: plain.py DATADIR"""
import sys
from bisect import bisect_right
from math import log10
from statistics import median, mean
import numpy
D = sys.argv[1]
fresh = '4 8 24 37 63 66 68 116 118 123 126 144 154 155 185 217'.split()
apart = '21 26 41 49 62 71 240'.split()
orb = numpy.load(D + '/orbits.npz')
clock = orb['t'].tolist()
row = {str(int(n)): i for i, n in enumerate(orb['num'])}
TODAY = 2461400.5

def between(ys, t):
    j = min(max(bisect_right(clock, t), 1), len(clock) - 1)
    f = (t - clock[j-1]) / (clock[j] - clock[j-1])
    f = min(max(f, 0.0), 1.0)
    return ys[j-1] * (1 - f) + ys[j] * f

def group(code):
    c = chr(int(code))
    return 'eye' if c in 'SMBIEO' else 'camera' if c in 'CZVk' else None

def middle_of_side(items):
    people = {}
    for who, value in items:
        people.setdefault(who, []).append(value)
    return median([median(v) for v in people.values()])

def arrows(comet):
    i = row[comet]
    sun = orb['r'][:, i].tolist(); earth = orb['d'][:, i].tolist()
    days = [float(x) for x in orb['T'][i] if x == x]
    listed = float(orb['T0'][i])
    if listed > 0 and not [x for x in days if abs(x - listed) <= 300]:
        days.append(listed)
    data = numpy.load(D + '/obs_test/' + comet + '.npz')['a'].tolist()
    result = []
    for T in sorted(days):
        offers = []
        for want in ('eye', 'camera'):
            count = 0
            box = {}
            for t, code, who, limit, poor, _, m in data:
                x = t - T
                if limit or poor or m != m or abs(x) > 180 or group(code) != want:
                    continue
                count += 1
                if abs(x) <= 20:
                    continue
                centre = 40 if abs(x) <= 60 else 80 if abs(x) <= 100 else 120 if abs(x) <= 140 else 160
                value = m - 5 * log10(between(earth, t)) - 10 * log10(between(sun, t))
                box.setdefault((centre, x > 0), []).append((who, value))
            top = bottom = shells = 0
            for c in (40, 80, 120, 160):
                before, after = box.get((c, False), []), box.get((c, True), [])
                if len(before) >= 2 and len(after) >= 2 and T + c + 20 <= TODAY:
                    top += c * (middle_of_side(before) - middle_of_side(after)); bottom += c * c; shells += 1
            if shells:
                offers.append((shells, count, want == 'eye', 50 * top / bottom))
        if offers:
            result.append(max(offers)[3])
    return result

def pieces(table, m):
    out = {}
    for c, a in table.items():
        x = [max(-2.5, min(2.5, v - m)) for v in a]
        pairs = [x[i] * x[j] for i in range(len(x)) for j in range(len(x)) if i != j]
        out[c] = (mean(pairs), mean([v * v for v in x]))
    return out

def habit(table, leave=None):
    p = pieces(table, median([mean(a) for a in table.values()]))
    return sum(v[0] for c, v in p.items() if c != leave) / sum(v[1] for c, v in p.items() if c != leave)

T = {c: arrows(c) for c in fresh + apart}
T = {c: a for c, a in T.items() if len(a) >= 2}
print('comets', len(T), 'visits', sum(len(a) for a in T.values()))
print('H %.4f' % habit(T))
F = {c: a for c, a in T.items() if c in fresh}
print('H of the fresh %.4f, comets %d' % (habit(F), len(F)))
w = [habit(T, c) for c in T]
print('H without one comet: %.4f to %.4f' % (min(w), max(w)))
last, other, none = [], [], []
for c, a in T.items():
    guess = mean([mean(b) for k, b in T.items() if k != c])
    last.append(mean([abs(a[i] - a[i-1]) for i in range(1, len(a))]))
    other.append(mean([abs(v - guess) for v in a[1:]]))
    none.append(mean([abs(v) for v in a[1:]]))
print('misses: last %.4f, others %.4f, none %.4f' % (mean(last), mean(other), mean(none)))
