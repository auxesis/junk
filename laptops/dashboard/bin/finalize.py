import json,sys,re,html,os,collections
from urllib.parse import quote_plus
S=sys.argv[1]; sys.path.insert(0,os.path.join(S,'bin')); from overrides import OVR
rows=json.load(open(os.path.join(S,'rows_cpu.json'))); old=json.load(open(os.path.join(S,'old','old.json')))
# --- scores: name -> (mark, st, url)
sc={}
for x in old:
    k=x['cpu'].replace(' 10 Core 3200 MHz','')
    sc.setdefault(k,(x['cpu_mark'],x['single_thread'],x['passmark_url'],'old'))
h=open(os.path.join(S,'pt','list.html'),encoding='utf-8',errors='ignore').read()
today={}
for m in re.finditer(r'<tr id="cpu(\d+)"><td><a href="([^"]+)">([^<]+)</a></td><td>([\d,]+)</td>',h): today[html.unescape(m.group(3))]=(int(m.group(4).replace(',','')),m.group(1))
for k,(mk,st,url,src) in list(sc.items()):
    if k.startswith('2×') or k.startswith('Apple'): continue
    hit=[n for n in today if n==k or n.startswith(k+' @')]
    if hit: sc[k]=(today[hit[0]][0],st,f"https://www.cpubenchmark.net/cpu_lookup.php?cpu={quote_plus(hit[0])}&id={today[hit[0]][1]}",'today+oldST')
for line in open(os.path.join(S,'pm','results.tsv')):
    p=line.rstrip('\n').split('\t')
    if len(p)<6 or not p[2].isdigit(): continue
    req,head,mk,st,pid,url=p[:6]
    k=req.split(' (')[0]
    k={'Apple M2 Pro 12 Core 3480 MHz':'Apple M2 Pro','Apple M2 Max 12 Core 3680 MHz':'Apple M2 Max','Apple M4 Pro 14 Core':'Apple M4 Pro'}.get(k,k)
    sc[k]=(int(mk),int(st),f"https://www.cpubenchmark.net/cpu_lookup.php?cpu={quote_plus(head)}&id={pid}" if pid.isdigit() else url,'agent')
# --- notes for Apple variants
APPLE_NOTE={'Apple M2 Pro':'The listing doesn’t say how many cores; scored as the 12-core chip (the 10-core scores {alt}).',
            'Apple M1 Pro14':'The listing doesn’t say how many cores; scored as the 10-core chip (the 8-core scores 17,172).',
            'Apple M1 Pro16':'PassMark score for the 10-core chip, which every 16-inch 2021 model has.'}
alt={l.split('\t')[0]:l.split('\t')[2] for l in open(os.path.join(S,'pm','results.tsv')) if l.count('\t')>=5}
GPU=re.compile(r'(RTX\s*PRO\s*\d{3,4}|RTX\s*A?\d{3,4}(?:\s*Ti)?|Quadro\s*[A-Z]+\s?\d{3,4}|Quadro\s*[A-Z]\d{3,4}|GeForce\s*(?:RTX|GTX|MX)?\s*\d{3,4}(?:\s*Ti)?|\bMX\d{3}\b|Radeon\s*(?:PRO\s*)?(?:WX|RX)\s*\d{3,4}|\bRX\s*\d{3,4}\b|(?:NVIDIA\s*)?\bT(?:500|550|600|1000|1200|2000)\b|\bA(?:500|1000|2000|3000)\b|\bP(?:400|520|620|1000|2000|3200)\b)',re.I)
CUT=re.compile(r'\s(?:2x|2 x|Dual|Intel|AMD|Apple M\d|M\d (?:Pro|Max)|Core|i[3579][\s-]?\d|i[3579]\s|Ultra\s?\d|ULTRA\d|Ryzen|Xeon|E[35]-\d|Snapdragon|X1E|\d+\s?GB|\d{2}(?:\.\d)?["″]|\d{4}x\d{4}|FHD|QHD|WUXGA|Touch|–|-\s)',re.I)
def device(r):
    t=r['listing'].replace('″','"').replace('&quot;','"')
    m=CUT.search(' '+t); model=(' '+t)[:m.start()].strip() if m else t
    model=re.sub(r'\s+(Laptop|Notebook|Mobile Workstation|Desktop PC|PC|Computer)$','',model,flags=re.I).strip(' ,')
    parts=[model]
    sz=re.search(r'\b(1[0-8](?:\.\d)?)\s?(?:"|-inch|inch)',t)
    if r['type']=='Laptop' and sz and sz.group(1)+'"' not in model: parts[0]+=f' {sz.group(1)}"'
    caps=[(float(a),u.upper()) for a,u in re.findall(r'(\d+(?:\.\d+)?)\s*(TB|GB)\b',t)]
    stor=[f"{int(a) if a==int(a) else a}{u}" for a,u in caps if (u=='TB' or a>=128) and not (u=='GB' and a==r['ram_gb'])]
    if stor: parts.append(stor[0])
    g=GPU.search(t[len(model):] if t.startswith(model) else t)
    if g: parts.append(re.sub(r'^NVIDIA\s*','',g.group(1)).replace('  ',' '))
    return ', '.join(parts)
