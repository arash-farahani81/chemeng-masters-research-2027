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
    ('epfl_online', 'https://www.epfl.ch/education/admission/admission-2/master-admission-criteria-application/online-application/'),
    ('epfl_faq', 'https://www.epfl.ch/education/admission/admission-2/frequently-asked-questions/'),
    ('epfl_fellowship', 'https://www.epfl.ch/education/master/master-excellence-fellowships/'),
    ('uzh_cms_apply', 'https://www.ms-cms.uzh.ch/en/howtoapply.html'),
    ('uzh_cms_gen', 'https://www.ms-cms.uzh.ch/en/generalinformation.html'),
    ('uzh_cms_det', 'https://www.ms-cms.uzh.ch/en/detailedinformation.html'),
    ('unifr_adm_for', 'https://www.unifr.ch/studies/en/admission/admission-master/admission-master-foreign.html'),
    ('unifr_fees', 'https://www.unifr.ch/studies/en/organisation/administrative-services-unifr-students/university-fees/'),
    ('unibe_masters', 'https://www.unibe.ch/studies/programs/masters/programs/index_eng.html'),
    ('hesso_apply', 'https://www.hes-so.ch/en/master/hes-so-master/programmes/apply-mls'),
    ('hesso_faq', 'https://www.hes-so.ch/en/master/hes-so-master/faq'),
]

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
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
