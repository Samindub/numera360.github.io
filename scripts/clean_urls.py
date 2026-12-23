"""Point absolute site URLs at the extensionless address the host serves.

The host redirects /page.html to /page, so canonical, og:url, JSON-LD,
sitemap.xml and llms.txt must use /page. Relative links are left alone.
"""
import glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAT = re.compile(r'(https://www\.numera360\.com/)([A-Za-z0-9_\-]+)\.html')

files = glob.glob(os.path.join(ROOT, '*.html')) + [os.path.join(ROOT, f) for f in ('sitemap.xml', 'llms.txt')]
for f in files:
    with open(f, encoding='utf-8', newline='') as h:
        s = h.read()
    t = PAT.sub(lambda m: m[1] + ('' if m[2] == 'index' else m[2]), s)
    if t != s:
        with open(f, 'w', encoding='utf-8', newline='') as h:
            h.write(t)
