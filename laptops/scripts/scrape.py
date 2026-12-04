import sys,re,os,json,html,subprocess
out=sys.argv[1]; UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/130 Safari/537.36"
base="https://www.australiancomputertraders.com.au/laptop-computers/laptops/?pgnum=%d"
items={}; n=1
while True:
    f=os.path.join(out,f"p{n}.html")
    subprocess.run(["curl","-sSL","-A",UA,base%n,"-o",f],check=True)
    h=open(f,encoding='utf-8',errors='ignore').read()
    new=0
    for m in re.finditer(r'<article\s[^>]*?data-cart-sku="([^"]+)".*?</article>',h,re.S):
        sku,b=m.group(1),m.group(0)
        if sku in items: continue
        url=re.search(r'href="(https://www\.australiancomputertraders\.com\.au/[^"]+)"',b).group(1)
        alt=html.unescape(re.search(r'alt="([^"]+)"',b).group(1))
        pr=re.findall(r'tw-text-lg tw-text-blue tw-font-bold">\s*([^<]+)<',b)
        items[sku]=dict(sku=sku,url=url,title=alt,price=pr[0].strip() if pr else "")
        new+=1
    print(n,new,len(items),file=sys.stderr)
    if new==0 or n>60: break
    n+=1
json.dump(list(items.values()),open(os.path.join(out,"all.json"),"w"),indent=1)
