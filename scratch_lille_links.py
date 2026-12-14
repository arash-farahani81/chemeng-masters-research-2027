import urllib.request, ssl, re
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
req = urllib.request.Request('https://centralelille.fr/en/formation/masters/master-iracm/', headers={'User-Agent': 'Mozilla/5.0'})
html = urllib.request.urlopen(req, timeout=15, context=ctx).read().decode('utf-8', errors='replace')
for m in re.findall(r'href=["\']([^"\']+)["\'][^>]*>([^<]*(?:candidat|apply|etude|fee|inscription)[^<]*)<', html, re.I):
    print(m)
