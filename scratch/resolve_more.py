import urllib.request, ssl, re
from html.parser import HTMLParser
ctx = ssl._create_unverified_context()

class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = False
        self.parts = []
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style', 'noscript', 'svg', 'nav', 'header', 'footer'):
            self.skip = True
    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'noscript', 'svg', 'nav', 'header', 'footer'):
            self.skip = False
        if tag in ('p', 'div', 'li', 'tr', 'h1', 'h2', 'h3', 'h4', 'br', 'td', 'th'):
            self.parts.append('\n')
    def handle_data(self, data):
        if not self.skip:
            t = data.strip()
            if t:
                self.parts.append(t + ' ')

urls = {
    'albsig_semfee': 'https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG7_vCw3Urp6SIB881fSt_mPnL8tal6Kac__B-x_rxCTKpOcfNwO7BkGdtVEt3NZCCStkHWvhnVylHLMerssOO_Y_agamKy3wcqbDtQ69CYVTywAquzjLSaCszMW-v5CcsDPBNo0V0SoIveKHvJwF-Edvtrmau595r0BQ1fS40rwUgYF0BFBJSQ3TVGx7uNl3Iz0u3z5NOqiyQvZ0IUiW0RWaw=',
    'albsig_lang': 'https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGC9uHXmUq81F6t-TT9WKRJ0yLZrBEy3WiL63qcMbTSTPZkhbfHfd7D75jCFyDH5-PEj59SQ5gj62scNzTEZAbFZn4EueTRuMoi_vC2iGcC0vVE8-HGeMhLEKS2rNzcvFdqUwsSKjgwtHjT-yN9IZU9z2R38Z7ZNBAGLHxBAHOPIPjk15SU1ihQJr0SQ9A9yQwm9H82r6FDTR-MCc0Envy9',
    'jena_toefl': 'https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF7xFKFxV2QI9cwa2RsO2L4rxu0OzZNlS-Nls3lMmq5-p0N_uCbkeLI7jzEZUxLrQsl650QDST_0ksO0N47C7bnVlGBDNaZ4Ch19Mx-aDWpJzPcaNFoYC8y98xS0tIkhEvE25T7jZ8nvh7-tywzqMMaDS4GSFKVLXfHi7PZCTA8924=',
    'bielefeld_dl': 'https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHrkZvuT6rNcq64akdqjsCPcKJoMI7cGGxK3FHB8Vpji0xG8gMO6gI9yjJfbkqlZKy5OLYh2e39BZmmlPwgmHuLZDEY3C89c4JPTo9ffjPxghHlXiiALM2aKDUQttnOpLaoRObh_7tL0dfkZUDKT7meJunL30EF34nSvw6j4P4Qmz9eVU2dQJ-zULP5i4eSGLKABPfLGf2teSV5dyU8p94ZsJ4yFLQI8aRqh2HY_pXRAG0FBhKY7R3wtIE0tJBd_kGBcGcYcnWeMUukf2duJMfmXSvtMN4k67aj',
}

for k, u in urls.items():
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=20, context=ctx) as r:
            html = r.read().decode('utf-8', errors='replace')
            p = TextExtractor()
            p.feed(html)
            txt = re.sub(r'\n{2,}', '\n', ''.join(p.parts))
            with open(f'scratch/sub2_{k}.txt', 'w', encoding='utf-8') as f:
                f.write(f'URL: {r.geturl()}\n\n{txt}')
            print(k, r.status, r.geturl(), len(txt))
    except Exception as e:
        print(k, 'ERR', e)

print('\n=== BIELEFELD INTL APP ===')
txt = open('scratch/sub2_bielefeld_intl_app.txt', encoding='utf-8').read()
for kw in ['uni-assist', 'deadline', '15 July', '15.07', 'Master', 'fee', 'VPD']:
    i = txt.lower().find(kw.lower())
    if i != -1:
        print(f'[{kw}]:', txt[max(0,i-100):i+300].replace('\n', ' '))
