#!/usr/bin/env python3
"""Builds the brief-driven pages (home, services, category pages, global, industries, insights, about) and shared nav/footer.
Run order: build_site.py, then build_updates.py, then build_pages.py."""
import re,json,html,glob,math,os,sys
sys.path.insert(0,os.path.dirname(__file__))
from site_content import *
E=html.escape
SITE='https://www.numera360.com'
def ld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False)+'</script>'

# ---------- shared nav + footer ----------
def NAV(active):
    def a(href,label,key=None):
        return f'<a href="{href}"{" class=\"active\"" if active==(key or label) else ""}>{label}</a>'
    svc=''.join(f'<a href="{c["slug"]}.html">{E(c["name"] if c["slug"]!="company-incorporation-sri-lanka" else "Company incorporation (Sri Lanka)")}</a>' for c in CATS)
    chev='<svg viewBox="0 0 12 8" width="10" height="7" aria-hidden="true"><path d="M1 1l5 5 5-5" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'
    return f'''<nav class="site-nav" aria-label="Primary">
      {a("index.html","Home")}
      <div class="nav-dd">
        {a("services.html","Services")}
        <button type="button" class="dd-btn" aria-label="Show services menu" aria-expanded="false">{chev}</button>
        <div class="dd-menu">
          <a class="dd-all" href="services.html">All services</a>
          <span class="dd-h">Services</span>
          {svc}
          <span class="dd-h">More</span>
          <a href="global-support.html">Global accounting support</a>
          <a href="industries.html">Industries we support</a>
        </div>
      </div>
      <div class="nav-dd">
        <a href="resources.html"{" class=\"active\"" if active=="Resources" else ""}>Resources</a>
        <button type="button" class="dd-btn" aria-label="Show resources menu" aria-expanded="false">{chev}</button>
        <div class="dd-menu">
          <a class="dd-all" href="resources.html">All free resources</a>
          <span class="dd-h">Calculators</span>
          <a href="tax-calculator.html">Income tax and VAT</a>
          <a href="payroll-calculators.html">Salary, APIT, EPF, gratuity</a>
          <span class="dd-h">Documents</span>
          <a href="invoice-generator.html">Invoice and quotation</a>
          <span class="dd-h">Pay and file</span>
          <a href="tax-calendar.html">Tax calendar and reminders</a>
          <a href="tax-payment-helper.html">Payment code helper</a>
          <a href="how-to-pay-tax.html">How to pay tax</a>
          <span class="dd-h">Learn</span>
          <a href="tax-faq.html">Sri Lanka tax FAQ</a>
          <a href="tax-updates.html">Gazettes and notices</a>
        </div>
      </div>
      {a("insights.html","Insights")}
      {a("about.html","About")}
      {a("contact.html","Contact")}
      <a href="contact.html#quote" class="nav-cta">Request a quote</a>
    </nav>'''
ACTIVE={'index':'Home','about':'About','contact':'Contact','insights':'Insights','services':'Services','global-support':'Services','industries':'Services'}
for c in CATS: ACTIVE[c['slug']]='Services'
for a_ in ARTICLES: ACTIVE[a_['slug']]='Insights'
def active_for(fn):
    k=fn[:-5]
    return ACTIVE.get(k,'Resources')

old_about=open('about.html',encoding='utf-8').read()
FOOT=re.search(r'<footer class="site-footer">.*?</footer>',old_about,re.S).group(0)
FOOT=re.sub(r'<p style="font-size:14\.5px;max-width:320px">.*?</p>',f'<p style="font-size:14.5px;max-width:320px">Professional accounting, tax, payroll and business support for local and international businesses.</p><p class="tagline">{TAG}</p>',FOOT,count=1,flags=re.S)
FOOT=re.sub(r'<div class="footer-col"><h4>Company</h4>.*?</ul></div>','<div class="footer-col"><h4>Company</h4><ul><li><a href="index.html">Home</a></li><li><a href="about.html">About</a></li><li><a href="services.html">Services</a></li><li><a href="global-support.html">Global support</a></li><li><a href="industries.html">Industries</a></li><li><a href="insights.html">Insights</a></li><li><a href="contact.html">Contact</a></li></ul></div>',FOOT,count=1,flags=re.S)
FOOT=FOOT.replace('<div class="copyright"><div class="container">© <span id="year"></span> Numera 360 Private Limited.</div></div>','<div class="copyright"><div class="container">© <span id="year"></span> Numera 360 Private Limited. '+TAG+'.</div></div>')
if 'class="tagline"' not in FOOT or 'global-support.html' not in FOOT: print('WARN footer patch incomplete')
# apply to all existing pages
for f in glob.glob('*.html'):
    s=open(f,encoding='utf-8').read()
    s=re.sub(r'<footer class="site-footer">.*?</footer>',lambda m:FOOT,s,count=1,flags=re.S)
    s=re.sub(r'<nav class="site-nav" aria-label="Primary">.*?</nav>',lambda m:NAV(active_for(f)),s,count=1,flags=re.S)
    open(f,'w',encoding='utf-8').write(s)

