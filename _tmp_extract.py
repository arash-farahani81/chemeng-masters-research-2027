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

# 1. Check HAW Hamburg links
url, raw = fetch_raw('https://www.haw-hamburg.de/en/master-process-engineering/')
html = raw.decode('utf-8', errors='replace')
print("=== HAW HAMBURG LINKS ===")
for m in re.finditer(r'href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', html, re.S|re.I):
    href, label = m.group(1), re.sub(r'<[^>]+>', '', m.group(2)).strip()
    if any(k in (href+label).lower() for k in ['admission', 'applying', 'tuition', 'fee', 'regulation', 'policy', 'english', '.pdf']):
        print(f"  {label} -> {href}")

# 2. Check Jena search redirects
jena_urls = [
    ('jena_7', 'https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEVoCdwtwUQqKqrNIJxR87k_mYP7rNfO2_0GdCo2mUpwO8SBkGFAkfWyqY3ZpWKbHDQcIPz4ZNyiHnoTQpUb9oVyhCmKeVRQMH1auVkPyGnzu21gYv6f5jUio1YPaUcM8dWUjxv'),
    ('jena_8', 'https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGRONV3Pi5lwQClMXhn-wDcSqkyId7GG4G492V2JMZL2nXS-hbot6DVZKoxEUwg9Gvj78iiEyDU26s1LhPEJdWsH6_vg2NDM0zbuJtwtPJzsAYj_dGdlO0lsjprv_r7mqdKH-hnNR_kPGlMuHhUNbW9pK0UOkMw1KIUUfs='),
    ('jena_4', 'https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHOqVMxMGy336m4sbYIrqirAm0fpFqLwAA4sUwtQyvRzxqpAvUASqGc_IZVUSpOXtBmICLeijQFCSNFdAsx_Sf7vQrDDobKBuzvlBMVLRneBH68Wbxfi3TbeqI5iu_gR_4HRKFWDZMudqLDkYqjA7tH'),
]
print("\n=== JENA REDIRECTS ===")
for name, u in jena_urls:
    try:
        final_u, raw = fetch_raw(u)
        if final_u.endswith('.pdf'):
            with open(f'C:/Users/Foad/Desktop/New folder/_tmp_{name}.pdf', 'wb') as f:
                f.write(raw)
            print(f"  {name}: PDF ({len(raw)} bytes) -> {final_u}")
        else:
            txt = re.sub(r'<script[^>]*>.*?</script>', ' ', raw.decode('utf-8', errors='replace'), flags=re.S|re.I)
            txt = re.sub(r'<style[^>]*>.*?</style>', ' ', txt, flags=re.S|re.I)
            txt = re.sub(r'<[^>]+>', ' ', txt)
            txt = re.sub(r'\s+', ' ', txt).strip()
            with open(f'C:/Users/Foad/Desktop/New folder/_tmp_{name}.txt', 'w', encoding='utf-8') as f:
                f.write(f"URL: {final_u}\n\n{txt}")
            print(f"  {name}: OK ({len(txt)} chars) -> {final_u}")
    except Exception as e:
        print(f"  {name}: ERR {e}")

# 3. Check HTW Dresden English homepage
try:
    final_u, raw = fetch_raw('https://www.htw-dresden.de/en/')
    html = raw.decode('utf-8', errors='replace')
    print("\n=== HTW DRESDEN LINKS ===")
    for m in re.finditer(r'href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', html, re.S|re.I):
        href, label = m.group(1), re.sub(r'<[^>]+>', '', m.group(2)).strip()
        if any(k in (href+label).lower() for k in ['study', 'studium', 'degree', 'program', 'apply', 'application', 'environmental']):
            print(f"  {label} -> {href}")
except Exception as e:
    print("HTW ERR:", e)
