import urllib.request, ssl, re, os

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def fetch(name, url):
    try:
        req = urllib.request.Request(url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.9'
        })
        with urllib.request.urlopen(req, timeout=15, context=ctx) as resp:
            html = resp.read().decode('utf-8', errors='replace')
            text = re.sub(r'<script[^>]*>.*?</script>', ' ', html, flags=re.S|re.I)
            text = re.sub(r'<style[^>]*>.*?</style>', ' ', text, flags=re.S|re.I)
            text = re.sub(r'<[^>]+>', ' ', text)
            text = re.sub(r'\s+', ' ', text).strip()
            with open(f'scratch_{name}.txt', 'w', encoding='utf-8') as f:
                f.write(f'URL: {resp.geturl()}\nSTATUS: {resp.status}\n\n{text}')
            print(f'{name}: OK ({resp.status}, {len(text)} chars) -> {resp.geturl()}')
            return html
    except Exception as e:
        print(f'{name}: ERR {e}')
        return ''

# 1. FAME subpages
for sub, u in [
    ('fame_sel', 'https://www.fame-master.eu/admissions/selection-process/'),
    ('fame_crit', 'https://www.fame-master.eu/admissions/admission-criteria/'),
    ('fame_fees', 'https://www.fame-master.eu/admissions/programme-fees-scholarships/'),
    ('fame_apply', 'https://www.fame-master.eu/admissions/apply-to-be-a-master-student/'),
]:
    fetch(sub, u)

# 2. Centrale Lille
fetch('lille_adm2', 'https://centralelille.fr/en/formation/masters/application-master/')
fetch('lille_iracm', 'https://centralelille.fr/en/formation/masters/master-chemistry-iracm/')

# 3. CPE Lyon - check links on cpe_prog
html_cpe = fetch('cpe_prog_raw', 'https://www.cpe.fr/en/article/incoming-students-training-programmes-european-biotechnology-for-sustainability-in-english/')
if html_cpe:
    links = set(re.findall(r'href=["\']([^"\']+)["\']', html_cpe))
    for l in sorted(links):
        if 'application' in l.lower() or 'biotech' in l.lower() or 'tuition' in l.lower() or 'fee' in l.lower():
            print('CPE LINK:', l)

# 4. Bioceb
fetch('bioceb_home', 'https://www.bioceb.eu/')