# ---------- page template ----------
HEAD_FONTS='<link rel="preconnect" href="https://fonts.googleapis.com" />\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />\n<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..800&family=Source+Serif+4:ital,opsz,wght@0,8..60,400..700;1,8..60,400&display=swap" onload="this.onload=null;this.rel=\'stylesheet\'" />\n<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..800&family=Source+Serif+4:ital,opsz,wght@0,8..60,400..700;1,8..60,400&display=swap" /></noscript>'
HEADER=lambda active:f'''<header class="site-header">
  <div class="container header-inner">
    <a class="logo" href="index.html" aria-label="Numera 360 home">
      <img src="images/logo.png" alt="Numera 360 logo" width="44" height="45" />
      <span>Numera 360</span>
    </a>
    <button class="nav-toggle" aria-label="Toggle menu" aria-expanded="false">
      <span class="nav-toggle-bar"></span><span class="nav-toggle-bar"></span><span class="nav-toggle-bar"></span>
    </button>
    {NAV(active)}
  </div>
</header>'''
SCRIPTS='<script src="script.js"></script>\n<script src="connect.js" defer></script>'
def page(fn,title,desc,body,lds='',extra_js='',css=('style','connect','inner','brief'),bodycls='inner',og=SITE+'/images/og-image.png',typ='website'):
    url=SITE+'/'+('' if fn=='index.html' else fn)
    links='\n'.join(f'<link rel="stylesheet" href="styles/{c}.css" />' for c in css)
    s=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}" />
