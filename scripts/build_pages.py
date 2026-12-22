#!/usr/bin/env python3
"""Generates tax-hub, tax-updates, tax-calendar, how-to-pay-tax. Run build_updates.py first."""
import json,re,html
def SPLIT(t):
    t=re.sub(r'\([^)]*(not yet read|secondary source|news report)[^)]*\)','',t)
    return re.split(r'(?<!Rs\.)(?<!No\.)(?<!Nos\.)(?<=\.)\s+(?=[A-Z0-9])',t)
E=html.escape
about=open('about.html',encoding='utf-8').read()
HEADER=re.search(r'<header class="site-header">.*?</header>',about,re.S).group(0)
FOOTER=re.search(r'<footer class="site-footer">.*?</footer>',about,re.S).group(0)
SCRIPTS='<script src="script.js"></script>\n<script src="connect.js" defer></script>'
def nav(h,active):
    h=h.replace(' class="active"','')
    return h.replace('<a href="tax-hub.html">Tax hub</a>',f'<a href="tax-hub.html" class="active">Tax hub</a>')
def page(fn,title,desc,body,ld='',extra_js='',h1_ok=True):
    url=f'https://www.numera360.com/{fn}'
    s=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}" />
<link rel="canonical" href="{url}" />
<meta property="og:type" content="website" />
<meta property="og:title" content="{E(title)}" />
<meta property="og:description" content="{E(desc)}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="https://www.numera360.com/images/og-image.png" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="icon" type="image/png" href="images/logo.png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..800&family=Source+Serif+4:ital,opsz,wght@0,8..60,400..700;1,8..60,400&display=swap" />
<link rel="stylesheet" href="styles/style.css" />
<link rel="stylesheet" href="styles/connect.css" />
<link rel="stylesheet" href="styles/inner.css" />
<link rel="stylesheet" href="styles/tax.css" />
{ld}
</head>
<body class="inner">
{nav(HEADER,fn)}
{body}
{FOOTER}
{SCRIPTS}
{extra_js}
</body>
</html>
'''
    open(fn,'w',encoding='utf-8').write(s)
def bc(name,fn):
    return f'<nav class="breadcrumb" aria-label="Breadcrumb"><div class="container"><ol><li><a href="index.html">Home</a></li><li class="sep">/</li><li><a href="tax-hub.html">Tax hub</a></li><li class="sep">/</li><li aria-current="page">{E(name)}</li></ol></div></nav>'
def bcld(name,fn):
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://www.numera360.com/"},{"@type":"ListItem","position":2,"name":"Tax hub","item":"https://www.numera360.com/tax-hub.html"},{"@type":"ListItem","position":3,"name":name,"item":"https://www.numera360.com/"+fn}]})+'</script>'
DISC='<p class="disclaimer">This page is a general summary for information only. It is not tax or legal advice. Check the linked IRD, ROC or Gazette source before you act, or <a href="contact.html#quote">ask Numera 360</a>.</p>'

# ---------------- HUB ----------------
cards=[('tax-calculator.html','Tax calculator','Sri Lanka income tax (2024/25 to 2026/27) and VAT, plus 15 other countries.'),
('invoice-generator.html','Invoices and quotations','Create a Sri Lanka VAT tax invoice, a simple invoice or a quotation. Print or save as PDF.'),
('tax-calendar.html','Tax calendar','APIT, WHT, VAT, SSCL, EPF, ETF and income tax due dates, with the next ones highlighted.'),
('how-to-pay-tax.html','How to pay tax','Where and how to pay IRD taxes, with tax type codes and period code examples.'),
('tax-updates.html','Gazettes and notices','Acts, gazettes and notices from IRD, ROC and the Labour Department, with sources.')]
body=f'''<section class="page-hero"><div class="container"><h1>Sri Lanka tax tools and updates</h1><p>Free tools and plain-English updates from Numera 360, accountants in Homagama, Sri Lanka.</p></div></section>
{bc('Tax hub','tax-hub.html')}
<section><div class="container"><div class="hub-grid">
'''+''.join(f'<a class="hub-card" href="{h}"><h2>{t}</h2><p>{d}</p><span class="go">Open</span></a>' for h,t,d in cards)+f'''
</div>{DISC}</div></section>
<section class="cta-band"><div class="container cta-inner"><div><h2>Need this done for you?</h2><p>Numera 360 handles income tax, VAT, SSCL, payroll filings and company registration in Sri Lanka.</p></div><div class="cta-actions"><a href="contact.html#quote" class="btn">Request a quotation</a></div></div></section>'''
page('tax-hub.html','Sri Lanka Tax Hub: Calculator, Calendar, How to Pay Tax & Gazettes | Numera 360','Free Sri Lanka tax tools: income tax and VAT calculator, tax calendar, how to pay IRD taxes, invoice and quotation generator, and gazette and notice updates.',body,bcld('Tax hub','tax-hub.html').replace(',{"@type": "ListItem", "position": 3','')) if False else None
page('tax-hub.html','Sri Lanka Tax Hub: Calculator, Calendar, How to Pay Tax & Gazettes | Numera 360','Free Sri Lanka tax tools: income tax and VAT calculator, tax calendar, how to pay IRD taxes, invoice and quotation generator, and gazette and notice updates.',body.replace(bc('Tax hub','tax-hub.html'),'<nav class="breadcrumb" aria-label="Breadcrumb"><div class="container"><ol><li><a href="index.html">Home</a></li><li class="sep">/</li><li aria-current="page">Tax hub</li></ol></div></nav>'))

# ---------------- UPDATES ----------------
items=json.load(open('data/updates.json',encoding='utf-8'))
idx=json.load(open('data/sheet-index.json',encoding='utf-8'))['values'][1:]
import importlib.util,sys
sys.path.insert(0,'scripts')
BAD=re.compile(r"(Do not|do not|our guess|this run|Numera|could not be|not read\b|not yet read|with the team|their category|NOTE:|ask the team|conflicts with|unverified|Check against|Tell customers|tell customers|Only the title|unconfirmed|was read|most likely|checked on|not checked)")
def clean(t):
    parts=SPLIT((t or '').strip())
    return re.sub(r'\s*\|\s*',' ',' '.join(p for p in parts if not BAD.search(p))).strip()
def links(t): return [u.strip() for u in re.split(r'\s*;\s*|\s+\|\s+',t or '') if u.strip().startswith('http')]
def host(u): return re.sub(r'^https?://(www\.)?','',u).split('/')[0]
def srclinks(l): return ' '.join(f'<a href="{E(u)}" target="_blank" rel="noopener">{E(host(u))}</a>' for u in l[:3])
summ=[]
for r in idx:
    r=r+['']*7
    topic,auth,inst,last,tell,src=[c.strip() for c in r[:6]]
    first=tell.split(' | ')[0]
    t=' '.join(SPLIT(clean(first))[:3])
    if not topic or not t: continue
    last=last.split(';')[0].strip()
    summ.append(f'<article class="sum-card"><div class="sum-top"><h3>{E(topic)}</h3><span class="auth">{E(auth)}</span></div><p>{E(t)}</p><p class="meta">Latest: {E(last)}</p><p class="src">{srclinks(links(src))}</p></article>')
from collections import OrderedDict
groups=OrderedDict()
for i in items: groups.setdefault((i['auth'],i['topic']),[]).append(i)
reg=''
for (auth,topic),L in groups.items():
    rows=''
    for i in L:
        says=E(i['says']) or 'See the source for details.'
        meta=' · '.join(x for x in [i['date'],('Effective: '+i['eff']) if i['eff'] else ''] if x)
        meta=re.sub(r' · ',', ',meta) if False else meta
        rows+=f'<li class="upd {i["cls"]}" data-kind="{i["kind"]}"><div class="upd-head"><strong>{E(i["inst"])}</strong>{(" <span class=num>"+E(i["num"])+"</span>") if i["num"] else ""}<span class="badge {i["cls"]}">{E(i["lab"])}</span></div><p>{says}</p><p class="meta">{E(meta)}</p><p class="src">{srclinks(i["src"])}</p></li>'
    reg+=f'<details class="topic" data-auth="{auth}"><summary><span>{E(topic)}</span><span class="auth">{auth}</span><span class="cnt">{len(L)}</span></summary><ul class="upd-list">{rows}</ul></details>\n'
body=f'''<section class="page-hero"><div class="container"><h1>Sri Lanka tax gazettes and notices</h1><p>Acts, gazettes and notices from IRD, ROC and the Labour Department that affect tax, payroll and company compliance. Last updated 22 December 2026.</p></div></section>
{bc('Gazettes and notices','tax-updates.html')}
<section><div class="container">
<h2>Where things stand</h2>
<div class="sum-grid">{''.join(summ)}</div>
{DISC}
</div></section>
<section style="background:#fff;border-top:1px solid var(--line)"><div class="container">
<h2>Full register</h2>
<div class="reg-tools">
  <div class="chips" role="group" aria-label="Filter by authority"><button type="button" class="chip on" data-f="all">All</button><button type="button" class="chip" data-f="IRD">IRD (tax)</button><button type="button" class="chip" data-f="ROC">ROC (companies)</button><button type="button" class="chip" data-f="Labour">Labour (EPF, ETF, wages)</button></div>
  <label class="chk"><input type="checkbox" id="official" /> Hide proposals and news reports</label>
  <input type="search" id="q" placeholder="Search, for example VAT, TIN, gratuity" aria-label="Search updates" />
