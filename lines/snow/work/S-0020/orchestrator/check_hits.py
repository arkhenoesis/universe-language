"""S-0020: are the quotes of both readers in their texts? Then mix the hits (seed 20) without names for the judge. Files stay outside the repository.
Usage: check_hits.py FOLDER [FIRST LAST]"""
import json, random, re, sys
F = sys.argv[1]; LO, HI = (int(x) for x in (sys.argv[2:4] or (1, 20))); ITEMS = [f"{i:02d}" for i in range(LO, HI + 1)]
def plain(t):
    for a, b in (("\u2212", "-"), ("\u2013", "-"), ("\u2014", "-"), ("\u2018", "'"), ("\u2019", "'"), ("\u201c", '"'), ("\u201d", '"'), ("*", ""), ("`", "")): t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).strip()
hits, seen = [], {}
for who in "ab":
    A = json.load(open(f"{F}/reader_{who}.json")); assert sorted(x["item"] for x in A) == ITEMS
    seen[who] = {x["item"] for x in A if x["hits"]}
    print("reader", who, "verdicts", {v: sum(x["verdict"] == v for x in A) for v in ("clean", "hit", "cannot say")}, "pages with hits", sorted(seen[who]))
    for x in A:
        for h in x["hits"]:
            pg, rec = (plain(open(f"{F}/packets/{x['item']}-{k}.txt").read()) for k in ("page", "record"))
            good = plain(h["page_quote"]) in pg, plain(h["record_quote"]) in rec
            i = rec.find(plain(h["record_quote"])); whole = i <= 0 or rec[i - 2:i].strip()[-1:] in ".:;)|#-" or rec[i - 1] != " "
            print("  ", who, x["item"], "page quote found", good[0], "| record quote found", good[1], "| begins at a sentence", bool(whole))
            if all(good): hits.append({"item": x["item"], **{k: h[k] for k in ("page_quote", "wrong_conclusion", "case", "record_quote", "repaired")}})
same = sum((i in seen["a"]) == (i in seen["b"]) for i in ITEMS); print("pages on which both agree (hit or no hit):", same, "of", len(ITEMS))
random.Random(20).shuffle(hits)
for n, h in enumerate(hits, 1): h["hit"] = n
json.dump(hits, open(f"{F}/hits_for_judge.json", "w"), indent=1, ensure_ascii=False)