<meta name="author" content="Numera 360 Private Limited" />
<meta name="robots" content="index,follow,max-image-preview:large" />
<link rel="canonical" href="{url}" />
<meta property="og:type" content="{typ}" />
<meta property="og:title" content="{E(title)}" />
<meta property="og:description" content="{E(desc)}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{og}" />
<meta property="og:site_name" content="Numera 360" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{E(title)}" />
<meta name="twitter:description" content="{E(desc)}" />
<meta name="twitter:image" content="{og}" />
<meta name="theme-color" content="#0a2540" />
<link rel="icon" type="image/png" href="images/logo.png" />
<link rel="apple-touch-icon" href="images/logo.png" />
{HEAD_FONTS}
{links}
{lds}
</head>
<body class="{bodycls}">
<a class="skip" href="#main">Skip to content</a>
{HEADER(active_for(fn))}
<main id="main">
{body}
</main>
{FOOT}
{SCRIPTS}
{extra_js}
</body>
</html>
'''
    open(fn,'w',encoding='utf-8').write(s)
def crumbs(trail):
    items=[('Home','')]+trail
    li=''
    for i,(n,u) in enumerate(items):
        last=i==len(items)-1
        li+=('<li aria-current="page">'+E(n)+'</li>') if last else f'<li><a href="{u or "index.html"}">{E(n)}</a></li><li class="sep">/</li>'
    nav=f'<nav class="breadcrumb" aria-label="Breadcrumb"><div class="container"><ol>{li}</ol></div></nav>'
    L=ld({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+"/"+u} for i,(n,u) in enumerate(items)]})
    return nav,L
def faq_html(qs): return '<div class="faq-list">'+''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in qs)+'</div>'
def faq_ld(qs): return ld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qs]})
ORG_REF={"@id":SITE+"/#organization"}
def cta(h='Request a quote',p='Tell us what you need and we will reply with a quotation. Accuracy and confidentiality come first.'):
    return f'<section class="cta-band"><div class="container cta-inner"><div><h2>{h}</h2><p>{p}</p></div><div class="cta-actions"><a href="contact.html#quote" class="btn btn-gold">Request a Quote</a><a href="https://wa.me/94717071829" class="btn btn-ghost-light" target="_blank" rel="noopener">Chat on WhatsApp</a></div></div></section>'
def cat_card(c,tag='a'):
    return f'<a class="cat-card" href="{c["slug"]}.html"><span class="cat-ico">{ICONS[c["icon"]]}</span><h3>{E(c["name"])}</h3><p>{E(c["short"])}</p><span class="go">Learn more</span></a>'

# ---------- category pages ----------
SVC_CATALOG=[]
for c in CATS:
    nav_,bl=crumbs([('Services','services.html'),(c['name'] if len(c['name'])<40 else 'Company Incorporation Sri Lanka',c['slug']+'.html')])
    groups=''.join(f'<div class="list-card"><h3>{E(g)}</h3><ul class="tick">'+''.join(f'<li>{E(i)}</li>' for i in items)+'</ul></div>' for g,items in c['groups'])
    rel=''.join(cat_card(next(x for x in CATS if x['slug']==r)) for r in c['related'])
    body=f'''<section class="page-hero"><div class="container"><h1>{E(c["h1"])}</h1><p>{E(c["lead"])}</p><p class="hero-act"><a class="btn btn-gold" href="contact.html#quote">Request a Quote</a></p></div></section>
{nav_}
<section><div class="container narrow-2">{''.join(f'<p class="lede">{E(p)}</p>' if i==0 else f'<p>{E(p)}</p>' for i,p in enumerate(c["intro"]))}</div></section>
<section class="band"><div class="container"><header class="section-head"><h2>What is included</h2></header><div class="list-grid">{groups}</div><p class="avail"><strong>Availability:</strong> {E(c["avail"])}</p></div></section>
<section><div class="container narrow-2"><h2>Questions</h2>{faq_html(c["faq"])}</div></section>
<section class="band"><div class="container"><header class="section-head"><h2>Related services</h2></header><div class="cat-grid cat-grid-3">{rel}</div></div></section>
{cta()}'''
    sv={"@context":"https://schema.org","@type":"Service","name":c['name'],"serviceType":c['name'],"description":c['short'],"url":f"{SITE}/{c['slug']}.html","provider":ORG_REF,"areaServed":"Sri Lanka" if c['slug']=='company-incorporation-sri-lanka' else ["Sri Lanka","International (remote)"] if c['slug']!='tax-advisory' else ["Sri Lanka","International (advisory support only)"]}
    SVC_CATALOG.append(sv)
    page(c['slug']+'.html',c['mt'],c['md'],body,bl+ld(sv)+faq_ld(c['faq']))

# ---------- services overview ----------
nav_,bl=crumbs([('Services','services.html')])
blocks=''
for i,c in enumerate(CATS):
    pills=''.join(f'<li>{E(it)}</li>' for g,items in c['groups'] for it in items)
    blocks+=f'<div class="svc-block rv-block" id="{c["slug"]}"><div class="svc-block-h"><span class="cat-ico">{ICONS[c["icon"]]}</span><div><h2><a href="{c["slug"]}.html">{E(c["name"])}</a></h2><p>{E(c["short"])}</p></div></div><ul class="pill-list">{pills}</ul><p class="avail">{E(c["avail"])} <a href="{c["slug"]}.html">Read more</a></p></div>'
sfaq=HOME_FAQ[2:5]
body=f'''<section class="page-hero"><div class="container"><h1>Accounting, Tax &amp; Business Support Services</h1><p>Five service areas, delivered for local and international businesses. Sri Lanka-specific services are clearly marked.</p><p class="hero-act"><a class="btn btn-gold" href="contact.html#quote">Request a Quote</a></p></div></section>
{nav_}
<section><div class="container">{blocks}</div></section>
<section class="band"><div class="container"><header class="section-head"><h2>Working with international clients, or in a specific industry?</h2></header><div class="cat-grid cat-grid-2">
<a class="cat-card" href="global-support.html"><span class="cat-ico">{ICONS["glb"]}</span><h3>Global Accounting &amp; Business Support</h3><p>Remote bookkeeping, accounting, reporting and advisory for businesses operating across international markets.</p><span class="go">Learn more</span></a>
<a class="cat-card" href="industries.html"><span class="cat-ico">{ICONS["adv"]}</span><h3>Industries We Support</h3><p>From construction and manufacturing to trade, distribution and professional services.</p><span class="go">Learn more</span></a></div></div></section>
<section><div class="container narrow-2"><h2>Questions about our services</h2>{faq_html(sfaq)}</div></section>
{cta()}'''
cat=ld({"@context":"https://schema.org","@type":"ItemList","name":"Numera 360 services","itemListElement":[{"@type":"ListItem","position":i+1,"item":s} for i,s in enumerate(SVC_CATALOG)]})
page('services.html','Accounting, Tax & Business Support Services | Numera 360','Bookkeeping, tax advisory, Sri Lanka company incorporation, HR and payroll, and business advisory for local and international businesses.',body,bl+cat+faq_ld(sfaq))

# ---------- global support ----------
nav_,bl=crumbs([('Services','services.html'),('Global Accounting & Business Support','global-support.html')])
GL=['Remote Bookkeeping','Accounting Support','Financial Reporting','Management Reporting','Business Advisory','Financial Data Organisation','Business Process Support','Tax Advisory Support']
gfaq=[HOME_FAQ[3],HOME_FAQ[4],('How do you work with international clients?','We work remotely and adapt our service delivery to the client\'s preferred communication channels, reporting requirements and business systems.')]
body=f'''<section class="page-hero"><div class="container"><h1>Global Accounting &amp; Business Support</h1><p>Remote accounting, bookkeeping, reporting and business support for businesses operating across international markets.</p><p class="hero-act"><a class="btn btn-gold" href="contact.html#quote">Request a Quote</a></p></div></section>
{nav_}
<section><div class="container narrow-2"><p class="lede">Numera 360 provides professional accounting, bookkeeping, financial reporting and business support services to businesses operating across international markets.</p>
<p>We work remotely with clients and adapt our service delivery to their preferred communication channels, reporting requirements and business systems.</p>
<p>Our objective is to help business owners maintain organised financial information, improve reporting visibility and focus on their core business activities while we support their financial and operational requirements.</p></div></section>
<section class="band"><div class="container"><header class="section-head"><h2>What we provide internationally</h2></header><ul class="pill-list pill-lg">{''.join(f'<li>{g}</li>' for g in GL)}</ul>
<p class="avail"><strong>Please note:</strong> country-specific tax return preparation and filing, and company incorporation, are provided in Sri Lanka only. For international clients our current tax offering is Tax Advisory Support.</p></div></section>
<section><div class="container narrow-2"><h2>Supporting businesses across borders</h2>
<p>Through long-standing professional relationships, Numera 360 has provided remote accounting and business support to clients connected with international markets, including the United States, Australia, the United Arab Emirates and Russia.</p>
<p>Our experience working with international clients has helped us develop flexible communication, remote service delivery and reporting practices to accommodate different business requirements.</p>
<p class="small">Client names and details are kept confidential.</p>
<h2>Services in Sri Lanka</h2><p>For businesses in Sri Lanka we also provide tax registration, preparation and filing, and company incorporation and company secretarial services. See <a href="tax-advisory.html">Tax &amp; Compliance</a> and <a href="company-incorporation-sri-lanka.html">Sri Lanka Company Incorporation</a>.</p>
<h2>Questions</h2>{faq_html(gfaq)}</div></section>
<section class="band"><div class="container"><header class="section-head"><h2>Related services</h2></header><div class="cat-grid cat-grid-3">{cat_card(CATS[0])}{cat_card(CATS[1])}{cat_card(CATS[4])}</div></div></section>
{cta('Working across borders?','Tell us your country, industry and what you need. We will reply with a quotation.')}'''
gs={"@context":"https://schema.org","@type":"Service","name":"Global Accounting & Business Support","serviceType":"Remote accounting and business support","description":"Remote bookkeeping, accounting support, financial reporting, management reporting, business advisory, financial data organisation, business process support and tax advisory support for international clients.","url":SITE+"/global-support.html","provider":ORG_REF,"areaServed":["United States","Australia","United Arab Emirates","Russia"]}
page('global-support.html','Global Accounting & Business Support | Numera 360','Remote bookkeeping, accounting, financial reporting and business advisory for international businesses, delivered by Numera 360 from Sri Lanka.',body,bl+ld(gs)+faq_ld(gfaq))

# ---------- industries ----------
nav_,bl=crumbs([('Services','services.html'),('Industries We Support','industries.html')])
tiles=''.join(f'<div class="ind-tile" id="{re.sub(r"[^a-z]+","-",n.lower()).strip("-")}"><h3>{E(n)}</h3><p>{E(d)}</p></div>' for n,d in INDUSTRIES)
body=f'''<section class="page-hero"><div class="container"><h1>Industries We Support</h1><p>From construction and manufacturing to international trade, distribution and professional services, Numera 360 supports businesses across diverse industries with tailored accounting, financial management, reporting and business support solutions.</p><p class="hero-act"><a class="btn btn-gold" href="contact.html#quote">Request a Quote</a></p></div></section>
{nav_}
<section><div class="container"><div class="ind-grid">{tiles}</div></div></section>
<section class="band"><div class="container narrow-2"><h2>Is your industry not listed?</h2><p>We support businesses across many sectors. Tell us about yours in the quotation form and we will explain how we can help.</p><p><a class="btn" href="contact.html#quote">Request a Quote</a></p></div></section>
<section><div class="container"><header class="section-head"><h2>Services for every industry</h2></header><div class="cat-grid cat-grid-3">{cat_card(CATS[0])}{cat_card(CATS[3])}{cat_card(CATS[4])}</div></div></section>'''
page('industries.html','Industries We Support | Accounting Services | Numera 360','Accounting, reporting, payroll and business support for construction, manufacturing, trade, distribution, food, agriculture, retail and professional services.',body,bl+ld({"@context":"https://schema.org","@type":"ItemList","name":"Industries supported by Numera 360","itemListElement":[{"@type":"ListItem","position":i+1,"name":n} for i,(n,d) in enumerate(INDUSTRIES)]}))

# ---------- insights ----------
nav_,bl=crumbs([('Insights','insights.html')])
cards=''.join(f'<a class="art-card" href="{a["slug"]}.html"><h3>{E(a["title"])}</h3><p>{E(a["md"])}</p><span class="go">Read article</span></a>' for a in ARTICLES)
body=f'''<section class="page-hero"><div class="container"><h1>Insights &amp; Business Resources</h1><p>Practical articles on accounting, taxation, business management and financial reporting.</p></div></section>
{nav_}
<section><div class="container"><div class="art-grid">{cards}</div></div></section>
<section class="band"><div class="container narrow-2"><h2>Free tools for Sri Lankan businesses</h2><p>Calculators, tax deadlines, payment codes and an invoice and quotation generator. <a href="resources.html">See all free resources</a>.</p></div></section>
{cta()}'''
page('insights.html','Insights & Business Resources | Numera 360','Articles on outsourcing accounting, bookkeeping, management accounts, payroll, financial reporting, audits and financial records.',body,bl)
for i,a in enumerate(ARTICLES):
    nav_,bl=crumbs([('Insights','insights.html'),(a['title'],a['slug']+'.html')])
    secs=''.join(f'<h2>{E(h)}</h2>'+''.join(f'<p>{E(p)}</p>' for p in ps) for h,ps in a['secs'])
    nxt=ARTICLES[(i+1)%len(ARTICLES)]
    body=f'''<section class="page-hero"><div class="container"><h1>{E(a["title"])}</h1><p class="meta">By Numera 360 · 23 December 2026</p></div></section>
{nav_}
<article class="section"><div class="container narrow-2 article">{secs}
<p class="small">This article is general information, not accounting, tax or legal advice for your situation. Rules differ by country.</p>
<div class="art-next"><span>Next article</span><a href="{nxt["slug"]}.html">{E(nxt["title"])}</a></div></div></article>
{cta('Need help with your accounting?','Numera 360 supports local and international businesses with accounting, tax, payroll and business support.')}'''
    art={"@context":"https://schema.org","@type":"Article","headline":a['title'],"description":a['md'],"datePublished":"2026-12-23","dateModified":"2026-12-23","author":{"@type":"Organization","name":"Numera 360 Private Limited","url":SITE+"/"},"publisher":ORG_REF,"mainEntityOfPage":f"{SITE}/{a['slug']}.html","image":SITE+"/images/og-image.png"}
    page(a['slug']+'.html',a['mt'],a['md'],body,bl+ld(art),typ='article')

# ---------- about ----------
nav_,bl=crumbs([('About','about.html')])
WHY=[('Accuracy','We prioritise accuracy in every aspect of our work, ensuring that financial information and reports are carefully handled and reviewed.'),
('Confidentiality','Client confidentiality is a fundamental priority. We handle business information and financial records with the highest level of professional care and discretion.'),
('Speed & Timely Delivery','We understand the importance of deadlines and strive to deliver our services efficiently without compromising accuracy or quality.'),
('Professional Expertise','Our professional network brings together experienced specialists across accounting, taxation, finance, HR, payroll, business advisory and corporate services.'),
('Dedicated Client Support','We allocate resources according to each client\'s requirements and work closely with clients to understand their challenges and provide practical solutions.'),
('Continuous Improvement','We continuously review our service delivery, identify areas for improvement and develop practical solutions to maintain service quality and efficiency.')]
DEL=['Dedicated resource allocation based on client requirements','Separate responsibilities for bookkeeping and accounting review','Professional review of financial information','Flexible reporting schedules','Coordination between relevant specialists','Timely completion of agreed work','Practical support when clients face operational difficulties']
def why_html():
    return '<div class="why-grid">'+''.join(f'<div class="why-card{" primary" if i<2 else ""}"><h3>{E(h)}</h3><p>{E(p)}</p></div>' for i,(h,p) in enumerate(WHY))+'</div>'
def delivery_html():
    return f'''<div class="deliver"><div><p class="lede">At Numera 360, we allocate dedicated resources based on each client's service requirements.</p><p>Our service delivery model brings together specialised professionals across bookkeeping, accounting, financial reporting, HR, payroll and business advisory.</p><p>Different responsibilities are assigned to appropriate team members, allowing work to be reviewed and monitored throughout the service process.</p><p>We work according to agreed reporting schedules and client deadlines, while maintaining communication and coordination between the relevant professionals.</p></div><ol class="flow">{''.join(f'<li>{E(d)}</li>' for d in DEL)}</ol></div>'''
