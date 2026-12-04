import sys,json,subprocess,os
host,out=sys.argv[1],sys.argv[2]; allp=[]; p=1
while True:
    r=subprocess.run(["curl","-sS","--fail",f"https://{host}/products.json?limit=250&page={p}"],capture_output=True,check=True)
    ps=json.loads(r.stdout)["products"]
    if not ps: break
    allp+=ps; p+=1
json.dump(allp,open(out,"w"))
print(host,len(allp))
