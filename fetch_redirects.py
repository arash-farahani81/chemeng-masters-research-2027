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
    ('unifr_chem_redirect', 'https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHPKx6wHqZ5KM3CSWQFB4JT8t6FZ4BqKULJAbVMqxLT6XsumQYPUdaZ_4k3KfFu7_fUgiC7KX29pTqMOUEMKJiBegVwmasnHa5G9V9aAF4ELBsdpjppjziCJkgwvKzXwZ4TNlMrxXE='),
    ('epfl_tuition_redirect', 'https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFQvtvBvOKD9gKHquBRx4Uo_kSGoN7dOGKeLztx6bja9QnBBJZRMFVE7d_fdGPJ4jwoB57JIymZ8fR29s2swSa3Ru1bLbKIS451Vu-Le8IuSdmjqGqbZm0-4DWbp4JhOZwg2ZmuxxExEcc-Ea-rCbfrBQZsCBSNahjlCgLIszPcfyGOTiKkfc4nDvrmvSd2wnhVqVWaGwKI'),
    ('unibe_toefl_redirect', 'https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG3BCxUm-fVwIR-KHlx-LrG-vby4X0zfXI3BCLgPMFwTAG29KJEKP0Yk2pzvnSq9CpFjUUJMNnPUCJililDrCRI1s6Hrrkw5L-fSR6VAh6gug92ANFy-Z1av0TjZcfeZrKApuYSQfdlzyUjq_PXPDWOHR3EJ9jAzPvmMosWnlJLYz5H9cXOe0SyAiMKTrmT_YiHIGGzJ_X0gdWqT6GOLaQKCkjL6Y5mwDqIXQE='),
    ('unibe_deadlines_redirect', 'https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELw2PKLUozFK_fZfXVzmv7kjNlHcDKns6GHZ4EmUq4c0i1sPPVqrG_abJ701b32jUWgjRXa5uM8Oh4OjHyMlTRS8Uxws9mKmOqLAa0p8Zev_UayruZnbtXEhbVXNkc8PSfeRYrp0_JRPu6GdiYwaADft_8l5k='),
    ('unifr_chem_eng_redirect', 'https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGFZuGnyTRzg-aZ3EHpjp0ymXyF4EHdyNqPJmB2cg7DJYV4UAYeOzP7kWNqP0NdX2aih1t57_d0g8KAkxZnouEUL_Ung3Y_MK7PgO7UiyxkLZzkVbem0OpAgQmuE5oHjGFyr9lHLMBhlIfCEwf9QP0qeSZ6Vp4BpDYulOdLouMW91WqSDhdnQIi50pTQa8gIzoZAsJhp76nOMW1VpGIjRuzDHOAga0xBSQ='),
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