body=f'''<section class="page-hero"><div class="container"><h1>Experienced Leadership. Professional Business Support.</h1><p>Numera 360 is led by professionals with extensive experience in accounting, taxation and business-related services.</p></div></section>
{nav_}
<section><div class="container narrow-2"><p class="lede">Numera 360 Private Limited is a professional accounting, financial management and business support provider based in Homagama, Sri Lanka, serving local and international businesses.</p>
<p>Our directors bring more than 15 years of professional work experience each, supported by a wider network of specialists across multiple professional disciplines. Our experience and continuous development enable us to support businesses with practical financial and operational solutions.</p>
<p>Numera 360 Private Limited was incorporated in 2025. The professional experience behind the company, including that of its directors, began before the company was formally registered.</p></div></section>
<section class="band"><div class="container"><header class="section-head"><h2>Why choose Numera 360?</h2></header>{why_html()}</div></section>
<section><div class="container"><header class="section-head"><h2>Professional expertise across multiple business functions</h2></header><div class="narrow-2" style="margin:0"><p>Numera 360 brings together a diverse professional network with expertise in accounting, finance, taxation, human resources, payroll, business advisory, company secretarial services and corporate compliance.</p><p>Our professional network includes qualified and experienced individuals who contribute specialist knowledge based on each client's requirements.</p></div></div></section>
<section class="band"><div class="container"><header class="section-head"><h2>A structured approach to professional service delivery</h2></header>{delivery_html()}
<h3 class="sub">Technology-supported service management</h3><p class="narrow-2" style="margin:0">Numera 360 maintains its own internal management system to support professional service delivery, improve coordination and maintain operational efficiency.</p></div></section>
<section><div class="container narrow-2"><h2>Supporting businesses across borders</h2><p>Through long-standing professional relationships, Numera 360 has provided remote accounting and business support to clients connected with international markets, including the United States, Australia, the United Arab Emirates and Russia.</p><p><a href="global-support.html">Global Accounting &amp; Business Support</a></p></div></section>
<section class="band"><div class="container"><header class="section-head"><h2>What drives us</h2></header><div class="value-grid"><article class="value-card"><h3>Our Vision</h3><p>To be the most trusted virtual finance partner for ambitious businesses worldwide, known for accuracy, integrity and insight.</p></article><article class="value-card"><h3>Our Mission</h3><p>To deliver finance, compliance and HR services that free business owners to focus on growth, with the confidence their numbers are right.</p></article><article class="value-card"><h3>Our Values</h3><p>Integrity. Precision. Confidentiality. Client-first thinking.</p></article></div></div></section>
{cta('Work with Numera 360','Tell us what you need and we will reply with a quotation.')}'''
page('about.html','About Numera 360 | Leadership & Professional Network','Numera 360 Private Limited is led by directors with 15+ years of experience in accounting and tax, supported by a professional network of specialists.',body,bl+ld({"@context":"https://schema.org","@type":"AboutPage","name":"About Numera 360","url":SITE+"/about.html","mainEntity":ORG_REF}))

