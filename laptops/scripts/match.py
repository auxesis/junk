import sys,re,json,html
h=open(sys.argv[1],encoding='utf-8',errors='ignore').read()
cpus={}
for m in re.finditer(r'<tr id="cpu(\d+)"><td><a href="([^"]+)">([^<]+)</a></td><td>([\d,]+)</td>',h):
    cpus[html.unescape(m.group(3))]=(int(m.group(4).replace(',','')),m.group(1))
laps=json.load(open(sys.argv[2]))
def cpu_of(t):
    m=re.search(r'Apple (M\d (Pro|Max))',t) or re.search(r'\b(M\d (Pro|Max))\b',t)
    if m: return 'Apple '+m.group(1), [f'Apple {m.group(1)} 10 Core 3200 MHz',f'Apple {m.group(1)} 12 Core 3504 MHz',f'Apple {m.group(1)}']
    m=re.search(r'Xeon (\d{5}M)',t)
    if m: return f'Intel Xeon W-{m.group(1)}',[f'Intel Xeon W-{m.group(1)}']
    m=re.search(r'Ultra (\d) (\d{3}[A-Z])',t)
    if m: n=f'Intel Core Ultra {m.group(1)} {m.group(2)}'; return n,[n]
    m=re.search(r'i(\d) (\d{4,5}[A-Z]+\d?)',t)
    if m: n=f'Intel Core i{m.group(1)}-{m.group(2)}'; return n,[n]
    return None,[]
out=[]
for l in laps:
    if not re.search(r'\b32\s*GB\s*RAM',l['title'],re.I): continue
    name,cands=cpu_of(l['title']); hit=None
    for c in cands:
        for k in cpus:
            if k==c or k.startswith(c+' @'): hit=k;break
        if hit: break
    l.update(cpu=name,pm=hit,score=cpus[hit][0] if hit else None,pmid=cpus[hit][1] if hit else None)
    out.append(l)
json.dump(out,open(sys.argv[3],'w'),indent=1)
for l in out: print(l['score'],'|',l['cpu'],'|',l['pm'])
print([k for k in cpus if k.startswith('Apple M')])
