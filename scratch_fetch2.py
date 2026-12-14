import urllib.request, ssl, re

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def fetch(name, url):
    try:
        req = urllib.request.Request(url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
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

fetch('fame_fees2', 'https://www.fame-master.eu/admissions/tuition-fees-scholarships/')
fetch('fame_apply2', 'https://www.fame-master.eu/admissions/apply-to-be-master-student/')
fetch('lille_iracm2', 'https://centralelille.fr/formation/masters/master-iracm/')
fetch('lille_cand', 'https://centralelille.fr/international/venir-etudier-a-centrale-lille-2/candidater/')
h_nantes = fetch('nantes_masters', 'https://www.ec-nantes.fr/english-version/study/masters')
if h_nantes:
    for m in sorted(set(re.findall(r'href=["\']([^"\']*(?:energetics|propulsion|eligibility|application|fees|toefl)[^"\']*)["\']', h_nantes, re.I))):
        print('NANTES LINK:', m)
fetch('nantes_news', 'https://www.ec-nantes.fr/centrale-nantes/news/applying-for-an-msc-submit-your-application-by-15-december-to-be-considered-in-the-first-round')