# ---------- home ----------
home_old=open('index.html',encoding='utf-8').read()
tools=re.search(r'<!-- SRI LANKA TAX TOOLS -->.*?</section>',home_old,re.S).group(0)
segs=[('Accounting & bookkeeping','Accurate records, reconciliations and management reporting.','accounting-bookkeeping.html'),
('Tax & advisory','VAT, SVAT, income tax, withholding tax and APIT in Sri Lanka.','tax-advisory.html'),
('Company incorporation','Company registration and secretarial services in Sri Lanka.','company-incorporation-sri-lanka.html'),
('HR & payroll','Payroll processing, EPF and ETF support, HR administration.','hr-payroll.html'),
('Business advisory','Financial support, management reporting and performance analysis.','business-advisory.html')]
cx=cy=320;R=185;span=66;centers=[-54,18,90,162,234]
def pt(a,r): return cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))
dsegs=''
for i,((nm,ds,hr),c) in enumerate(zip(segs,centers)):
    x1,y1=pt(c-span/2,R);x2,y2=pt(c+span/2,R);tx,ty=pt(c,R+47)
    cs=math.cos(math.radians(c));anc='start' if cs>0.2 else 'end' if cs<-0.2 else 'middle'
    if anc=='middle': ty+=12
    dsegs+=f'''    <g class="seg" style="--i:{i}" role="tab" tabindex="{0 if i==0 else -1}" aria-selected="{"true" if i==0 else "false"}" data-name="{E(nm)}" data-desc="{E(ds)}" data-href="{hr}">
      <path pathLength="1" d="M{x1:.1f} {y1:.1f}A{R} {R} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke-width="50"/>
      <text x="{tx:.1f}" y="{ty:.1f}" dy="0.35em" text-anchor="{anc}">{E(nm)}</text>
    </g>
'''
dial=f'''<div class="dial" id="dial">
      <svg class="dial-in" viewBox="-40 0 720 640" role="tablist" aria-label="Numera 360 services" focusable="false">
  <defs><linearGradient id="goldRing" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f1d896"/><stop offset=".5" stop-color="#b8902f"/><stop offset="1" stop-color="#7a4d2e"/></linearGradient></defs>
  <circle cx="320" cy="320" r="213" fill="none" stroke="#d9e1ea" stroke-width="1"/>
  <circle cx="320" cy="320" r="157" fill="none" stroke="#d9e1ea" stroke-width="1"/>
{dsegs}</svg>
      <div class="dial-core" aria-hidden="true"><img src="images/logo.png" alt="" width="96" height="98" /></div>
      <div class="dial-caption" aria-live="polite"><strong id="dial-name">{E(segs[0][0])}</strong><p id="dial-desc">{E(segs[0][1])}</p><a id="dial-link" href="{segs[0][2]}">See what is included</a></div>
    </div>'''
