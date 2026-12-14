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
    ('unibe_fees1', 'https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEgSY69n3inWwsKKBT7GtPKDrEFAnI_249LSb6gKSenfYxVa0ZrXeIcBu7gZGXo-wqxz1gexuUZ8dGVine4de2WjU431W2tDi3--dHJDyqjpL6mwa-eeds5-jh2eA6dmyeDuAVOpgmEO5RwcZJwk-OvgXB1vZmLP6W37ULOW9NWNOnzb724z7XRH3WK39CfmzJs9vS9BLIhcstHmJIn'),
    ('unibe_fees2', 'https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFxdzEnh5_xdSi-T4-leiIaWHCEpeH4l411OkAGPbvc_VwvdyNPcEbSbT1Ph1GG39Qifyj5418AZBMMMnRSb9dvI-jPj0O00TNQNICmIfz0P9kGCkZ4qInf8RGuxYvJucFGeUWhwq22HnXBtE_oPs2pw9YDSjF4_cl0vx17cY6AVQfv8ledX1OvacIZR6eF4R1YZykvLwRQTmJIVeZuDA=='),
    ('unibe_toefl_html', 'https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFvI1VxW0fJG6WKIoiONWQjIhIGaiO7YGrkn2JPCnvdyi927lY3iIUECSiFB5hAgLLsbeEpAWjiGHD9cbYL2joeUIfp7DCzz2tCM9GtnB9ZEBmvb0KxnkRQQ9YtZ42aRrOspvpBxLOitM4R_b73D_77BV-CqXz8rdh2paJKKOFX-zjcl_FnhvNH6FLaekvfzEmulbEF9cvXQDrRuNC0lfX_XSn9yHPWGELDQuiX'),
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
