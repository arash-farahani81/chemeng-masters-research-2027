import urllib.request, ssl, re

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def get_text(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=15, context=ctx) as r:
        return r.geturl(), r.read().decode('utf-8', errors='replace')

# 1. CPE Lyon sitemaps
_, idx = get_text('https://www.cpe.fr/en/sitemap_index.xml')
for sm in re.findall(r'<loc>([^<]+)</loc>', idx):
    _, sm_xml = get_text(sm)
    for u in re.findall(r'<loc>([^<]+)</loc>', sm_xml):
        if any(k in u.lower() for k in ['biotech', 'ebs', 'tuition', 'fee', 'apply', 'application', 'eiffel', 'incoming']):
            print('CPE URL:', u)

# 2. Centrale Lille sitemap for application-master
_, l_idx = get_text('https://centralelille.fr/sitemap_index.xml')
for sm in re.findall(r'<loc>([^<]+)</loc>', l_idx):
    if 'page' in sm or 'en' in sm:
        _, sm_xml = get_text(sm)
        for u in re.findall(r'<loc>([^<]+)</loc>', sm_xml):
            if 'application-master' in u.lower() or 'iracm' in u.lower():
                print('LILLE URL:', u)