three=[CATS[0],CATS[1],CATS[2]]
ind_chips=''.join(f'<a class="ind-chip" href="industries.html">{E(n)}</a>' for n,d in INDUSTRIES)
tease=''.join(f'<a class="art-card" href="{a["slug"]}.html"><h3>{E(a["title"])}</h3><span class="go">Read article</span></a>' for a in ARTICLES[:3])
hlds=ld({"@context":"https://schema.org","@type":["ProfessionalService","AccountingService"],"@id":SITE+"/#organization","name":"Numera 360 Private Limited","alternateName":"Numera 360","slogan":TAG,"url":SITE+"/","logo":SITE+"/images/logo.png","image":SITE+"/images/og-image.png","description":SHORT_DESC,"foundingDate":"2025","email":"hello@numera360.com","telephone":["+94717071829","+94717748364"],"address":{"@type":"PostalAddress","streetAddress":"502/09, Co-operative Road, Panagoda","addressLocality":"Homagama","addressCountry":"LK"},"areaServed":["Sri Lanka","United States","Australia","United Arab Emirates","Russia"],"knowsAbout":["Bookkeeping","Accounting outsourcing","Financial reporting","Management accounting","Tax advisory","VAT and SVAT compliance in Sri Lanka","Payroll and HR administration","Company incorporation in Sri Lanka","Company secretarial services in Sri Lanka","Business advisory"],"hasOfferCatalog":{"@type":"OfferCatalog","name":"Numera 360 services","itemListElement":[{"@type":"Offer","itemOffered":s} for s in SVC_CATALOG]},"contactPoint":[{"@type":"ContactPoint","contactType":"customer service","telephone":"+94717071829","email":"hello@numera360.com","availableLanguage":["English","Sinhala"]}],"sameAs":["https://www.facebook.com/Numera360/","https://www.instagram.com/numera_360/","https://www.tiktok.com/@numera.360.privat","https://www.linkedin.com/company/110906048/"]})
hlds+=ld({"@context":"https://schema.org","@type":"WebSite","@id":SITE+"/#website","name":"Numera 360","url":SITE+"/","publisher":ORG_REF,"inLanguage":"en"})+faq_ld(HOME_FAQ)
body=f'''<!-- HERO -->
<section class="hero-home">
  <div class="container wrap">
    <div class="hero-copy">
      <h1>Accounting, Tax &amp; Incorporation Support for Growing Businesses.</h1>
      <p class="lead">Dedicated support across bookkeeping, financial reporting, payroll and business registration. We work with businesses at different stages, from startups and growing businesses to established and larger organisations.</p>
      <div class="actions">
        <a href="contact.html#quote" class="btn-solid">Request a Quote</a>
        <a href="services.html" class="btn-outline">Explore Our Services</a>
        <a href="contact.html" class="btn-text">Contact Us</a>
      </div>
    </div>
    {dial}
  </div>
</section>

<!-- AT A GLANCE -->
<section class="glance-home">
  <div class="container split">
    <h2>Numera 360 at a glance</h2>
    <p>{E(SHORT_DESC)} Tax preparation and filing, and company incorporation, are provided in Sri Lanka. International clients are supported remotely.</p>
  </div>
</section>

<!-- MAIN SERVICES -->
<section class="services-home" id="services">
  <div class="container">
    <h2>Our main services</h2>
    <div class="cat-grid cat-grid-3">{''.join(cat_card(c) for c in three)}</div>
    <p class="also">Also: <a href="hr-payroll.html">HR &amp; Payroll Services</a>, <a href="business-advisory.html">Business Advisory &amp; Financial Support</a> and <a href="global-support.html">Global Accounting &amp; Business Support</a>.</p>
  </div>
</section>

<!-- GLOBAL -->
<section class="global-home">
  <div class="container global-grid">
    <div><h2>Global Accounting &amp; Business Support</h2>
    <p>Numera 360 provides professional accounting, bookkeeping, financial reporting and business support services to businesses operating across international markets. We work remotely and adapt to each client's communication channels, reporting requirements and business systems.</p>
    <p><a class="btn-solid" href="global-support.html">Explore global support</a></p></div>
    <div class="markets"><h3>Supporting businesses across borders</h3><p>Remote accounting and business support for clients connected with the United States, Australia, the United Arab Emirates and Russia.</p><ul><li>United States</li><li>Australia</li><li>United Arab Emirates</li><li>Russia</li></ul></div>
  </div>
</section>

<!-- INDUSTRIES -->
<section class="industries-home">
  <div class="container">
    <h2>Industries we support</h2>
    <p class="narrow-2" style="margin:0 0 22px">From construction and manufacturing to international trade, distribution and professional services, Numera 360 supports businesses across diverse industries with tailored accounting, financial management, reporting and business support solutions.</p>
    <div class="chips">{ind_chips}</div>
  </div>
</section>

<!-- WHY -->
<section class="why-home">
  <div class="container">
    <h2>Why Choose Numera 360?</h2>
    {why_html()}
  </div>
</section>

<!-- EXPERTISE -->
<section class="expert-home">
  <div class="container expert-grid">
    <div><h2>Professional expertise across multiple business functions</h2>
    <p>Numera 360 brings together a diverse professional network with expertise in accounting, finance, taxation, human resources, payroll, business advisory, company secretarial services and corporate compliance.</p>
    <p>Our professional network includes qualified and experienced individuals who contribute specialist knowledge based on each client's requirements.</p></div>
    <div class="expert-card"><h3>Experienced leadership</h3><p class="big">15+ years</p><p>of professional work experience per director, with strong backgrounds in accounting and taxation.</p><a href="about.html">About our leadership</a></div>
  </div>
</section>

<!-- DELIVERY -->
<section class="delivery-home">
  <div class="container">
    <h2>A structured approach to professional service delivery</h2>
    {delivery_html()}
    <p class="tech"><strong>Technology-supported service management.</strong> Numera 360 maintains its own internal management system to support professional service delivery, improve coordination and maintain operational efficiency.</p>
  </div>
</section>

{tools}

<!-- INSIGHTS -->
<section class="insights-home">
  <div class="container">
    <h2>Insights &amp; Business Resources</h2>
    <div class="art-grid art-grid-3">{tease}</div>
    <p class="also"><a href="insights.html">All articles</a></p>
  </div>
</section>

<!-- FAQ -->
<section class="faq-home">
  <div class="container">
    <h2>Frequently asked questions</h2>
    {faq_html(HOME_FAQ)}
  </div>
</section>

<!-- CTA -->
<section class="cta-home">
  <div class="container">
    <h2>Ready to talk about your accounting and business support?</h2>
    <p>Tell us what you need and we will reply with a quotation.</p>
    <div class="actions">
      <a href="contact.html#quote" class="btn-solid">Request a Quote</a>
      <a href="https://wa.me/94717071829" target="_blank" rel="noopener" class="btn-text">Chat on WhatsApp</a>
      <a href="tel:+94717071829" class="btn-text">Or call 071 707 1829</a>
    </div>
  </div>
</section>'''
page('index.html','Numera 360 | Accounting, Bookkeeping, Tax & Business Support','Accounting, bookkeeping, tax, payroll and company incorporation support from Numera 360 for businesses in Sri Lanka, with remote accounting abroad.',body,hlds,'<script src="home.js" defer></script>\n<script src="tax-calendar.js" defer></script>',css=('style','connect','home','tax','brief'),bodycls='home')

