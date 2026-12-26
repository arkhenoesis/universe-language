# loads the 60 practice files, one at a time with a pause; no test file is asked for
import re,hashlib,subprocess,sys,time,os
M=sys.argv[1]; U="https://www.ncei.noaa.gov/pub/data/paleo/treering/measurements/northamerica/usa/"
codes=sorted(set(re.findall(r'href="((?:az|nm|co|ut)\d{3})\.rwl"',open(M+"/doors/itrdb_listing.html").read())))
codes.sort(key=lambda c:hashlib.sha256(("S-0064 "+c).encode()).hexdigest())
print("sites in the four states",len(codes),"practice 60, test",len(codes)-60)
ok=0;size=0
for c in codes[:60]:
    f=f"{M}/practice/{c}.rwl"
    if not os.path.exists(f):
        r=subprocess.run(["curl","-sS","-f","-A","research script","-m","30","-o",f,U+c+".rwl"]); time.sleep(0.7)
        if r.returncode: print("failed",r.returncode); continue
    ok+=1; size+=os.path.getsize(f)
print("loaded",ok,"bytes",size)
