import urllib.request, ssl, re

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def fetch(u):
    req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'})
    with urllib.request.urlopen(req, context=ctx, timeout=20) as r:
        return r.read().decode('utf-8', errors='replace')

targets = [
    ('imp', 'https://www.imperial.ac.uk/study/courses/postgraduate-taught/', r'href="([^"]*(?:chemical|catalysis|machine-learning|process|biotech)[^"]*)"'),
    ('ncl', 'https://www.ncl.ac.uk/postgraduate/degrees/', r'href="([^"]*(?:chemical|sustainable)[^"]*)"'),
    ('qub', 'https://www.qub.ac.uk/courses/postgraduate-taught/', r'href="([^"]*(?:energy|net-zero|chemical|sustainable)[^"]*)"'),
    ('lboro', 'https://www.lboro.ac.uk/study/postgraduate/masters-degrees/', r'href="([^"]*(?:polymer|chemical|materials)[^"]*)"'),
]

for name, u, pat in targets:
    try:
        raw = fetch(u)
        links = sorted(set(re.findall(pat, raw, re.I)))
        print(f'=== {name} ({len(links)} links) ===')
        for l in links[:30]:
            print(' ', l)
    except Exception as e:
        print(f'{name}: ERR {e}')