# ---------- contact form ----------
c=open('contact.html',encoding='utf-8').read()
svc_opts=''.join(f'<option>{E(x)}</option>' for x in ['Accounting & Bookkeeping','Taxation & Tax Advisory (Sri Lanka)','Tax Advisory Support (international)','Sri Lanka Company Incorporation & Secretarial','HR & Payroll','Business Advisory & Financial Support','Global Accounting & Business Support','Other'])
ind_opts=''.join(f'<option>{E(n)}</option>' for n,_ in INDUSTRIES)
FORM=f'''<form class="contact-form" id="quote" novalidate>
      <h2>Request a Quote</h2>
      <p class="form-note">Tell us about your business and what you need. We will reply with a quotation. Your information is kept confidential.</p>
      <div class="row2">
        <div><label for="q-name">Full name</label><input id="q-name" name="name" autocomplete="name" required /></div>
        <div><label for="q-company">Company name</label><input id="q-company" name="company" autocomplete="organization" /></div>
      </div>
      <div class="row2">
        <div><label for="q-email">Email address</label><input id="q-email" name="email" type="email" autocomplete="email" required /></div>
        <div><label for="q-phone">Contact number</label><input id="q-phone" name="phone" type="tel" autocomplete="tel" /></div>
      </div>
      <div class="row2">
        <div><label for="q-country">Country</label><input id="q-country" name="country" autocomplete="country-name" /></div>
        <div><label for="q-industry">Industry</label><select id="q-industry" name="industry"><option value="">Select industry</option>{ind_opts}<option>Other</option></select></div>
      </div>
      <label for="q-service">Required service</label>
      <select id="q-service" name="service"><option value="">Select a service</option>{svc_opts}</select>
      <label for="q-message">Brief description of requirements</label>
      <textarea id="q-message" name="message" rows="5" placeholder="What do you need help with?"></textarea>
      <p class="form-error" id="q-error" role="alert" hidden></p>
      <div class="send-row">
        <button type="button" class="btn-send btn-mail" data-send="email">Submit Your Inquiry</button>
        <button type="button" class="btn-send btn-wa" data-send="whatsapp">Send on WhatsApp</button>
      </div>
      <p class="form-note small">Submitting opens your email app with the inquiry filled in, addressed to hello@numera360.com.</p>
    </form>'''
c2=re.sub(r'<form class="contact-form" id="quote".*?</form>',lambda m:FORM,c,count=1,flags=re.S)
assert c2!=c
c2=re.sub(r'<title>.*?</title>','<title>Request a Quote | Contact Numera 360</title>',c2,count=1)
c2=re.sub(r'<meta name="description" content="[^"]*"','<meta name="description" content="Request a quote from Numera 360 for accounting, bookkeeping, tax, payroll and company incorporation. Homagama, Sri Lanka. WhatsApp 071 707 1829."',c2,count=1)
c2=c2.replace('<link rel="stylesheet" href="styles/inner.css" />','<link rel="stylesheet" href="styles/inner.css" />\n<link rel="stylesheet" href="styles/brief.css" />') if 'brief.css' not in c2 else c2
open('contact.html','w',encoding='utf-8').write(c2)

