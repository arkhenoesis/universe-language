"""S-0059: 15-minute flow (miles 61, 166) and salt (61, 87, 166, 226) from the download button of gcmrc.gov, one water year per request.
NEVER WORKED YET: on 26 December 2026 the service gave a 404 (other spelling of the address) and then two minutes of silence (this spelling), so we stopped.
The shape of the answer is therefore not known; the reading part is a guess. Prints counts only, never values.
python3 fetch_canyon.py FOLDER flow|salt   (writes FOLDER/<site>.flow or .salt, daily means of Arizona days with 72 or more of 96 values)"""
import sys, time, subprocess, collections
D, what = sys.argv[1:3]; group = {"flow": "Discharge", "salt": "Sp+Cond"}[what]
SITES = ["09383100", "09404120"]+(["09402500", "09404200"] if what == "salt" else [])
for s in SITES:
    day = collections.defaultdict(list)
    for y in range(2008, 2027):
        u = (f"https://www.gcmrc.gov/discharge_qw_sediment/services/agg?beginPosition={y-1}-10-01&endPosition={y}-10-01&column%5B%5D=time!yyyy-MM-dd+HH%3Amm%3Ass!*default*"
             f"&column%5B%5D=inst!{group}!{s}!*default*&tz=-7&tzInHeader=true&output=tab&download=on")
        for go in (1, 2):
            r = subprocess.run(["curl", "-sS", "-g", "-m", "170", "-w", "\n#code %{http_code}\n", u], capture_output=True, text=True); time.sleep(15)
            if "#code 200" in r.stdout: break
        else: sys.exit(f"{s} {y}: two tries failed, stop")
        for l in r.stdout.splitlines():
            p = l.split("\t")
            try: v = float(p[1])
            except (IndexError, ValueError): continue
            if v > 0 and f"{y-1}-10-01" <= p[0][:10] < f"{y}-10-01": day[p[0][:10]].append(v)
    ok = {t: sum(v)/len(v) for t, v in day.items() if len(v) >= 72}
    open(f"{D}/{s}.{what}", "w").writelines(f"{t} {v:.3f}\n" for t, v in sorted(ok.items())); print(s, what, "days:", len(ok))
