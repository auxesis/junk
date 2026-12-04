import json,sys,re,os,collections
S=sys.argv[1]
sys.path.insert(0,os.path.join(sys.argv[1],'bin'))
from ramparse import ram
import html as H
def body_ram(b):
    t=re.sub(r'\s+',' ',H.unescape(re.sub(r'<[^>]+>',' ',b or '')))
    m=re.search(r'(?:Memory|RAM)\s*[:\-–]?\s*(\d{1,3})\s*GB',t,re.I)
    return int(m.group(1)) if m and int(m.group(1)) in (4,6,8,12,16,18,20,24,32,36,40,48,64,96,128) else None
out=[]
for f,store in [('www.untech.com.au.json','Untech'),('www.ozlaptops.com.au.json','OzLaptops'),('reboot-it.com.au.json','Reboot IT')]:
    for p in json.load(open(os.path.join(S,'shop',f))):
        for v in p['variants']:
            if not v['available']: continue
            r=ram(v['title']) if v['title']!='Default Title' else None
            r=r or ram(p['title']) or body_ram(p['body_html'])
            if (r or 0)<8: continue
            out.append(dict(store=store,host=f[:-5],handle=p['handle'],title=p['title'],vtitle=v['title'],vid=v['id'],nvar=len(p['variants']),price=float(v['price']),ram=r,ptype=p['product_type'],tags=p['tags'],body=p['body_html'] or ''))
json.dump(out,open(os.path.join(S,'shop_cand.json'),'w'))
print(len(out)); print(collections.Counter((x['store'],x['ptype']) for x in out).most_common(60))
