import urllib.request, ssl, re

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def get_html(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'})
    with urllib.request.urlopen(req, timeout=15, context=ctx) as r:
        return r.geturl(), r.read().decode('utf-8', errors='replace')

u, h = get_html('https://www.fame-master.eu/')
for m in sorted(set(re.findall(r'href=["\']([^"\']*admissions[^"\']*)["\']', h))):
    print('FAME:', m)

u2, h2 = get_html('https://centralelille.fr/application-master-biomedical-engineering-step-1/')
for m in sorted(set(re.findall(r'href=["\']([^"\']*(?:iracm|application-master|candidater)[^"\']*)["\']', h2, re.I))):
    print('LILLE:', m)

try:
    u3, h3 = get_html('https://www.ec-nantes.fr/english-version/')
    print('NANTES HOME:', u3)
    for m in sorted(set(re.findall(r'href=["\']([^"\']*(?:msc|master|energetics|eligibility|application)[^"\']*)["\']', h3, re.I))):
        print('NANTES:', m)
except Exception as e:
    print('NANTES ERR:', e)
