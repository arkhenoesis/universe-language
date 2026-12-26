"""Reads the eruption list (GVP by way of TidyTuesday, May 2020). Confirmed eruptions only."""
import csv, datetime
def num(s):
    try: return int(float(s))
    except ValueError: return 0
def load(path):
    out = []
    for r in csv.DictReader(open(path, encoding="utf-8")):
        if r["eruption_category"] != "Confirmed Eruption": continue
        if r["start_year"] in ("", "NA"): continue
        out.append(dict(v=r["volcano_number"], y=num(r["start_year"]), m=num(r["start_month"]),
                        d=num(r["start_day"]), vei=r["vei"], lat=float(r["latitude"])))
    return out
def day(e):
    return datetime.date(e["y"], e["m"], e["d"]).toordinal()