# ---------- sitemap, llms, headers ----------
core=['','services.html','accounting-bookkeeping.html','tax-advisory.html','company-incorporation-sri-lanka.html','hr-payroll.html','business-advisory.html','global-support.html','industries.html','insights.html']+[a['slug']+'.html' for a in ARTICLES]+['about.html','contact.html','resources.html','tax-calculator.html','payroll-calculators.html','invoice-generator.html','tax-calendar.html','tax-payment-helper.html','how-to-pay-tax.html','tax-faq.html','tax-updates.html']
def pri(p): return '1.0' if p=='' else '0.9' if p in('services.html','contact.html') else '0.8' if p.endswith('.html') and p[:-5] in [c['slug'] for c in CATS]+['global-support','industries','about'] else '0.6'
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{SITE}/{p}</loc><lastmod>2026-12-23</lastmod><priority>{pri(p)}</priority></url>\n' for p in core)+'</urlset>\n')
L=[f'# Numera 360',f'',f'> {SHORT_DESC}','','Tagline: '+TAG+'. Based in Homagama, Sri Lanka. Incorporated in 2025. Directors have 15+ years of professional experience each.','','## What is available where',
'- Sri Lanka: tax registration, preparation and filing (VAT, SVAT, income tax, withholding tax, PAYE/APIT), company incorporation and company secretarial services, payroll with EPF and ETF support.',
'- International clients (remote): bookkeeping, accounting support, financial reporting, management reporting, business advisory, financial data organisation, business process support, and Tax Advisory Support.',
'- Not offered: international tax return preparation or filing, and company incorporation outside Sri Lanka.','','## Services']
for c in CATS: L.append(f'- [{c["name"]}]({SITE}/{c["slug"]}.html): {c["short"]}')
L+=[f'- [Global Accounting & Business Support]({SITE}/global-support.html): remote support for businesses across international markets, including clients connected with the United States, Australia, the United Arab Emirates and Russia.',f'- [Industries We Support]({SITE}/industries.html): construction, export and trade, manufacturing, distribution, packaging, food and beverage, agriculture, professional services, retail and other service businesses.',f'- [All services]({SITE}/services.html): overview of the service areas.','','## About',f'- [About Numera 360]({SITE}/about.html): leadership, professional network, service delivery model.',f'- [Contact and quotation]({SITE}/contact.html): WhatsApp +94 71 707 1829, hello@numera360.com.','','## Insights']
for a in ARTICLES: L.append(f'- [{a["title"]}]({SITE}/{a["slug"]}.html)')
L.append(f'- [All insights]({SITE}/insights.html)')
L+=['','## Free tools for Sri Lankan businesses',f'- [Resources]({SITE}/resources.html): index of free tools and updates.',f'- [Income tax and VAT calculator]({SITE}/tax-calculator.html)',f'- [Salary, APIT, EPF and gratuity calculator]({SITE}/payroll-calculators.html)',f'- [Invoice and quotation generator]({SITE}/invoice-generator.html)',f'- [Tax calendar]({SITE}/tax-calendar.html)',f'- [Payment code helper]({SITE}/tax-payment-helper.html)',f'- [How to pay tax]({SITE}/how-to-pay-tax.html)',f'- [Sri Lanka tax FAQ]({SITE}/tax-faq.html)',f'- [Gazettes and notices]({SITE}/tax-updates.html)','','## Social','- LinkedIn: https://www.linkedin.com/company/110906048/','- Facebook: https://www.facebook.com/Numera360/','- Instagram: https://www.instagram.com/numera_360/','- TikTok: https://www.tiktok.com/@numera.360.privat']
open('llms.txt','w').write('\n'.join(L)+'\n')
open('_headers','w').write('''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Permissions-Policy: camera=(), microphone=(), geolocation=()
/styles/*
  Cache-Control: public, max-age=86400, stale-while-revalidate=604800
/images/*
  Cache-Control: public, max-age=2592000
/*.js
  Cache-Control: public, max-age=86400, stale-while-revalidate=604800
''')
print('site built',len(core),'urls')
import os, runpy
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'clean_urls.py'))

# ---------- UAE page (uae.html is hand-written; keep it listed) ----------
def _patch(f,old,new):
    s=open(f,encoding='utf-8').read()
    if new not in s: open(f,'w',encoding='utf-8').write(s.replace(old,new+old,1))
_patch('sitemap.xml','</urlset>',f'  <url><loc>{SITE}/uae</loc><lastmod>2026-12-26</lastmod><priority>0.7</priority></url>\n')
_patch('llms.txt','\n\n## About',f'\n- [UAE Accounting & Bookkeeping Support]({SITE}/uae): remote bookkeeping and financial reporting for businesses in the United Arab Emirates. Tax return filing and company incorporation are not included.')
_patch('global-support.html','<p class="small">Client names and details are kept confidential.</p>','<p><a href="uae.html">Accounting support for UAE businesses</a></p>\n')
_patch('sitemap.xml','</urlset>',f'  <url><loc>{SITE}/uae-tax-updates</loc><lastmod>2026-12-26</lastmod><priority>0.6</priority></url>\\n')
_patch('llms.txt','\\n\\n## About',f'\\n- [UAE Business Laws and Notices]({SITE}/uae-tax-updates): UAE corporate tax, VAT, e-invoicing, customs and labour rules with sources.')
