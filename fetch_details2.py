import urllib.request, re, ssl
from html.parser import HTMLParser

class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = False
        self.parts = []
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style', 'noscript'):
            self.skip = True
    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'noscript'):
            self.skip = False
        elif tag in ('p', 'div', 'li', 'h1', 'h2', 'h3', 'h4', 'tr', 'td', 'th', 'br'):
            self.parts.append('\n')
    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

urls = [
    ('unibe_chem', 'https://www.philnat.unibe.ch/studies/study_programs/master_s_in_chemistry_and_molecular_sciences/index_eng.html'),
    ('epfl_tut2', 'https://www.epfl.ch/education/studies/en/tuition-fees-and-living-costs/'),
    ('epfl_tut3', 'https://www.epfl.ch/education/studies/en/financing-your-studies/tuition-fees/'),
    ('epfl_lang', 'https://www.epfl.ch/education/studies/en/rules-and-procedures/teaching_languages/'),
]

headers = {'User-Agent': 'Mozilla/5.0'}
for name, url in urls:
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, context=ctx, timeout=15) as r:
            html = r.read().decode('utf-8', errors='ignore')
            p = TextExtractor()
            p.feed(html)
            text = re.sub(r'[ \t]+', ' ', ''.join(p.parts))
            text = re.sub(r'\n\s*\n+', '\n', text)
            with open(f'C:/Users/Foad/Desktop/New folder/{name}.txt', 'w', encoding='utf-8') as f:
                f.write(f'URL: {r.geturl()}\n' + text)
            print(f'{name}: OK ({r.status}, {len(text)} chars, final={r.geturl()})')
    except Exception as e:
        print(f'{name}: ERR {e}')
