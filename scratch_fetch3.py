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
    except Exception as e:
        print(f'{name}: ERR {e}')

fetch('nantes_ep', 'https://www.ec-nantes.fr/study/masters/energetics-and-propulsion')
fetch('nantes_elig', 'https://www.ec-nantes.fr/study/masters/master-of-science-msc-programmes-eligibility-and-applications')
fetch('nantes_fees', 'https://www.ec-nantes.fr/english-version/study/tuition-fees-1')
