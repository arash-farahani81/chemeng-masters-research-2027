import urllib.request, re, ssl
ctx = ssl._create_unverified_context()
for u in [
    "https://www.en.aau.dk/education/apply/master/language-requirements",
    "https://www.en.aau.dk/education/apply/language-requirements",
    "https://www.en.aau.dk/education/apply/master/non-eu-applicants",
]:
    try:
        html = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), context=ctx, timeout=15).read().decode("utf-8", errors="ignore")
        print("OK:", u, "len=", len(html))
        for m in re.finditer(r"TOEFL|8892|MyBest|motivation|recommendation|curriculum vitae|CV", html, re.I):
            s = re.sub(r"<[^>]+>", " ", html[max(0, m.start()-80):m.end()+250])
            s = re.sub(r"\s+", " ", s)
            print("  MATCH:", s[:220])
    except Exception as e:
        print("ERR:", u, e)
