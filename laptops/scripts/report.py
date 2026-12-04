import json,sys,re
from urllib.parse import quote_plus
laps=json.load(open(sys.argv[1]))
apple={'Apple M1 Pro':('Apple M1 Pro 10 Core 3200 MHz',21935,'8-core variant: 17,172'),
       'Apple M1 Max':('Apple M1 Max 10 Core 3200 MHz',22152,''),
       'Apple M2 Pro':('Apple M2 Pro 12 Core 3480 MHz',26733,'10-core variant: 21,973'),
       'Apple M2 Max':('Apple M2 Max 12 Core 3680 MHz',26847,'')}
for l in laps:
    l['note']=''
    if l['cpu'] in apple: l['pm'],l['score'],l['note']=apple[l['cpu']]
    l['pmurl']='https://www.cpubenchmark.net/cpu.php?cpu='+quote_plus(l['pm'])+(f"&id={l['pmid']}" if l.get('pmid') else '')
    l['model']=re.split(r'\s+(Intel|Apple M|M\d|i\d )',l['title'])[0]
    l['grade']='B' if re.search(r'B Grade',l['title']) else 'A'
laps.sort(key=lambda l:(-l['score'],float(l['price'].strip('$').replace(',',''))))
o=[f"# Laptops with 32 GB RAM: CPU benchmark scores\n",
 f"Data pulled {sys.argv[2]} from [Australian Computer Traders](https://www.australiancomputertraders.com.au/laptop-computers/laptops/?filters%5Bcf_ram_size%5D%5B0%5D=32%20GB) ({len(laps)} listings) and [PassMark CPU Mark](https://www.cpubenchmark.net/cpu-list/). Sorted by CPU Mark (higher is faster), then price.\n",
 "Apple listings don't state core counts; scores assume the higher-core chip (lower-core score in the note).\n",
 "## By CPU\n","| CPU | CPU Mark | Listings | Cheapest |","|---|---:|---:|---:|"]
seen={}
for l in laps: seen.setdefault(l['cpu'],[]).append(l)
for c,ls in seen.items():
    ch=min(ls,key=lambda l:float(l['price'].strip('$').replace(',','')))
    o.append(f"| [{c}]({ls[0]['pmurl']}) | {ls[0]['score']:,} | {len(ls)} | [{ch['price']}]({ch['url']}) |")
o+=["\n## All listings\n","| CPU | CPU Mark | Laptop | Grade | Price |","|---|---:|---|:-:|---:|"]
for l in laps:
    o.append(f"| [{l['cpu']}]({l['pmurl']}) | {l['score']:,} | [{l['title'].replace('|','/')}]({l['url']}) | {l['grade']} | {l['price']} |")
open(sys.argv[3],'w').write('\n'.join(o)+'\n')
