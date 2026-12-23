#!/usr/bin/env python3
"""Build tax-updates.html from the Google Sheet exports in data/ (Index, IRD, ROC, Labour).
Internal columns (verification notes, internal rules) are never published."""
import json,re,html,sys
def SPLIT(t):
    t=re.sub(r'\([^)]*(not yet read|secondary source|news report)[^)]*\)','',t)
    return re.split(r'(?<!Rs\.)(?<!No\.)(?<!Nos\.)(?<=\.)\s+(?=[A-Z0-9])',t)
D='data/'
def rows(f): return json.load(open(D+f,encoding='utf-8'))['values']
BAD=re.compile(r"(Do not (tell|quote|describe|say|promise|use)|do not (tell|quote|describe|say|promise)|our guess|this run|Numera|could not be opened|not read\b|not yet read|with the team|their category|NOTE:|ask the team|conflicts with|unverified|Check against|Tell customers|tell customers|what to tell|Only the title|unconfirmed|was read|were read|not read|could not be|most likely|sources checked|Not known to|not found|found yet|official copy|checked on|not checked|run\b|prompts?)",re.I)
def clean(t):
    t=(t or '').strip()
    parts=SPLIT(t)
    out=[p for p in parts if not BAD.search(p)]
    s=' '.join(out).strip()
    s=re.sub(r'\s*\|\s*',' ',s)
    return s
def links(t):
    return [u.strip() for u in re.split(r'\s*;\s*|\s+\|\s+',t or '') if u.strip().startswith('http')]
def status_cls(s):
    s=(s or '').lower()
    if 'proposed' in s or 'news' in s: return 'proposed','Proposed / news only'
    if 'superseded' in s or 'replaced' in s or 'rescind' in s: return 'old','Superseded'
    if 'amended' in s: return 'law','In force (amended)'
    if 'in force' in s or 'existing' in s: return 'law','In force'
    return 'other',(s.capitalize() or 'See source')
items=[]
for auth,f in [('IRD','sheet-ird.json'),('ROC','sheet-roc.json'),('Labour','sheet-labour.json')]:
    r=rows(f)
    for x in r[1:]:
        x=x+['']*9
        topic,inst,num,date,says,eff,status,src=[c.strip() for c in x[:8]]
        if not topic or 'internal' in (status+inst).lower(): continue
        kind='news' if re.search(r'news report|NEWS ONLY',inst+says,re.I) else ('proposal' if re.search(r'proposal|proposed|draft|Budget',inst+status,re.I) else 'official')
        cls,lab=status_cls(status)
        if kind=='news' and cls!='old': cls,lab='proposed','News report (not an official notice)'
        items.append(dict(auth=auth,topic=topic,inst=clean(inst) or inst,num=clean(num) if num not in('-','Not stated') else '',date=date,says=clean(says),eff=eff if eff!='-' else '',cls=cls,lab=lab,kind=kind,src=links(src)))
json.dump(items,open(D+'updates.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(items),'items')
import os, runpy
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'clean_urls.py'))
