# Merge the Australian Computer Traders category scrapes by SKU and keep listings with 8 GB of RAM or more.
import json,sys,os,collections
S=sys.argv[1]; sys.path.insert(0,os.path.join(S,'bin')); from ramparse import ram
items={}
for f in ['pages/all.json','act/laptop-computers/laptop-computers.json','act/desktop-computers/desktop-computers.json','act/all-in-one/all-in-one.json','act/apple-desktops-all-in-ones/apple-desktops-all-in-ones.json']:
    for x in json.load(open(os.path.join(S,f))):
        x.setdefault('src',f.split('/')[-1]); items.setdefault(x['sku'],x)
out=[];none=[]
for x in items.values():
    r=ram(x['title']); x['ram']=r
    if r is None: none.append(x['title'])
    elif r>=8: out.append(x)
json.dump(out,open(os.path.join(S,'act_all.json'),'w'))
print('ACT total',len(items),'>=8',len(out),'no ram',len(none),none)
print(collections.Counter(x['ram'] for x in out))
