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
def get_links(u):
    html = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), context=ctx, timeout=15).read().decode("utf-8", errors="ignore")
    lf = LinkFinder()
    lf.feed(html)
    return lf.links, html

print("=== AU TUITION LINK ===")
for t, h in get_links("https://masters.au.dk/tuitionfees")[0]:
    if "2027" in t or "rate" in t.lower():
        print(t, "->", h)

print("=== AAU MASTER NON-EU LINK ===")
for t, h in get_links("https://www.en.aau.dk/education/apply/master")[0]:
    if any(k in (t + h).lower() for k in ["non-eu", "tuition", "language", "how-to", "apply"]):
        print(t, "->", h)

print("=== SDU FEES LINKS ===")
for t, h in get_links("https://www.sdu.dk/en/uddannelse/fees_and_funding")[0]:
    if any(k in (t + h).lower() for k in ["tuition", "fee", "scholarship"]):
        print(t, "->", h)

print("=== AAU PROGRAM ADMISSION LINKS ===")
for name, u in [
    ("aau_bioeng", "https://www.en.aau.dk/education/master/bioengineering"),
    ("aau_biotech", "https://www.en.aau.dk/education/master/biotechnology"),
    ("aau_chemeng", "https://www.en.aau.dk/education/master/chemical-engineering"),
    ("aau_energy", "https://www.en.aau.dk/education/master/energy-engineering"),
    ("aau_water", "https://www.en.aau.dk/education/master/water-environmental-engineering"),
]:
    links, _ = get_links(u)
    hits = [h for t, h in links if any(k in (t + h).lower() for k in ["admission", "requirement"]) and not h.startswith("#")]
    print(name, "->", list(dict.fromkeys(hits))[:6])
