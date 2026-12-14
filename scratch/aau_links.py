import urllib.request, re, ssl
from html.parser import HTMLParser

class LinkFinder(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.cur_href = None
        self.cur_text = []
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.cur_href = dict(attrs).get("href", "")
            self.cur_text = []
    def handle_data(self, data):
        if self.cur_href is not None: self.cur_text.append(data.strip())
    def handle_endtag(self, tag):
        if tag == "a" and self.cur_href is not None:
            txt = " ".join(self.cur_text).strip()
            self.links.append((txt, self.cur_href))
            self.cur_href = None

ctx = ssl._create_unverified_context()
html = urllib.request.urlopen(urllib.request.Request("https://www.en.aau.dk/education/apply/master/non-eu-applicants", headers={"User-Agent": "Mozilla/5.0"}), context=ctx, timeout=15).read().decode("utf-8", errors="ignore")
lf = LinkFinder()
lf.feed(html)
for t, h in lf.links:
    if any(k in (t+h).lower() for k in ["language", "toefl", "document", "general", "admission", "require", "dans"]):
        print(t[:60], "->", h)
