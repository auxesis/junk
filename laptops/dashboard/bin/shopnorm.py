import json,sys,re,os,collections
S=sys.argv[1]; d=json.load(open(os.path.join(S,'shop_cand.json')))
LAP=re.compile(r'laptop|ultrabook|notebook|macbook',re.I)
DESK=re.compile(r'desktop|small form factor|tower|workstation$|all.in.one|imac|mac studio|mac mini|thin client|mini desktop|ultra form factor|mac pro',re.I)
PARTS=re.compile(r'motherboard|mainboard|display panel|sodimm|logic board|system board|\bLCD\b|screen assembly|palmrest|keyboard only|battery',re.I)
GR=['Brand New','Open Box','Premium','Excellent','Very Good','Good','Fair','Refurbished','New']
rows=[];skip=collections.Counter()
for x in d:
    pt=x['ptype']; t=x['title']
    if PARTS.search(t): skip['part']+=1; continue
    if LAP.search(pt) or (pt=='' and LAP.search(t+' laptop' if 'ZBook' in t else t)): typ='Laptop'
    elif DESK.search(pt): typ='Desktop'
    else: skip[pt]+=1; continue
    if re.search(r'\bTiny\b|\bMicro\b|Mini (Desktop )?PC|\bNUC\b|\bZ2 Mini\b',t,re.I) or pt=='Mini Desktop PC' or re.search('mac mini',pt,re.I): typ='Mini PC' if typ!='Laptop' else typ
    g=''
    if x['store']=='Reboot IT':
        g=x['vtitle'] if x['vtitle'] in GR else ''
    if not g:
        m=re.search(r'-\s*(%s)\s*$'%'|'.join(GR),t,re.I)
        if m: g=next(k for k in GR if k.lower()==m.group(1).lower())
    if not g and x['store']=='Untech':
        tg=[k for k in GR if any(k.lower()==tt.lower() or tt.lower() in ('grade:'+k.lower(),'__label:'+k.lower()) for tt in x['tags'])]
        g=tg[0] if tg else ''
    x['vtitle_ok']=x['vtitle'] not in ('Default Title',) 
    url=f"https://{x['host']}/products/{x['handle']}"+(f"?variant={x['vid']}" if x['nvar']>1 else '')
    rows.append(dict(url=url,store=x['store'],type=typ,ram_gb=x['ram'],listing=t,vtitle=x['vtitle'],grade=g,price_aud=x['price'],tags=x['tags'],body=x['body']))
json.dump(rows,open(os.path.join(S,'shop_rows.json'),'w'))
print(len(rows),skip)
print(collections.Counter((r['store'],r['type']) for r in rows))
print(collections.Counter((r['store'],r['grade']) for r in rows))
for r in rows:
    if not r['grade']: print('NOGRADE',r['store'],r['listing'][:90],'|',r['vtitle'],'|',[t for t in r['tags'] if len(t)<20][:12])
