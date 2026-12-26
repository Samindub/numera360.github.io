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
    return h.replace('<a href="resources.html">Resources</a>',f'<a href="resources.html" class="active">Resources</a>')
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
<main id="main">
{body}
</main>
{FOOTER}
{SCRIPTS}
{extra_js}
</body>
</html>
'''
    open(fn,'w',encoding='utf-8').write(s)
def bc(name,fn):
    return f'<nav class="breadcrumb" aria-label="Breadcrumb"><div class="container"><ol><li><a href="index.html">Home</a></li><li class="sep">/</li><li><a href="resources.html">Resources</a></li><li class="sep">/</li><li aria-current="page">{E(name)}</li></ol></div></nav>'
def bcld(name,fn):
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://www.numera360.com/"},{"@type":"ListItem","position":2,"name":"Resources","item":"https://www.numera360.com/resources.html"},{"@type":"ListItem","position":3,"name":name,"item":"https://www.numera360.com/"+fn}]})+'</script>'
DISC='<p class="disclaimer">This page is a general summary for information only. It is not tax or legal advice. Check the linked IRD, ROC or Gazette source before you act, or <a href="contact.html#quote">ask Numera 360</a>.</p>'

# ---------------- HUB ----------------
CATS=[('Calculators','Work out the numbers',[('tax-calculator.html','Income tax and VAT calculator','Sri Lanka income tax for 2024/25 to 2026/27 and VAT, plus 15 other countries.'),('payroll-calculators.html','Salary, APIT, EPF and gratuity','Monthly APIT and net pay, employer EPF and ETF cost, and gratuity.')]),
('Documents','Create and print',[('invoice-generator.html','Invoice and quotation generator','Make a Sri Lanka VAT tax invoice, a simple invoice or a quotation. Print or save as PDF.')]),
('Pay and file','Never miss a deadline',[('tax-calendar.html','Tax calendar and reminders','Every APIT, WHT, VAT, SSCL, EPF, ETF and income tax date. Add them to your phone calendar.'),('tax-payment-helper.html','Payment code helper','Pick a tax and month to get the tax type code, period code and due date for your paying-in slip.'),('how-to-pay-tax.html','How to pay tax','Where and how to pay IRD taxes online or at the bank.')]),
('Learn','Stay up to date',[('tax-faq.html','Sri Lanka tax FAQ','Short answers on VAT, SSCL, TIN, APIT, EPF, ETF, gratuity and BO forms.'),('tax-updates.html','Gazettes and notices','Acts, gazettes and notices from IRD, ROC and the Labour Department, with sources.')])]
secs=''
for i,(nm,sub,items) in enumerate(CATS):
    secs+=f'<section class="rs-cat"{" style=\"background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)\"" if i%2 else ""}><div class="container"><div class="rs-head"><h2>{nm}</h2><p>{sub}</p></div><div class="hub-grid">'+''.join(f'<a class="hub-card reveal" href="{h}"><h3>{t}</h3><p>{d}</p><span class="go">Open</span></a>' for h,t,d in items)+'</div></div></section>'
body=f'''<section class="page-hero"><div class="container"><h1>Free resources for Sri Lankan businesses</h1><p>Calculators, invoice and quotation maker, tax deadlines, payment codes and plain-English updates from Numera 360, accountants in Homagama.</p></div></section>
<nav class="breadcrumb" aria-label="Breadcrumb"><div class="container"><ol><li><a href="index.html">Home</a></li><li class="sep">/</li><li aria-current="page">Resources</li></ol></div></nav>
'''+secs+f'''
<section><div class="container">{DISC}</div></section>
<section class="cta-band"><div class="container cta-inner"><div><h2>Want deadline reminders on WhatsApp?</h2><p>Message us once and we will remind you before APIT, VAT, SSCL, EPF and ETF dates. Or let Numera 360 handle the filings.</p></div><div class="cta-actions"><a href="https://wa.me/94717071829?text=Please%20remind%20me%20of%20Sri%20Lanka%20tax%20deadlines" class="btn" target="_blank" rel="noopener">Get reminders</a><a href="contact.html#quote" class="btn btn-ghost">Request a quotation</a></div></div></section>'''
ld=json.dumps({"@context":"https://schema.org","@type":"CollectionPage","name":"Free resources for Sri Lankan businesses","url":"https://www.numera360.com/resources.html","hasPart":[{"@type":"WebPage","name":t,"url":"https://www.numera360.com/"+h} for _,_,it in CATS for h,t,d in it]})
page('resources.html','Free Sri Lanka Tax & Business Resources | Numera 360','Free Sri Lanka calculators, invoice and quotation generator, tax calendar, IRD payment code helper, tax FAQ and gazette updates from Numera 360.',body,'<script type="application/ld+json">'+ld+'</script>')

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
page('tax-updates.html','Sri Lanka Tax Gazettes & Notices | Numera 360','Acts, gazettes and notices from IRD, the Registrar of Companies and the Labour Department: income tax, VAT, SSCL, TIN, BO forms, EPF, ETF.',body,bcld('Gazettes and notices','tax-updates.html'),'<script src="tax-updates.js" defer></script>')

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
<p><a class="btn" href="sri-lanka-tax-deadlines.ics" download>Add all deadlines to your calendar (.ics)</a></p>
<p class="meta">Works with Google Calendar, Apple Calendar and Outlook. Each deadline repeats and reminds you 2 days before. Prefer WhatsApp? <a href="https://wa.me/94717071829?text=Please%20remind%20me%20of%20Sri%20Lanka%20tax%20deadlines" target="_blank" rel="noopener">Ask Numera 360 to remind you</a>.</p>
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
page('tax-calendar.html','Sri Lanka Tax Calendar 2026/27 | Numera 360','Sri Lanka tax due dates: APIT and WHT on the 15th, VAT and SSCL on the 20th, EPF, ETF, income tax instalments and returns, with the next deadlines.',body,bcld('Tax calendar','tax-calendar.html'),'<script src="tax-calendar.js" defer></script>')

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
page('how-to-pay-tax.html','How to Pay Tax in Sri Lanka (IRD Codes) | Numera 360','How to pay IRD taxes in Sri Lanka online (OTPP) or at the bank, with tax type codes, period codes and the DIN for VAT, SSCL, APIT and WHT.',body,bcld('How to pay tax','how-to-pay-tax.html')+'\n'+faqld+'\n<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"HowTo","name":"How to pay IRD taxes in Sri Lanka","step":[{"@type":"HowToStep","name":"Find the codes","text":"Use the payment code helper to get the tax type code, payment period code and payment category S.","url":"https://www.numera360.com/tax-payment-helper.html"},{"@type":"HowToStep","name":"Get a DIN","text":"Generate a Document Identification Number in IRD e-Services or call 011 213 4780 if you pay at a bank."},{"@type":"HowToStep","name":"Pay","text":"Pay online through the Online Tax Payment Platform or at the bank named for your tax, on or before the due date."}]})+'</script>')
print('built')


# ================= PAYMENT HELPER =================
body=f"""<section class="page-hero"><div class="container"><h1>IRD payment code helper</h1><p>Pick the tax and the month. Get the tax type code, payment period code, due date and the fields to fill on the paying-in slip or in the online payment platform.</p></div></section>
{bc('Payment code helper','tax-payment-helper.html')}
<section class="ph"><div class="container ph-grid">
<form id="ph-form" class="dg-form" onsubmit="return false">
  <fieldset><legend>What are you paying?</legend>
    <label for="ph-tax">Tax</label>
    <select id="ph-tax">
      <option value="apit">APIT (tax withheld from salaries)</option>
      <option value="wht-int">AIT/WHT on interest</option>
      <option value="wht-fee">AIT/WHT on fees and other payments</option>
      <option value="vat">VAT</option>
      <option value="vatfs">VAT on financial services</option>
      <option value="sscl">SSCL</option>
    </select>
    <div class="row2"><div><label for="ph-m">Tax period month</label><select id="ph-m"></select></div><div><label for="ph-y">Year</label><select id="ph-y"></select></div></div>
    <p class="hint">Choose the month the tax relates to. Tax for November is paid in December.</p>
  </fieldset>
</form>
<div id="ph-out" class="ph-out" aria-live="polite"></div>
</div></section>
<section style="background:#fff;border-top:1px solid var(--line)"><div class="container narrow">
<h2>Filling the paying-in slip</h2>
<ol class="steps-list">
<li><h3>Get a DIN</h3><p>If you pay at a bank branch, generate a Document Identification Number in IRD e-Services, or call 011 213 4780. Write it in the Payment Voucher Number field on the slip.</p></li>
<li><h3>Enter the codes above</h3><p>Tax type code, payment period code and payment category S, then your TIN and the amount.</p></li>
<li><h3>Or pay online</h3><p>In the Online Tax Payment Platform (OTPP), enter your TIN, the taxable period, the tax type and the payment type, then search IRD details. IRD returns the voucher values for you.</p></li>
</ol>
<h2>Income tax payments</h2>
<p>Income tax uses these tax type codes: corporate income tax 02, individual income tax 05, partnership income tax 09. The payment period code depends on the instalment or the final payment, so copy it from the IRD notice. For example, IRD used 25260 for the final payment for the 2025/26 year of assessment.</p>
{DISC}
<p class="meta">Codes follow the pattern in IRD notices for 2025 and 2026. IRD can change a code, so check the current IRD notice before you pay.</p>
</div></section>
<section class="cta-band"><div class="container cta-inner"><div><h2>Skip the paperwork</h2><p>Numera 360 prepares the filings and payments for VAT, SSCL, APIT and income tax.</p></div><div class="cta-actions"><a href="contact.html#quote" class="btn">Request a quotation</a></div></div></section>"""
wa=json.dumps({"@context":"https://schema.org","@type":"WebApplication","name":"IRD payment code helper","url":"https://www.numera360.com/tax-payment-helper.html","applicationCategory":"BusinessApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"LKR"},"provider":{"@id":"https://www.numera360.com/#organization"}})
page('tax-payment-helper.html','IRD Payment Code Helper: Tax & Period Codes | Numera 360','Get the Sri Lanka IRD tax type code, payment period code and due date for APIT, WHT, VAT, VAT on financial services and SSCL payments.',body,bcld('Payment code helper','tax-payment-helper.html')+'<script type="application/ld+json">'+wa+'</script>','<script src="payment-helper.js" defer></script>')

# ================= PAYROLL CALCULATORS =================
body=f"""<section class="page-hero"><div class="container"><h1>Sri Lanka salary, APIT, EPF and gratuity calculators</h1><p>Work out monthly APIT and take-home pay, the employer cost of EPF and ETF, and gratuity.</p></div></section>
{bc('Salary, APIT, EPF and gratuity','payroll-calculators.html')}
<section class="ph"><div class="container">
<div class="tabs" role="tablist"><button role="tab" class="chip on" data-t="pay" aria-selected="true">Salary and APIT</button><button role="tab" class="chip" data-t="grat" aria-selected="false">Gratuity</button></div>
<div class="ph-grid">
<form id="pc-form" class="dg-form" onsubmit="return false">
 <div data-p="pay">
  <fieldset><legend>Monthly pay</legend>
    <label for="p-year">Year of assessment</label><select id="p-year"><option value="2026/27">2026/27</option><option value="2025/26">2025/26</option><option value="2024/25">2024/25</option></select>
    <label for="p-basic">Total monthly earnings (LKR)</label><input id="p-basic" type="number" min="0" step="any" placeholder="e.g. 250000" />
    <label for="p-other">Other deductions (loans, advances)</label><input id="p-other" type="number" min="0" step="any" value="0" />
    <p class="hint">Earnings include basic pay, allowances and other taxable pay for the month. This assumes a resident employee and the same pay every month.</p>
  </fieldset>
 </div>
 <div data-p="grat" hidden>
  <fieldset><legend>Gratuity</legend>
    <label for="g-type">Pay type</label><select id="g-type"><option value="m">Monthly-rated</option><option value="d">Daily or other rate</option></select>
    <label for="g-wage" id="g-wl">Last drawn monthly wage (LKR)</label><input id="g-wage" type="number" min="0" step="any" />
    <label for="g-years">Completed years of service</label><input id="g-years" type="number" min="0" step="1" />
    <label for="g-emp">Workmen employed in the last 12 months</label><input id="g-emp" type="number" min="0" step="1" value="15" />
  </fieldset>
 </div>
</form>
<div id="pc-out" class="ph-out" aria-live="polite"></div>
</div>
{DISC}
</div></section>
<section class="cta-band"><div class="container cta-inner"><div><h2>Need payroll done properly?</h2><p>Numera 360 runs monthly payroll with EPF, ETF and APIT filings.</p></div><div class="cta-actions"><a href="contact.html#quote" class="btn">Request a quotation</a></div></div></section>"""
wa=json.dumps({"@context":"https://schema.org","@type":"WebApplication","name":"Sri Lanka salary, APIT, EPF and gratuity calculator","url":"https://www.numera360.com/payroll-calculators.html","applicationCategory":"BusinessApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"LKR"},"provider":{"@id":"https://www.numera360.com/#organization"}})
page('payroll-calculators.html','APIT, EPF, ETF & Gratuity Calculator Sri Lanka | Numera 360','Free Sri Lanka salary calculator: monthly APIT, EPF 8% and 12%, ETF 3%, net pay and gratuity for monthly-rated and daily-rated workers.',body,bcld('Salary, APIT, EPF and gratuity','payroll-calculators.html')+'<script type="application/ld+json">'+wa+'</script>','<script src="payroll-calc.js" defer></script>')

# ================= TAX FAQ =================
FQ=[
("What is the VAT rate in Sri Lanka?","The standard VAT rate is 18% (since 1 January 2024). VAT on financial services is 20.5% for periods from 1 July 2026."),
("When are VAT payments and returns due in Sri Lanka?","For monthly filers, VAT is paid by the 20th of the following month and the return is filed online by the last day of the following month. For example, November VAT is paid by 20 December and the return is filed by 31 December."),
("When are APIT, AIT and WHT due?","APIT, AIT and WHT withheld in a month are due by the 15th of the following month."),
("What are the Sri Lanka income tax rates for individuals?","For 2025/26 and 2026/27, the first Rs. 1,800,000 of income a year (Rs. 150,000 a month) is tax-free. Then 6% on the next Rs. 1,000,000, 18% on the next Rs. 500,000, 24% on the next Rs. 500,000, 30% on the next Rs. 500,000, and 36% on the balance. The 2027 Budget proposes changes, but they are not law until Parliament passes them."),
("When is the income tax return due?","The return for a year of assessment (1 April to 31 March) is due on 30 November after it ends. The return for 2025/26 was due on 30 November 2026. The IRD grace period to 14 December 2026 has ended."),
("What are the income tax payment dates?","Quarterly instalments are due on 15 August, 15 November, 15 February and 15 May. The balance for the year is due by 30 September after the year of assessment ends."),
("What are the EPF and ETF rates and due dates?","The employer pays 12% and the employee 8% of total monthly earnings to the EPF, due by the last working day of the following month. The employer pays 3% to the ETF by the last day of the following month, and the employee pays nothing."),
("What is the minimum wage in Sri Lanka?","From 1 January 2026 the national minimum wage is Rs. 30,000 a month or Rs. 1,200 a day. Some trades have higher Wages Board minimums."),
("Who gets gratuity and how is it calculated?","Gratuity is payable when the worker has completed 5 years of service and the employer had 15 or more workmen in the previous 12 months. Monthly-rated workers get half a month's last drawn wage for each completed year. Other workers get 14 days' wage for each year. It is payable within 30 days after service ends."),
("What is the capital gains tax rate?","From 3 June 2026 capital gains tax is 15% for individuals and partnerships, and 30% for trusts, unit trusts, mutual funds and NGOs. Pay and file within 30 days after the end of the month the gain arose."),
("Who must register for a TIN now?","Gazette Extraordinary No. 2518/27 of 11 December 2026 replaced the rule that every resident aged 18 or over must register, with a list of categories. People who must file an income tax return, and companies, still must register. Check your situation with the IRD or an accountant."),
("What is the SSCL registration threshold?","From 1 July 2026 the SSCL registration threshold is Rs. 9 million a quarter or Rs. 36 million over four quarters. Register within 15 days. SSCL is paid by the 20th of the following month."),
("What are Beneficial Ownership (BO) forms?","Companies must disclose beneficial owners who hold 10% or more or have effective control, using forms BO1 to BO7 filed with the Registrar of Companies. The ROC BO submission deadline of 21 October 2026 has passed."),
("How much does the Registrar of Companies charge for the annual return?","The annual return filing fee is Rs. 7,900 excluding VAT, under the Companies (Fees) Orders gazetted on 6 July 2026."),
("How do I pay tax to the IRD?","Pay through the Online Tax Payment Platform (OTPP), or at a bank branch with a DIN from IRD e-Services. See the payment code helper for the tax type and payment period codes."),
]
fq=''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in FQ)
fld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FQ]})
body=f"""<section class="page-hero"><div class="container"><h1>Sri Lanka tax FAQ</h1><p>Short answers on VAT, SSCL, TIN, APIT, income tax, EPF, ETF, gratuity and BO forms. Checked on 22 December 2026.</p></div></section>
{bc('Sri Lanka tax FAQ','tax-faq.html')}
<section><div class="container narrow"><div class="faq-list">{fq}</div>
{DISC}
<p><a href="tax-updates.html">See the gazettes and notices behind these answers</a>, or use the <a href="tax-calendar.html">tax calendar</a>.</p></div></section>
<section class="cta-band"><div class="container cta-inner"><div><h2>Have a question that is not here?</h2><p>Ask Numera 360. We answer tax, VAT, payroll and registration questions for Sri Lankan businesses.</p></div><div class="cta-actions"><a href="contact.html#quote" class="btn">Ask Numera 360</a></div></div></section>"""
page('tax-faq.html','Sri Lanka Tax FAQ: VAT, APIT, EPF, ETF, TIN | Numera 360','Answers on Sri Lanka VAT, APIT, income tax rates, return and payment deadlines, EPF, ETF, gratuity, capital gains tax, TIN and BO forms.',body,bcld('Sri Lanka tax FAQ','tax-faq.html')+'<script type="application/ld+json">'+fld+'</script>')
print('more built')
import os, runpy
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'clean_urls.py'))

import runpy,os
runpy.run_path(os.path.join('scripts','split_updates.py'))
