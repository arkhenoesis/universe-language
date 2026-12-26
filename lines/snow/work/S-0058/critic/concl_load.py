"""S-0058, attack on the conclusion: own reader of the daily files. June to August, one number per station and day.
usage: python3 -I concl_load.py MATERIAL CACHE.npz"""
import sys, os, csv, glob, datetime as T, site
sys.path.append(site.getusersitepackages()); import numpy as np
from multiprocessing import Pool
M, C = sys.argv[1:3]; ID = sorted({os.path.basename(p)[:-4] for p in glob.glob(M + "/gsod/*/*.csv")}); K = {s: i for i, s in enumerate(ID)}
def year(y):
    th = np.full((len(ID), 92), -1, np.int8); rn = th.copy(); hr = np.zeros((len(ID), 92), np.int16); pr = np.full((len(ID), 92), np.nan); ll = np.full((len(ID), 2), np.nan); bad = 0
    z = T.date(y, 6, 1).toordinal()
    for p in glob.glob(f"{M}/gsod/{y}/*.csv"):
        i = K[os.path.basename(p)[:-4]]
        for r in csv.DictReader(open(p)):
            d = T.date.fromisoformat(r["DATE"]).toordinal() - z
            if not 0 <= d < 92: continue
            f = r["FRSHTT"].strip(); bad += len(f) != 6 or th[i, d] >= 0
            th[i, d] = f[4] == "1"; rn[i, d] = f[1] == "1"; hr[i, d] = int(r["TEMP_ATTRIBUTES"]); v = float(r["PRCP"]); pr[i, d] = np.nan if v > 99 else v; ll[i] = float(r["LATITUDE"]), float(r["LONGITUDE"])
    return th, rn, hr, pr, ll, bad
if __name__ == "__main__":
    with Pool(4) as p: Z = p.map(year, range(1990, 2025))
    np.savez_compressed(C, th=np.array([z[0] for z in Z]), rn=np.array([z[1] for z in Z]), hr=np.array([z[2] for z in Z]), pr=np.array([z[3] for z in Z]), ll=np.array([z[4] for z in Z]), id=np.array(ID))
    print("bad flags or days twice", sum(z[5] for z in Z), "| stations", len(ID))
