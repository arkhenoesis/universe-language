# Summary of test_N10.jsonl (reads the raw lines only)
import json,collections
L=[json.loads(l) for l in open("test_N10.jsonl")];C=collections.Counter;n=C();f=C();c=C();l=C();J=C();best={}
for v in L:
    k=(v["family"],v["way"],"face" if v["face"] else "free");n[k]+=1
    if "failed" in v:f[k]+=1;continue
    c[k]+=v["candidate"];l[k]+=v["listed"]
    if v.get("judge"):J[v["judge"][0]]+=1
    b=best.get(k);s=min(v["least"],min(v["wished"])-1e-3)
    if b is None or s>b:best[k]=s
print("family        way start  starts failed candidates listed  best min(least weight, wished - 0.001)")
for k in sorted(n):print("%-13s %d  %-5s %5d %5d %8d %8d   %.2e"%(*k,n[k],f[k],c[k],l[k],best.get(k,float("nan"))))
print("total",sum(n.values()),"failed",sum(f.values()),"candidates",sum(c.values()),"listed",sum(l.values()))
print("judge:",dict(J))
for v in L:
    if v.get("listed"):print("  ",v["family"],"way",v["way"],"no.",v["number"],"least %.1e wished %s cond %.1e"%(v["least"],["%.1e"%g for g in v["wished"]],v["cond"]),"->",v["judge"][0])
