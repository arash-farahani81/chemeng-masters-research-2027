import urllib.request, re, ssl, json, html as html_mod, time

ctx = ssl._create_unverified_context()

def get_next_text(url):
    for attempt in range(3):
        try:
            raw = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), context=ctx, timeout=25).read().decode("utf-8", errors="ignore")
            break
        except Exception as e:
            if attempt == 2: return f"ERROR: {e}"
            time.sleep(2)
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', raw, re.S)
    if not m:
        return ""
    data = json.loads(m.group(1))
    strings = []
    def walk(obj):
        if isinstance(obj, str):
            if len(obj) > 15 and not obj.startswith(("http", "/", "data:", "{")):
                clean = re.sub(r"<[^>]+>", " ", html_mod.unescape(obj))
                clean = re.sub(r"\s+", " ", clean).strip()
                if clean:
                    strings.append(clean)
        elif isinstance(obj, list):
            for x in obj: walk(x)
        elif isinstance(obj, dict):
            for k, v in obj.items():
                if k not in ("settings", "header", "footer", "navigation", "breadcrumbs"):
                    walk(v)
    walk(data)
    return "\n".join(strings)

urls = {
    "aau_bioeng": "https://www.en.aau.dk/education/master/bioengineering",
    "aau_biotech": "https://www.en.aau.dk/education/master/biotechnology",
    "aau_chemeng": "https://www.en.aau.dk/education/master/chemical-engineering",
    "aau_energy_thermal": "https://www.en.aau.dk/education/master/energy-engineering/thermal-energy-and-process-engineering",
    "aau_energy_main": "https://www.en.aau.dk/education/master/energy-engineering",
    "aau_water": "https://www.en.aau.dk/education/master/water-environmental-engineering",
}

with open("scratch/aau_progs_next.txt", "w", encoding="utf-8") as f:
    for k, u in urls.items():
        t = get_next_text(u)
        f.write(f"=== {k} ({u}) len={len(t)} ===\n{t}\n\n")
        print(f"OK {k}: len={len(t)}")
