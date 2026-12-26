"""S-0058: daily station files (NOAA Global Summary of the Day) of the south-eastern United States from NOAA's open data programme.
Box of Bell and others (2008): 32.5-40 N, 100-80 W. At most 6 loads at a time.
usage: python3 -I fetch_us.py list|load MATERIAL [first year] [last year]"""
import sys, os, csv, io, time, hashlib, collections, urllib.request, xml.etree.ElementTree as X
from concurrent.futures import ThreadPoolExecutor
what, M = sys.argv[1:3]; Y = range(int(sys.argv[3]), int(sys.argv[4]) + 1) if len(sys.argv) > 4 else range(1990, 2025)
B = "https://noaa-gsod-pds.s3.amazonaws.com/"; I = "https://noaa-isd-pds.s3.amazonaws.com/isd-history.csv"; ns = "{http://s3.amazonaws.com/doc/2006-03-01/}"
def get(u):
    for i in range(2):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "python-urllib"}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 404): raise
            err = e
        except Exception as e: err = e
        time.sleep(3)
    raise err
os.makedirs(M + "/gsod", exist_ok=True); h = M + "/isd-history.csv"
if what == "list":
    if not os.path.exists(h): open(h, "wb").write(get(I))
    box = {}
    for r in csv.DictReader(open(h)):
        try: la, lo = float(r["LAT"]), float(r["LON"])
        except ValueError: continue
        if r["CTRY"] == "US" and 32.5 <= la <= 40 and -100 <= lo <= -80 and r["WBAN"] != "99999" and r["ICAO"]: box[r["USAF"] + r["WBAN"]] = r
    rows = []
    for y in Y:
        for p in ("72", "74", "99", "A0"):
            tok = ""
            while True:
                t = X.fromstring(get(f"{B}?list-type=2&prefix={y}/{p}" + (f"&start-after={tok}" if tok else "")))
                k = [(c.find(ns + "Key").text, int(c.find(ns + "Size").text), c.find(ns + "ETag").text.strip('"')) for c in t.iter(ns + "Contents")]
                rows += [q for q in k if q[0][5:16] in box]
                if t.find(ns + "IsTruncated").text != "true": break
                tok = k[-1][0]
    full = [q for q in rows if q[1] > 60000]; n = collections.Counter(q[0][5:16] for q in full)
    print("stations of the box with a call sign", len(box), "| files", len(rows), "| nearly full years", len(full), "| MB", sum(q[1] for q in rows) // 10**6)
    for m in (15, 20, 25, 30, len(Y)): s = {k for k, v in n.items() if v >= m}; print("stations with at least", m, "nearly full years:", len(s), "| MB", sum(q[1] for q in rows if q[0][5:16] in s) // 10**6)
    with open(M + "/files.txt", "w") as f:
        for q in rows: print(*q, n[q[0][5:16]], file=f)
if what == "load":
    L = [l.split() for l in open(M + "/files.txt")]; L = [q for q in L if int(q[3]) >= int(sys.argv[5]) and int(q[0][:4]) in Y]
    def one(q):
        p = f"{M}/gsod/{q[0]}"; os.makedirs(os.path.dirname(p), exist_ok=True)
        if os.path.exists(p) and os.path.getsize(p) == int(q[1]): return 0
        b = get(B + q[0]); assert "-" in q[2] or hashlib.md5(b).hexdigest() == q[2], q[0]
        open(p + ".part", "wb").write(b); os.replace(p + ".part", p); return 1
    with ThreadPoolExecutor(6) as ex: print("loaded", sum(ex.map(one, L)), "of", len(L), "| MB", sum(int(q[1]) for q in L) // 10**6)
