import urllib.request, re, ssl
from html.parser import HTMLParser

class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_skip = False
        self.text = []
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript"): self.in_skip = True
    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript"): self.in_skip = False
        if tag in ("p", "div", "li", "h1", "h2", "h3", "h4", "tr", "br", "td", "th"): self.text.append("\n")
    def handle_data(self, data):
        if not self.in_skip: self.text.append(data)

ctx = ssl._create_unverified_context()
def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, context=ctx, timeout=20) as r:
        p = TextExtractor()
        p.feed(r.read().decode("utf-8", errors="ignore"))
        t = re.sub(r"[ \t]+", " ", "".join(p.text))
        t = re.sub(r"\n\s*\n+", "\n", t)
        return r.geturl(), t

urls = {
    "au_rates": "https://masters.au.dk/tuitionfees/current-tuition-fee-rates",
    "aau_noneu": "https://www.en.aau.dk/education/apply/master/non-eu-applicants",
    "sdu_tuition": "https://www.sdu.dk/en/uddannelse/fees_and_funding/tuition",
    "sdu_schol": "https://www.sdu.dk/en/uddannelse/fees_and_funding/scholarships",
    "aau_bioeng_adm": "https://www.en.aau.dk/education/master/bioengineering/admission-requirements",
    "aau_biotech_adm": "https://www.en.aau.dk/education/master/biotechnology/admission-requirements",
    "aau_chemeng_adm": "https://www.en.aau.dk/education/master/chemical-engineering/admission-requirements",
    "aau_energy_adm": "https://www.en.aau.dk/education/master/energy-engineering/admission-requirements",
    "aau_water_adm": "https://www.en.aau.dk/education/master/water-environmental-engineering/admission-requirements",
}

with open("scratch/final_details.txt", "w", encoding="utf-8") as f:
    for k, u in urls.items():
        try:
            fu, t = fetch(u)
            f.write(f"=== {k} ({fu}) len={len(t)} ===\n{t}\n\n")
            print(f"OK {k}: len={len(t)}")
        except Exception as e:
            f.write(f"=== {k} ERROR: {e} ===\n\n")
            print(f"ERR {k}: {e}")
