#!/usr/bin/env python3
"""Split the full register on tax-updates.html into one page each for IRD, ROC and Labour."""
import re,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
BASE='https://www.numera360.com/'
A={'IRD':('tax-updates-ird','Inland Revenue (IRD) notices'),'ROC':('tax-updates-roc','Registrar of Companies (ROC) notices'),'Labour':('tax-updates-labour','Labour, EPF and ETF notices')}
hub=open('tax-updates.html',encoding='utf-8').read()
topics=re.findall(r'<details class="topic" data-auth="(\w+)".*?</details>\n?',hub,re.S)
blocks=[m[0] for m in re.finditer(r'<details class="topic" data-auth="\w+".*?</details>\n?',hub,re.S)]
if not blocks: raise SystemExit('nothing to split')
reg=re.search(r'<section[^>]*>(?:(?!<section).)*?<h2>Full register</h2>.*?</section>',hub,re.S).group(0)
links=''.join(f'<li><a href="{s}.html">{t}</a></li>' for s,t in A.values())
nav=f'<section style="background:#fff;border-top:1px solid var(--line)"><div class="container"><h2>Full register</h2><ul class="pill-list pill-lg">{links}</ul></div></section>'
for auth,(slug,title) in A.items():
    mine=''.join(b for b,a in zip(blocks,topics) if a==auth)
    r=reg
    for b in blocks: r=r.replace(b,'')
    r=re.sub(r'<div class="chips".*?</div>','',r,flags=re.S)
    r=re.sub(r'(<p id="count"[^>]*></p>)',lambda m:m[1]+mine,r)
    others=' | '.join(f'<a href="{s}.html">{t}</a>' for k,(s,t) in A.items() if k!=auth)
    r=r.replace('<h2>Full register</h2>',f'<h2>Full register</h2><p><a href="tax-updates.html">Summary of all notices</a> | {others}</p>')
    p=hub.replace(reg,r)
    p=re.sub(r'<h2>Where things stand</h2>\s*<div class="sum-grid">.*?</article></div>','',p,flags=re.S)
    full=f'Sri Lanka {title} | Numera 360'
    desc=f'Sri Lanka {title}: acts, gazettes and notices with sources.'
    p=re.sub(r'<title>.*?</title>',f'<title>{full}</title>',p)
    p=re.sub(r'(<meta (?:name|property)="(?:og:title|twitter:title)" content=")[^"]*',lambda m:m[1]+full,p)
    p=re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]*',lambda m:m[1]+desc,p)
    p=p.replace(BASE+'tax-updates"',BASE+slug+'"').replace(BASE+'tax-updates.html"',BASE+slug+'"')
    p=re.sub(r'<h1>.*?</h1>',f'<h1>Sri Lanka {title}</h1>',p)
    open(slug+'.html','w',encoding='utf-8').write(p)
    s=open('sitemap.xml',encoding='utf-8').read()
    if f'/{slug}<' not in s:
        open('sitemap.xml','w',encoding='utf-8').write(s.replace('</urlset>',f'  <url><loc>{BASE}{slug}</loc><lastmod>2026-12-26</lastmod><priority>0.6</priority></url>\n</urlset>'))
open('tax-updates.html','w',encoding='utf-8').write(hub.replace(reg,nav).replace('<script src="tax-updates.js" defer></script>',''))
