"""How many registered trials with results print a table of guesses about the treatment, and at two or more times?
Asks ClinicalTrials.gov only for titles, time frames and row names. NO VALUES are requested (lead, S-0017)."""
import json, re, time, urllib.parse, urllib.request
F = "NCTId,EnrollmentCount,DesignMasking,OutcomeMeasureTitle,OutcomeMeasureDescription,OutcomeMeasureTimeFrame,OutcomeGroupTitle,OutcomeClassTitle,OutcomeCategoryTitle"
# The first search used 18 exact phrases and returned 37 trials: too narrow. These are wider.
Q = [("query.outc", x) for x in ("guess", "guessed", "blinding", "unblinding", "treatment guess", "blinding index", "believe received placebo", "masking questionnaire")]
Q += [("query.term", x) for x in ("AREA[OutcomeMeasureTitle](blinding OR guess OR guessed OR guesses OR guessing OR unblinding)", "AREA[OutcomeMeasureDescription](guess OR guessed OR guesses)",
      "AREA[OutcomeMeasureTitle](believed OR perceived OR belief) AND AREA[OutcomeMeasureTitle](treatment OR assignment OR allocation OR placebo OR group)", "AREA[OutcomeCategoryTitle](guess OR guessed) OR AREA[OutcomeClassTitle](guess OR guessed)")]
hits = {}
for key, q in Q:
    tok = None
    for _ in range(6):
        u = "https://clinicaltrials.gov/api/v2/studies?" + urllib.parse.urlencode({key: q, "aggFilters": "results:with", "fields": F, "pageSize": 200, **({"pageToken": tok} if tok else {})})
        d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-script"}), timeout=40))
        for s in d.get("studies", []): hits[s["protocolSection"]["identificationModule"]["nctId"]] = s
        tok = d.get("nextPageToken"); time.sleep(.3)
        if not tok: break
text = json.dumps(hits); assert '"value"' not in text and '"measurements"' not in text, "a value came along"
G = re.compile(r"guess|blinding|unblind|perceived (treatment|group|allocation|assignment)|(believ|think|thought).{0,60}(placebo|assigned|receiv|allocat)|treatment belief|masking", re.I)
NOT = re.compile(r"double.?blind (period|phase|treatment)|emergency unblinding|unblinded (phase|period|treatment)|after unblinding|prior to unblinding|blindness|open.label", re.I)
T = re.compile(r"\b(week|month|day|visit|session|baseline|dose|hour|minute|year|period|end of|post|pre|time ?point|first|last|initial|final)\b", re.I)
rows = []
for n, s in hits.items():
    ms = [m for m in s.get("resultsSection", {}).get("outcomeMeasuresModule", {}).get("outcomeMeasures", []) if G.search(m.get("title", "") + " " + m.get("description", "")[:300]) and re.search(r"guess|blind|believ|perceiv|think|mask", m.get("title", ""), re.I) and not NOT.search(m.get("title", ""))]
    if not ms: continue
    groups = " | ".join(g.get("title", "") for m in ms for g in m.get("groups", []))
    times = max(len({c.get("title", "") for c in m.get("classes", []) if T.search(c.get("title", ""))}) for m in ms); frames = len({m.get("timeFrame", "") for m in ms})
    rows.append(dict(id=n, n=s["protocolSection"].get("designModule", {}).get("enrollmentInfo", {}).get("count"), placebo=bool(re.search(r"placebo|sham|vehicle|control|saline", groups, re.I)), times=times, frames=frames,
                     titles=[(m.get("title", "")[:110], m.get("timeFrame", "")[:70], [c.get("title", "")[:28] for c in m.get("classes", [])][:5], sorted({k.get("title", "")[:22] for c in m.get("classes", []) for k in c.get("categories", [])})[:5]) for m in ms][:4]))
two = [r for r in rows if r["placebo"] and (r["times"] >= 2 or r["frames"] >= 2)]
print(f"trials returned: {len(hits)}; with a table about guesses or blinding: {len(rows)}; of these with a placebo, sham or control group: {sum(r['placebo'] for r in rows)}; of these with two or more times (rows or tables): {len(two)}")
json.dump(rows, open("orchestrator/count_trials.json", "w"), indent=0)
for r in sorted(two, key=lambda r: -(r["n"] or 0)):
    print(r["id"], r["n"], f"times {r['times']} frames {r['frames']}")
    for t in r["titles"][:3]: print("    ", *t, sep=" · ")