out=[];drop=[]
for r in rows:
    note=''
    for k,(c,n) in OVR.items():
        a,_,b=k.partition('|')
        if a in r['listing'] and (not b or b in r['listing']+' '+r['body']): r['cpu_raw']=c; note=n
    if not r['cpu_raw'] or (r['store']=='Australian Computer Traders' and 'Package' in r['listing']): drop.append(r); continue
    c=r['cpu_raw'].split(' |')[0]
    RM={'AMD Ryzen AI 5 230':('AMD Ryzen 5 230',''),'AMD Ryzen AI 7 250':('AMD Ryzen 7 250',''),'AMD Ryzen AI 7 260':('AMD Ryzen 7 260',''),'AMD Ryzen AI 7 PRO 250':('AMD Ryzen 7 PRO 250',''),'AMD Ryzen AI 5 220':('AMD Ryzen 5 220',''),'AMD Ryzen AI 5 150':('AMD Ryzen 5 150',''),
        'Intel Core Ultra 7 240H':('Intel Core 7 240H',''),'Intel Core Ultra 7 150U':('Intel Core 7 150U','The description says “Ultra 7-150U”; no such chip exists, so it is scored as the Core 7 150U.'),'Intel Core Ultra 5 210H':('Intel Core 5 210H',''),
        'AMD Ryzen AI 5 000':('AMD Ryzen 5 5625U',''),'AMD Ryzen 5 7350U':('AMD Ryzen 5 7530U','The title says “7350U”, which doesn’t exist; the description says 7530U.'),
        'AMD Ryzen 5 4680U':('AMD Ryzen 5 4680U','PassMark lists this chip as “AMD Ryzen 5 Microsoft Surface Edition”.')}
    if c in ('Intel Core Ultra 7 225U','Intel Core Ultra 5 255H'): drop.append(r); print('EXCLUDED',c,r['listing']); continue
    if c in RM:
        c,n2=RM[c]
        if n2 and not note: note=n2
    if c.startswith('Qualcomm'): drop.append(r); continue
    if r['cpu_src']=='body' and not note:
        w=re.search(r'(i\d\s*\d+th Gen|AMD Ryzen (?:AI )?\d|AMD Ryzen|Ultra\s*\d|Core\s*i?\d)',r['listing'],re.I)
        note=f'Title says only “{w.group(1).strip()}”; the CPU model is from the description.' if w else 'The CPU model is from the description.'
    if c=='Apple M2 Pro': note=APPLE_NOTE['Apple M2 Pro'].format(alt=f"{int(alt.get('Apple M2 Pro 10 Core 3480 MHz','0')):,}" if alt.get('Apple M2 Pro 10 Core 3480 MHz','').isdigit() else 'less')
    if c=='Apple M1 Pro': note=APPLE_NOTE['Apple M1 Pro14' if '14"' in r['listing'] else 'Apple M1 Pro16']
    key=('2× ' if r['cpu_n']==2 else '')+c
    slug=r['url'].split('/')[-1].split('?')[0].split('~')[0].replace('-',' ')
    sys.path.insert(0,os.path.join(S,'bin'))
    import cpu_find
    lf=cpu_find.find(slug)
    if lf and r['cpu_src']=='title' and not note:
        lc=('2× ' if lf[1]==2 else '')+lf[0]
        if lc.replace(' ','').lower()!=key.replace(' ','').lower() and not (lc.lower() in key.lower() or key.lower().startswith(lc.lower())):
            alt2=sc.get(lc) or sc.get(lc+'R')
            note=f'Link says {lc.replace("Intel ","")}. Scored as {key.replace("Intel ","")}, as the title says'+(f'; that would score {alt2[0]:,}.' if alt2 else '.')
    s=sc.get(key)
    if not s: drop.append(r); print('NO SCORE',key); continue
    if re.search(r'No (?:HDD|SSD|Storage)|Barebone',r['listing'],re.I):
        note=(note+' ' if note else '')+'Sold without a drive (barebone).'
    if r['store']=='Australian Computer Traders' and os.environ.get('ACT_AS_OF'):
        note=(note+' ' if note else '')+f"Price and stock as of {os.environ['ACT_AS_OF']}; this store couldn't be re-checked."
    cpu_disp=('2× ' if r['cpu_n']==2 else '')+c
    out.append(dict(url=r['url'],store=r['store'],device=device(r),type=r['type'],ram_gb=r['ram_gb'],listing=r['listing'],grade=r['grade'],price_aud=int(r['price_aud']) if r['price_aud']==int(r['price_aud']) else r['price_aud'],cpu=cpu_disp,cpu_mark=s[0],single_thread=s[1],passmark_url=s[2],note=note))
out.sort(key=lambda x:-x['cpu_mark'])
json.dump(out,open(os.path.join(S,'listings-8gb.json'),'w'),indent=1,ensure_ascii=False)
print('rows',len(out),'dropped',len(drop))
print(collections.Counter((x['store'],x['type']) for x in out))
print(collections.Counter(s[3] for s in sc.values()))
