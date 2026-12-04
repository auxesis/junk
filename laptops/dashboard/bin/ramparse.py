import re
VALID={4,6,8,12,16,18,20,24,32,36,40,48,64,96,128,192,256}
def ram(t):
    t=t or ''
    m=re.search(r'(\d{1,3})\s*GB\s*(?:DDR\d\w*\s*|LPDDR\d\w*\s*|Unified\s*)?(?:RAM|Memory)',t,re.I) or re.search(r'\b(\d{1,3})\s*GB\s*(?:DDR\d|LPDDR\d)',t,re.I) or re.search(r'\bRAM\s*[:\-]?\s*(\d{1,3})\s*GB',t,re.I)
    if m:
        v=int(m.group(1)); return v if v in VALID else None
    caps=[(int(a) if a.isdigit() else None,u.upper()) for a,u in re.findall(r'\b(\d{1,4})\s*(GB|TB)\b',t,re.I)]
    if len(caps)>=2 and caps[0][1]=='GB' and caps[0][0] in VALID and caps[0][0]<=128: return caps[0][0]
    return None
