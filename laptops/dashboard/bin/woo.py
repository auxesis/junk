import sys,json,subprocess
out=sys.argv[1]; allp=[]; p=1
while True:
    r=subprocess.run(["curl","-sS","--fail",f"https://computerandlaptopsales.com.au/wp-json/wc/store/v1/products?per_page=100&page={p}"],capture_output=True)
    if r.returncode: print('stop',p,r.stderr[:200]); break
    ps=json.loads(r.stdout)
    if not ps: break
    allp+=ps; p+=1
json.dump(allp,open(out,'w')); print(len(allp))
