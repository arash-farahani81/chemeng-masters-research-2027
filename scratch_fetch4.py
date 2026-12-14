import urllib.request, ssl, re

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def fetch(name, url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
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

fetch('cpe_adm2', 'https://www.cpe.fr/en/article/application-process-european-biotechnology-for-sustainability-programme/')
fetch('lille_iracm_en', 'https://centralelille.fr/en/formation/masters/master-iracm/')
fetch('lille_cand_en', 'https://centralelille.fr/en/international/venir-etudier-a-centrale-lille/candidater/')
fetch('lille_app_en', 'https://centralelille.fr/en/international/venir-etudier-a-centrale-lille-2/candidater/')
