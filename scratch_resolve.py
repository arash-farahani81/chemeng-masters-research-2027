import urllib.request, ssl, re

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def get_text(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=15, context=ctx) as r:
            return r.geturl(), r.read().decode('utf-8', errors='replace')
    except Exception as e:
        return url, f'ERR: {e}'

# 1. CPE Lyon sitemap or menu links
u, h = get_text('https://www.cpe.fr/en/article/incoming-students-training-programmes-european-biotechnology-for-sustainability-in-english/')
for m in sorted(set(re.findall(r'https://www\.cpe\.fr/en/[^"\'<\s]+', h))):
    if any(k in m.lower() for k in ['biotech', 'ebs', 'appli', 'tuition', 'fee', 'incoming', 'eiffel']):
        print('CPE:', m)

# 2. Centrale Lille English master page
u2, h2 = get_text('https://centralelille.fr/en/formation/masters/')
print('LILLE MASTERS:', u2, len(h2))
for m in sorted(set(re.findall(r'https://centralelille\.fr/[^"\'<\s]+', h2))):
    if any(k in m.lower() for k in ['application', 'iracm', 'candidat']):
        print('LILLE:', m)
