import json,sys,re,os,html,collections
S=sys.argv[1]; rows=[]
sys.path.insert(0,os.path.join(S,'bin'))
from ramparse import ram
MINI=re.compile(r'\bTiny\b|\bMicro\b|Mini (Desktop )?PC|\bNUC\b|\bZ2 Mini\b|Mac mini',re.I)
for x in json.load(open(os.path.join(S,'act_all.json'))):
    t=x['title']; desk=x['src']!='all.json' and x['src']!='laptop-computers.json'
    typ='Laptop' if not desk else ('Mini PC' if MINI.search(t) else 'Desktop')
    rows.append(dict(url=x['url'],store='Australian Computer Traders',type=typ,ram_gb=x['ram'],listing=t,grade='Grade B' if re.search(r'B Grade',t) else 'Grade A',price_aud=float(x['price'].strip('$').replace(',','')),body=''))
for x in json.load(open(os.path.join(S,'shop_rows.json'))):
    if x['type']=='Desktop' and MINI.search(x['listing']): x['type']='Mini PC'
    rows.append({k:x[k] for k in ['url','store','type','ram_gb','listing','grade','price_aud','body']})
for x in json.load(open(os.path.join(S,'cls','woo.json'))):
    t=html.unescape(x['name']).replace('″','"'); r=ram(t)
    if not x['is_in_stock'] or (r or 0)<8: continue
    cats=[html.unescape(c['name']) for c in x['categories']]
    typ='Laptop' if any('Laptop' in c for c in cats) else ('Mini PC' if any(re.search('mini|tiny|micro',c,re.I) for c in cats) or MINI.search(t) else 'Desktop')
    g='Refurbished' if 'Refurbished' in t else 'Brand New'
    rows.append(dict(url=x['permalink'],store='Computer and Laptop Sales',type=typ,ram_gb=r,listing=t,grade=g,price_aud=float(x['prices']['price'])/10**x['prices']['currency_minor_unit'],body=x['description']+' '+x['short_description']))
json.dump(rows,open(os.path.join(S,'rows.json'),'w'))
print(len(rows)); print(collections.Counter((r['store'],r['type']) for r in rows))
print(collections.Counter(r['ram_gb'] for r in rows))
