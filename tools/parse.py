import json,glob,re
def num(s): return int(s.replace(',',''))
ST={'64','128','256','512','1024'}
def stor(t):
    c=[]
    for m in re.finditer(r'(\d+)\s?(GB|TB)',t,re.I):
        v=int(m.group(1))*(1024 if m.group(2).upper()=='TB' else 1)
        if str(v) in ST: c.append(v)
    return max(c) if c else None   # ram values are 4-16 so never in ST
def norm(model):
    m=model.lower()
    m=re.sub(r'\b(apple|samsung|xiaomi|honor|oppo|poco|realme|infinix|tecno|vivo|huawei|nothing|google)\b','',m)
    m=m.replace('plus','+')
    m=re.sub(r'\b5g\b|\b4g\b|smartphone|dual sim|\bsim\b','',m)
    return re.sub(r'[^a-z0-9+]','',m)
def brand(t):
    for b in ['Apple','Samsung','Xiaomi','Redmi','Poco','Honor','Oppo','Realme','Infinix','Tecno','Vivo','Huawei','Nothing','Google']:
        if b.lower() in t.lower(): return 'Xiaomi' if b in('Redmi','Poco') else b
    return None
items={}
def add(store,url,model_raw,st,price,was):
    model_raw=re.sub(r'^(Item \d+ of \d+\s*\|\s*)','',model_raw)
    model_raw=re.sub(r'^(Sold by partner\s*\|\s*)?(APPLE|SAMSUNG|XIAOMI)\s+(?=(Apple|Samsung|Xiaomi))','',model_raw,flags=re.I)
    model_raw=re.sub(r'^(APPLE|SAMSUNG|XIAOMI|OPPO|HONOR)\s+','',model_raw) if model_raw.split()[0].isupper() and len(model_raw.split())>2 else model_raw
    if not st or not price or price<300: return
    b=brand(model_raw)
    if not b: return
    k=(norm(model_raw),st)
    d=items.setdefault(k,{'brand':b,'model':re.sub(r'\s+',' ',model_raw).strip(),'storage':st,'stores':{}})
    cur=d['stores'].get(store)
    if cur is None or price<cur['price']:
        d['stores'][store]={'price':price,'was':was if was and was>price else None,'url':url}
for f in glob.glob('raw/j_*.json'):
    for it in json.load(open(f)) or []:
        t=it['t']; m=re.search(r'\|\s*(\d\.\d)\s*\|\s*(.*?)\s*\|\s*(?:You saved|Price)',t)
        if not m: m=re.search(r'(?:\d\.\d\s*\|\s*)?(.*?)\s*\|\s*(?:You saved|Price)',t)
        if not m: continue
        title=m.group(m.lastindex)
        model=re.split(r',',title)[0]
        nums=[num(x) for x in re.findall(r'SR\s*\|\s*([\d,]+)',t)]
        if 'You saved' in t:
            if len(nums)<3: continue
            price,was=nums[1],nums[2]
        else:
            if not nums: continue
            price,was=nums[0],None
        add('جرير',it['h'],model,stor(title),price,was)
for f in glob.glob('raw/e_*.json'):
    for it in json.load(open(f)) or []:
        t=it['t']; m=re.search(r'\(\d+\)\s*\|\s*(.*?)\s*\|\s*(\d+)\s*Incl',t)
        if not m: continue
        title=m.group(1); price=int(m.group(2))
        w=re.search(r'Incl\. VAT\s*\|\s*(\d+)\s*\|\s*Save',t); was=int(w.group(1)) if w else None
        model=re.split(r',',re.sub(r'^[A-Z]+\s{2}','',title))[0]
        if 'Sold by partner' in t: continue
        add('إكسترا',it['h'],model,stor(title),price,was)
both=[d for d in items.values() if len(d['stores'])>=2]
print(len(items),'total keys',len(both),'in >=2 stores')
for d in sorted(both,key=lambda d:(d['brand'],d['model'])): print(d['model'],d['storage'],{k:v['price'] for k,v in d['stores'].items()})
print('--- single:')
for d in sorted(items.values(),key=lambda d:d['model']):
    if len(d['stores'])<2: print(d['model'],d['storage'],list(d['stores']),end=' ; ')
json.dump(list(items.values()),open('items.json','w'),ensure_ascii=False)
