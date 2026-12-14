import urllib.request, ssl, re, urllib.parse

ctx = ssl._create_unverified_context()

pages = [
    ('albsig', 'https://www.hs-albsig.de/studienangebot/masterstudiengaenge/life-science-innovation/'),
    ('anhalt', 'https://www.hs-anhalt.de/en/degree-programs/mob/studymob.html'),
    ('btu', 'https://www.b-tu.de/en/chemistry-ms'),
    ('bielefeld', 'https://ekvv.uni-bielefeld.de/sinfo/publ/master-as/sustainablechemistry?lang=EN'),
    ('oldenburg', 'https://uol.de/en/ppre'),
    ('jena', 'https://www.eah-jena.de/en/educational-offer/study-programme/applied-materials-science'),
]

kws = ('admission', 'apply', 'application', 'deadline', 'language', 'english', 'toefl', 'fee', 'tuition', 'requirement', 'regulation', 'zulassung', 'bewerb', 'ppre', 'mob', 'chemistry-ms', 'studienkolleg', 'uni-assist', 'international', 'download', 'pdf')

for name, url in pages:
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    html = urllib.request.urlopen(req, timeout=20, context=ctx).read().decode('utf-8', errors='replace')
    links = re.findall(r'href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', html, re.S|re.I)
    print(f'=== {name} ===')
    seen = set()
    for href, text in links:
        t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', text)).strip()
        h = urllib.parse.urljoin(url, href.strip())
        if any(k in h.lower() or k in t.lower() for k in kws) and h not in seen:
            seen.add(h)
            if len(t) > 1 and not href.startswith('#') and not href.startswith('mailto:'):
                # skip nav clutter if too generic
                if len(t) < 80:
                    print(f'  {t} -> {h}')
