"""Critic, conclusion of S-0057: own reader of the thunder files. usage: python3 -I concl_load.py MATERIAL CACHE.npz
Keeps, per station-year of the United Kingdom (number 03..., name ends ', UK'): day read or not, thunder digit, any other weather digit, observations a day.  29 February is dropped."""
import sys, glob, os, csv, datetime
import site; sys.path.append(site.getusersitepackages())
import numpy as np
from multiprocessing import Pool
M, C = sys.argv[1:3]
def one(p):
    a = np.full((3, 365), -1, np.int16); y = int(p.split("/")[-2])
    for r in csv.DictReader(open(p, errors="replace")):
        if not r["NAME"].rstrip().endswith(", UK") or not r["STATION"].startswith("03"): return None
        d = datetime.date.fromisoformat(r["DATE"])
        if d.year != y: return "year"
        if (d.month, d.day) == (2, 29): continue
        k = (datetime.date(2001, d.month, d.day) - datetime.date(2001, 1, 1)).days; f = r["FRSHTT"].strip()
        if len(f) != 6: return "digits"
        a[:, k] = int(f[4]), int(any(c == "1" for c in f[:4])), int(r["TEMP_ATTRIBUTES"])
    return y, os.path.basename(p)[:11], a
if __name__ == "__main__":
    P = sorted(glob.glob(M + "/gsod_open/*/*.csv"))
    with Pool(4) as q: R = q.map(one, P, chunksize=50)
    print("files", len(P), "bad", [r for r in R if isinstance(r, str)][:5]); R = [r for r in R if isinstance(r, tuple)]
    ids = {l.strip().split("/")[1][:11] for l in open(M + "/gsod/list.txt")}
    np.savez_compressed(C, y=[r[0] for r in R], id=[r[1] for r in R], a=np.array([r[2] for r in R]), listed=[r[1] in ids for r in R])
    F = {}
    for y in range(1975, 2025):
        h = np.loadtxt(f"{M}/omni/h/{y}.dat", usecols=(0, 1, 2, 11, 12, 13)); assert (h[:, 0] == y).all(); n = len(h) // 24
        F[str(y)] = h[:, 3:].reshape(n, 24, 3)
    np.savez_compressed(C.replace(".npz", "_f.npz"), **F); print("station-years", len(R), "listed", sum(r[1] in ids for r in R))
