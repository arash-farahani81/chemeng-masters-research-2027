import urllib.request, ssl, re, gzip

ctx = ssl._create_unverified_context()

def fetch_raw(url):
    req = urllib.request.Request(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept-Encoding': 'gzip, deflate'
    })
    with urllib.request.urlopen(req, timeout=20, context=ctx) as resp:
        raw = resp.read()
        enc = resp.info().get('Content-Encoding', '')
        if 'gzip' in enc.lower():
            raw = gzip.decompress(raw)
        return resp.geturl(), raw

def save_text(name, url):
    try:
        final_u, raw = fetch_raw(url)
        html = raw.decode('utf-8', errors='replace')
        txt = re.sub(r'<script[^>]*>.*?</script>', ' ', html, flags=re.S|re.I)
        txt = re.sub(r'<style[^>]*>.*?</style>', ' ', txt, flags=re.S|re.I)
        txt = re.sub(r'<[^>]+>', ' ', txt)
        txt = re.sub(r'\s+', ' ', txt).strip()
        with open(f'C:/Users/Foad/Desktop/New folder/_tmp_{name}.txt', 'w', encoding='utf-8') as f:
            f.write(f"URL: {final_u}\n\n{txt}")
        print(f"{name}: OK ({len(txt)} chars) -> {final_u}")
        return html
    except Exception as e:
        print(f"{name}: ERR {e}")
        return ""

# HTW Dresden
htw_sp_html = save_text('htw_sp', 'https://www.htw-dresden.de/en/studies/before-the-study/study-programmes')
save_text('htw_adm', 'https://www.htw-dresden.de/en/studies/before-the-study/application-and-admission')
save_text('htw_intl', 'https://www.htw-dresden.de/en/international/coming-to-htw-dresden/degree-studies-at-htw-dresden')
for m in re.finditer(r'href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', htw_sp_html, re.S|re.I):
    href, label = m.group(1), re.sub(r'<[^>]+>', '', m.group(2)).strip()
    if 'environmental' in (href+label).lower():
        print("HTW ENV LINK:", label, "->", href)

# Jena PDF links
_, jena_raw = fetch_raw('https://www.uni-jena.de/en/6535/m-sc-chemistry-of-materials')
jena_html = jena_raw.decode('utf-8', errors='replace')
for m in re.finditer(r'href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', jena_html, re.S|re.I):
    href, label = m.group(1), re.sub(r'<[^>]+>', '', m.group(2)).strip()
    if any(k in (href+label).lower() for k in ['guide', 'deadline', 'language', 'friedolin', 'regulation', 'examination']):
        print("JENA LINK:", label, "->", href)
