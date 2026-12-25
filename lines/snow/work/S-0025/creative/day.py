"""A day that stands still, read with a rule that says it cannot.
Invented history; only today's Earth and Moon are real numbers.
Simple model: round orbit, fixed tilt, Earth's flattening grows with spin squared.
"""
from math import sqrt, pi

G, ME, MM = 6.674e-11, 5.972e24, 7.342e22
C = 8.034e37                 # Earth's resistance to turning, kg m^2
A0 = 384.4e6                 # distance of the Moon today, m
W0 = 2 * pi / 86164          # spin today, 1/s
LUNAR = 2.18                 # pull of the Moon on the wobble, Sun = 1, today


def orbit(a):                # turning stored in the Moon's orbit
    return ME * MM / (ME + MM) * sqrt(G * (ME + MM) * a)


def wobble(a, w):            # speed of the wobble, today = 1
    return w / W0 * (1 + LUNAR * (A0 / a) ** 3) / (1 + LUNAR)


def closed_spin(a, total):   # the rule: spin + orbit = always the same
    return (total - orbit(a)) / C


def hours(w):
    return 2 * pi / w / 3600


def read(k, total):          # one wobble in, distance and day out
    lo, hi = 0.75 * A0, 1.05 * A0
    for _ in range(80):      # the wobble falls as the distance grows
        mid = (lo + hi) / 2
        if wobble(mid, closed_spin(mid, total)) > k:
            lo = mid
        else:
            hi = mid
    return lo, hours(closed_spin(lo, total))


today = orbit(A0) + C * W0
a, d = read(1.0, today)
print(f"check, today must come back: {a/1e6:.1f} thousand km, {d:.2f} h")

print("\nThe rule holds since the standstill ended (Moon at a_end, day = closed value).")
print("During the standstill the true day is fixed; the Moon still went out.")
for a_end in (0.93, 0.95):
    w = closed_spin(a_end * A0, today)
    print(f"\ntrue day {hours(w):.2f} h all the time")
    print("Moon true | Moon read | day read")
    for s in (0.0, 0.01, 0.02, 0.03, 0.04, 0.05):
        true = (a_end - s) * A0
        ar, dr = read(wobble(true, w), today)
        print(f"{true/1e6:8.1f}  | {ar/1e6:8.1f}  | {dr:6.2f}")
