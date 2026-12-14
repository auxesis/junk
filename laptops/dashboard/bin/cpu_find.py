import re
def find(t):
    """return (cpu_name, count) or None; cpu_name in PassMark-ish form"""
    n=2 if re.search(r'\b(2x|2 x|dual)\s*(Intel\s*)?Xeon',t,re.I) else 1
    m=re.search(r'Xeon\s*(?:Gold|Silver|Platinum|Bronze)\s*(\d{4}[A-Z]?)',t,re.I)
    if m: k=re.search(r'(Gold|Silver|Platinum|Bronze)',t,re.I).group(1).title(); return f'Intel Xeon {k} {m.group(1).upper()}',n
    m=re.search(r'\b(E[357])-?\s?(\d{4}[A-Z]?)\s*(v\d)?',t,re.I)
    if m: return f'Intel Xeon {m.group(1).upper()}-{m.group(2).upper()}'+(f' {m.group(3).lower()}' if m.group(3) else ''),n
    m=re.search(r'Xeon\s*(?:W-?)?\s*(\d{4,5}[A-Z]{0,2})\b',t,re.I) or re.search(r'\bW-(\d{4,5}[A-Z]{0,2})\b',t)
    if m: return f'Intel Xeon W-{m.group(1).upper()}',n
    m=re.search(r'\b(?:Core\s*)?Ultra\s*([579])\s*-?\s*(\d{3}[A-Z]{0,2})\b',t,re.I) or re.search(r'\bU([579])[\s-](\d{3}[A-Z]{0,2})\b',t)
    if m: return f'Intel Core Ultra {m.group(1)} {m.group(2).upper()}',1
    m=re.search(r'\bCore\s*([357])\s*(\d{3}[A-Z]{1,2})\b',t,re.I)
    if m: return f'Intel Core {m.group(1)} {m.group(2).upper()}',1
    m=re.search(r'Threadripper\s*(PRO)?\s*(\d{4}[A-Z]{0,2})',t,re.I)
    if m: return 'AMD Ryzen Threadripper'+(' PRO' if m.group(1) else '')+' '+m.group(2).upper(),1
    m=re.search(r'\b(X1[EP])-(\d\d)-(\d{3})\b',t)
    if m: return f'Qualcomm Snapdragon X Elite {m.group(1)}-{m.group(2)}-{m.group(3)}' if m.group(1)=='X1E' else f'Qualcomm Snapdragon X Plus {m.group(1)}-{m.group(2)}-{m.group(3)}',1
    m=re.search(r'Ryzen\s*([579])\s*(PRO)?\s*(\d{3})\b(?!\s*GB)',t,re.I)
    if m: return f'AMD Ryzen AI {m.group(1)}'+(' PRO' if m.group(2) else '')+f' {m.group(3)}',1
    m=re.search(r'Ryzen\s*([3579])\s*(PRO)?\s*(\d{4}[A-Z]{0,3}\d?)\b',t,re.I)
    if m: return f'AMD Ryzen {m.group(1)}'+(' PRO' if m.group(2) else '')+f' {m.group(3).upper()}',1
    m=re.search(r'Ryzen\s*AI\s*(\d|Max\+?|MAX\+?)\s*(PRO)?\s*(\d{3})\b',t,re.I)
    if m: return f'AMD Ryzen AI {m.group(1)}'+(' PRO' if m.group(2) else '')+f' {m.group(3)}',1
    m=re.search(r'\bi([3579])[\s-]?(\d{4,5})([A-Z]{0,3}\d?)(?![\w])',t,re.I)
    if m:
        num=m.group(2); suf=m.group(3).upper()
        if suf in ('TH','ST','ND','RD'): pass
        elif not (len(num)==4 and int(num[:1]) in (1,) and suf=='' and False): return f'Intel Core i{m.group(1)}-{num}{suf}',1
    m=re.search(r'\b(M[1-5])\s*(Pro|Max|Ultra)?\b',t)
    if m and re.search(r'Apple|Mac',t,re.I):
        cores=re.search(r'(\d{1,2})[\s‑-]*Core\s*CPU',t,re.I)
        return 'Apple '+m.group(1)+(' '+m.group(2) if m.group(2) else '')+(f' |{cores.group(1)}' if cores else ''),1
    return None
