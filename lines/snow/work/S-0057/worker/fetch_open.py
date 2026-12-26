"""Loads the daily station files (NOAA Global Summary of the Day) from NOAA's open data programme, and the hourly field files (NASA OMNI).
At most 6 at a time. Nothing from ncei.noaa.gov. British station = number begins with 03, country UK, no second (WBAN) number, in NOAA's station list.
usage: python3 -I fetch_open.py list MATERIAL | thunder MATERIAL | field MATERIAL"""
import sys, os, csv, time, hashlib, urllib.request, xml.etree.ElementTree as X
from concurrent.futures import ThreadPoolExecutor
what, M = sys.argv[1:3]; G = M + "/gsod_open"; B = "https://noaa-gsod-pds.s3.amazonaws.com/"; O = "https://spdf.gsfc.nasa.gov/pub/data/omni/low_res_omni/"
def get(u, n=4):
    for i in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "python-urllib"}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 404): raise
            err = e
        except Exception as e: err = e
        time.sleep(2 * 2 ** i)
    raise err
uk = {r["USAF"] + r["WBAN"] for r in csv.DictReader(open(M + "/gsod/isd-history.csv")) if r["CTRY"] == "UK" and r["USAF"].startswith("03") and r["WBAN"] == "99999"}
if what == "list":
    ns = "{http://s3.amazonaws.com/doc/2006-03-01/}"; tot = 0
    with open(G + "/files.txt", "w") as f:
        for y in range(1975, 2025):
            t = X.fromstring(get(f"{B}?list-type=2&prefix={y}/03")); assert t.find(ns + "IsTruncated").text == "false"
            k = [(c.find(ns + "Key").text, int(c.find(ns + "Size").text), c.find(ns + "ETag").text.strip('"')) for c in t.iter(ns + "Contents")]
            k = [q for q in k if q[0][5:16] in uk]; tot += sum(q[1] for q in k); print(y, len(k), end="; ")
            for q in k: print(*q, file=f)
    print("\nbytes", tot)
if what == "thunder":
    L = [l.split() for l in open(G + "/files.txt")]
    def one(q):
        p = f"{G}/{q[0]}"; os.makedirs(os.path.dirname(p), exist_ok=True)
        if os.path.exists(p) and os.path.getsize(p) == int(q[1]): return 0
        b = get(B + q[0]); assert "-" in q[2] or hashlib.md5(b).hexdigest() == q[2], q[0]
        open(p + ".part", "wb").write(b); os.replace(p + ".part", p); return 1
    with ThreadPoolExecutor(6) as ex: print("loaded", sum(ex.map(one, L)), "of", len(L))
if what == "field":
    for y in range(1975, 2025):
        p = f"{M}/omni/h/{y}.dat"
        if not os.path.exists(p): b = get(f"{O}omni2_{y}.dat"); open(p, "wb").write(b); print(y, len(b), hashlib.sha256(b).hexdigest()[:16]); time.sleep(1)
