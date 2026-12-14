import urllib.request, re, ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def get_links(url, pattern):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, context=ctx, timeout=15) as r:
            html = r.read().decode("utf-8", errors="ignore")
            links = sorted(set(re.findall(r'href=["\']([^"\']+)["\']', html)))
            print("===", url, "-> final:", r.geturl(), "===")
            for l in links:
                if re.search(pattern, l, re.I):
                    print(" ", l)
    except Exception as e:
        print("===", url, "ERR:", e)

get_links("https://www.unibe.ch/studies/programs/masters/programs/index_eng.html", r"chem|molecular")
get_links("https://www.unibe.ch/landing_pages/students/index_eng.html", r"application|admission|tuition|fee|deadline|language|toefl")
get_links("https://www.unifr.ch/studies/en/", r"chem|master")
get_links("https://www.epfl.ch/education/studies/en/", r"tuition|fee")
