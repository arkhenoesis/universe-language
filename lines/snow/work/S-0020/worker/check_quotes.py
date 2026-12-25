#!/usr/bin/env python3
"""S-0020: is every quote really there?   check_quotes.py OUT SEED
Reads OUT/answers/*.json, looks each quote up in the page and the record, and writes OUT/judge.json:
the good hits in mixed order, without the word core, cut or repaired. A hit with a false quote is void."""
import glob, json, os, random, re, sys

out, seed = sys.argv[1], sys.argv[2]
flat = lambda s: re.sub(r"\s+", " ", s.replace("*", "")).strip()
good, void, missing = [], [], []
for file in sorted(glob.glob(os.path.join(out, "readers", "*", "*-page.txt"))):
    name = os.path.basename(file)[:-len("-page.txt")]
    answer = os.path.join(out, "answers", name + ".json")
    if not os.path.isfile(answer): missing.append(name); continue
    page = flat(open(file, encoding="utf-8").read())
    record = flat(open(file.replace("-page.txt", "-record.txt"), encoding="utf-8").read())
    for n, hit in enumerate(json.load(open(answer, encoding="utf-8"))["hits"], 1):
        p, r = flat(hit["page_quote"]), flat(hit["record_quote"])
        ok = len(p) > 5 and len(r) > 5 and p in page and r in record
        (good if ok else void).append({"hit": f"{name}/{n}", **hit})
random.Random(f"judge-{seed}").shuffle(good)
json.dump(good, open(os.path.join(out, "judge.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("good hits:", len(good), " void:", [h["hit"] for h in void], " no answer:", missing)