</div>
<p id="count" class="meta" aria-live="polite"></p>
{reg}
</div></section>
<section class="cta-band"><div class="container cta-inner"><div><h2>Not sure what applies to your business?</h2><p>Tell us what you do and we will confirm the rules, deadlines and filings that apply.</p></div><div class="cta-actions"><a href="contact.html#quote" class="btn">Ask Numera 360</a></div></div></section>'''
page('tax-updates.html','Sri Lanka Tax Gazettes & Notices 2026: IRD, ROC, Labour Updates | Numera 360','Acts, gazettes and notices from the Inland Revenue Department, Registrar of Companies and Labour Department: income tax, VAT, SSCL, TIN, BO forms, EPF, ETF and minimum wage.',body,bcld('Gazettes and notices','tax-updates.html'),'<script src="tax-updates.js" defer></script>')

# ---------------- CALENDAR ----------------
rules=[
("APIT, AIT and WHT","Income tax withheld from salaries and payments","15th of the following month","IRD notices"),
("VAT payment","Monthly VAT filers","20th of the following month","IRD notices"),
("VAT return","Monthly VAT filers, filed online","Last day of the following month","IRD notices"),
("VAT on financial services","Financial institutions","20th of the following month","IRD notices"),
("SSCL","Social Security Contribution Levy","20th of the following month","IRD notices"),
("EPF","Employer 12% plus employee 8%","Last working day of the following month","Labour Department"),
("ETF","Employer 3%, paid electronically if 15 or more employees","Last day of the following month","ETF Board"),
]
yearly=[
("Income tax instalment","Quarterly instalments for the year of assessment","15 Aug, 15 Nov, 15 Feb and 15 May"),
("Balance income tax","Final payment for the year of assessment that ended on 31 March","30 September"),
("Income tax return","Return for the year of assessment that ended on 31 March","30 November"),
("Capital gains tax","Pay and file after a gain arises","Within 30 days after the end of the month the gain arose"),
("Gratuity","After service ends, where the Act applies","Within 30 days after service ends"),
]
tr=''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a,b,c,d in rules)
yr=''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a,b,c in yearly)
body=f'''<section class="page-hero"><div class="container"><h1>Sri Lanka tax calendar</h1><p>Monthly and yearly due dates for IRD taxes, EPF and ETF, with the next deadlines worked out for you.</p></div></section>
{bc('Tax calendar','tax-calendar.html')}
<section><div class="container">
<h2>Coming up</h2>
<p class="meta">Calculated from today's date. If a date falls on a weekend or public holiday, pay before it. IRD has told taxpayers to pay online or early when a due date is a Sunday.</p>
<ul class="upcoming" id="upcoming"><li>Loading the next due dates…</li></ul>
<noscript><p>Turn on JavaScript to see the next due dates, or use the tables below.</p></noscript>
</div></section>
<section style="background:#fff;border-top:1px solid var(--line)"><div class="container">
<h2>Every month</h2>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th>What</th><th>Who</th><th>Due</th><th>Source</th></tr></thead><tbody>{tr}</tbody></table></div>
<p class="meta">Example: tax withheld in November is due by 15 December. VAT for November is paid by 20 December and the return is filed by 31 December.</p>
<h2>Every year</h2>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th>What</th><th>Details</th><th>Due</th></tr></thead><tbody>{yr}</tbody></table></div>
<p class="meta">The IRD gave a grace period to 14 December 2026 for 2025/26 returns after RAMIS congestion. It has ended and the IRD has not announced another one. Dates here come from the Inland Revenue Act, the IRD Tax Calendar and IRD notices, so confirm against the latest IRD notice.</p>
{DISC}
<p><a href="how-to-pay-tax.html" class="btn-send" style="display:inline-block;width:auto">How to pay these taxes</a></p>
</div></section>
<section class="cta-band"><div class="container cta-inner"><div><h2>Never miss a filing date</h2><p>Numera 360 prepares and files VAT, SSCL, APIT, EPF and ETF returns on time, every month.</p></div><div class="cta-actions"><a href="contact.html#quote" class="btn">Request a quotation</a></div></div></section>'''
page('tax-calendar.html','Sri Lanka Tax Calendar 2026/27: APIT, WHT, VAT, SSCL, EPF, ETF Due Dates | Numera 360','Sri Lanka tax due dates: APIT and WHT on the 15th, VAT and SSCL on the 20th, VAT returns, EPF, ETF, income tax instalments, balance tax and returns. With the next deadlines.',body,bcld('Tax calendar','tax-calendar.html'),'<script src="tax-calendar.js" defer></script>')

# ---------------- HOW TO PAY ----------------
codes=[("VAT","70"),("VAT on financial services","75"),("SSCL","32"),("AIT/WHT on interest","43"),("AIT/WHT on fees and other payments","44"),("APIT","03")]
ct=''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a,b in codes)
ex=[("VAT","Oct 2026","26410","Return period code 2641"),("VAT","Nov 2026","26420","Return period code 2642"),("VAT on financial services","Oct 2026","26100","—"),("VAT on financial services","Nov 2026","26110","—"),("SSCL","Oct 2026","26401","—"),("SSCL","Nov 2026","26402","—"),("APIT, AIT and WHT","Nov 2026","26110","—")]
et=''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a,b,c,d in ex)
faq=[("Where can I pay IRD taxes?","Pay through the IRD Online Tax Payment Platform (OTPP) in e-Services. APIT can also be paid at any Bank of Ceylon branch and AIT/WHT at any People's Bank branch, as stated in IRD notices."),
("What do I need to pay at a bank branch?","A Deposit Identification Number (DIN) generated in IRD e-Services. A bank draft or pay order that is realised after the due date counts as a late payment."),
("What happens if I pay late?","Late payment attracts penalties. The exact amount depends on the tax type, so check the Inland Revenue Act or the IRD notice for that tax."),
("What if the due date is a Sunday?","IRD notices advise paying online or before the due date. November 2026 VAT and SSCL were due on Sunday 20 December 2026, with online payment unavailable during scheduled portal maintenance.")]
faqld='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]})+'</script>'
fh=''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in faq)
body=f'''<section class="page-hero"><div class="container"><h1>How to pay tax in Sri Lanka</h1><p>Where to pay IRD taxes, which tax type and period codes to use, and what to do when a due date falls on a weekend.</p></div></section>
{bc('How to pay tax','how-to-pay-tax.html')}
<section><div class="container narrow">
<h2>Steps</h2>
<ol class="steps-list">
<li><h3>Find the tax type and the period</h3><p>For example VAT for November 2026, or APIT for November 2026. Each IRD monthly notice lists the tax type code and the period code to use.</p></li>
<li><h3>Sign in to IRD e-Services</h3><p>Use your TIN and e-Services login on the IRD website (ird.gov.lk). Returns for VAT are filed online here.</p></li>
<li><h3>Pay online or at a bank</h3><p>Pay through the Online Tax Payment Platform (OTPP). To pay at a branch, generate a Deposit Identification Number (DIN) in e-Services first. APIT is paid at Bank of Ceylon branches and AIT/WHT at People's Bank branches, according to IRD notices.</p></li>
<li><h3>Check the date</h3><p>Payment must reach IRD by the due date. See the <a href="tax-calendar.html">tax calendar</a>. A bank draft or pay order that is realised after the due date counts as late.</p></li>
<li><h3>Keep the receipt</h3><p>Keep the payment confirmation with your records for the return and for any IRD query.</p></li>
</ol>
<h2>Tax type codes</h2>
<p>These codes appear in IRD payment notices.</p>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Tax</th><th>Tax type code</th></tr></thead><tbody>{ct}</tbody></table></div>
<h2>Period code examples</h2>
<p>The period code changes every month. These are the codes IRD printed on its 2026 notices. Always copy the code from the current IRD notice or your e-Services account.</p>
<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Tax</th><th>Period</th><th>Payment period code</th><th>Note</th></tr></thead><tbody>{et}</tbody></table></div>
<h2>Questions</h2>
<div class="faq-list">{fh}</div>
<p class="meta">IRD hotline: 1944. Portal maintenance can block online payment, so pay early near the due date.</p>
{DISC}
</div></section>
<section class="cta-band"><div class="container cta-inner"><div><h2>Want us to handle the payments and filings?</h2><p>Numera 360 files and pays VAT, SSCL, APIT and income tax for businesses in Sri Lanka.</p></div><div class="cta-actions"><a href="contact.html#quote" class="btn">Request a quotation</a></div></div></section>'''
page('how-to-pay-tax.html','How to Pay Tax in Sri Lanka: IRD Tax Type & Period Codes, OTPP, DIN | Numera 360','How to pay IRD taxes in Sri Lanka: online through OTPP or at the bank, with tax type codes for VAT, SSCL, APIT and WHT, period code examples and due date rules.',body,bcld('How to pay tax','how-to-pay-tax.html')+'\n'+faqld)
print('built')
