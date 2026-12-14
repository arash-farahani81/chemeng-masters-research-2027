import urllib.request, ssl, re, concurrent.futures, io
from html.parser import HTMLParser

ctx = ssl._create_unverified_context()

class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = False
        self.parts = []
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style', 'noscript', 'svg', 'nav', 'header', 'footer'):
            self.skip = True
    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'noscript', 'svg', 'nav', 'header', 'footer'):
            self.skip = False
        if tag in ('p', 'div', 'li', 'tr', 'h1', 'h2', 'h3', 'h4', 'br', 'td', 'th'):
            self.parts.append('\n')
    def handle_data(self, data):
        if not self.skip:
            t = data.strip()
            if t:
                self.parts.append(t + ' ')

urls = {
    # Albsig
    'albsig_intl': 'https://www.hs-albsig.de/studieninfos/bewerbung/bewerbung-sommersemester-2027/auslaendische-bewerber/',
    'albsig_adm_pdf': 'https://www.hs-albsig.de/fileadmin/user_upload/hsas/LSI-Admission_Regulations.pdf',
    # Anhalt
    'anhalt_mob': 'https://www.hs-anhalt.de/en/degree-programs/mob.html',
    'anhalt_adm_req': 'https://www.hs-anhalt.de/en/study/paths-to-university/admission-requirements.html',
    'anhalt_your_app': 'https://www.hs-anhalt.de/en/study/paths-to-university/your-application.html',
    'anhalt_intl_app': 'https://www.hs-anhalt.de/en/international/application-for-international-students.html',
    # BTU
    'btu_app': 'https://www.b-tu.de/en/chemistry-ms/access-to-the-programme/application',
    'btu_adm': 'https://www.b-tu.de/en/chemistry-ms/access-to-the-programme/admission',
    'btu_lang_pdf': 'https://www-docs.b-tu.de/zulassung/public/universitaere/Merkblaetter_BA_MA/Sprachnachweise/MB_Sprachnachweis_Englisch_Language_Certificate_English.pdf',
    # Bielefeld
    'bielefeld_lang': 'https://www.uni-bielefeld.de/international/come-in/studium/studium-mit-abschluss/sprachkenntnisse/',
    'bielefeld_deadlines': 'https://www.uni-bielefeld.de/studium/studieninteressierte/bewerbung/termine-fristen/master',
    'bielefeld_reg_pdf': 'https://ekvv.uni-bielefeld.de/sinfo/publ/master-as/sustainablechemistry/pdf2',
    'bielefeld_intl': 'https://www.uni-bielefeld.de/international/come-in/studium/studium-mit-abschluss/',
    # Oldenburg
    'oldenburg_app': 'https://uol.de/en/ppre/application',
    'oldenburg_faq': 'https://uol.de/en/ppre/application/faq',
    'oldenburg_fees': 'https://uol.de/en/students/fees',
    'oldenburg_reg_pdf': 'https://uol.de/f/5/inst/physik/stud/ppre/download/Curriculum_Pruefungsordnungen/Admission_Regulation_SuRE_2021.pdf',
    # Jena
    'jena_fee': 'https://www.eah-jena.de/en/international/international-students-applicants/application-processing-fee',
    'jena_adm_req': 'https://www.eah-jena.de/en/international/international-students-applicants/admission-requirements',
    'jena_app_info': 'https://www.eah-jena.de/en/international/international-students-applicants/application-information',
    'jena_pdf': 'https://www.eah-jena.de/fileadmin/user_upload/eah-jena.de/fachbereich/scitec/download/AMS_WT_Ma/Scitec_MA_Applied_Mat_Science_07_2025_web.pdf',
}

pdf_mod = None
for mod in ('fitz', 'pypdf', 'PyPDF2'):
    try:
        pdf_mod = __import__(mod)
        print('Using PDF module:', mod)
        break
    except ImportError:
        pass

def extract_pdf(data):
    if pdf_mod is None:
        return '[PDF binary, no PDF parser installed]'
    name = pdf_mod.__name__
    if name == 'fitz':
        doc = pdf_mod.open(stream=data, filetype='pdf')
        return '\n'.join(page.get_text() for page in doc)
    else:
        reader = pdf_mod.PdfReader(io.BytesIO(data))
        return '\n'.join(page.extract_text() or '' for page in reader.pages)

def fetch(item):
    k, u = item
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=25, context=ctx) as r:
            data = r.read()
            ct = r.headers.get('Content-Type', '')
            if 'pdf' in ct.lower() or u.lower().endswith('.pdf'):
                txt = extract_pdf(data)
            else:
                html = data.decode('utf-8', errors='replace')
                p = TextExtractor()
                p.feed(html)
                txt = re.sub(r'\n{2,}', '\n', ''.join(p.parts))
            return k, r.status, r.geturl(), len(txt), txt
    except Exception as e:
        return k, 'ERR', u, 0, str(e)

with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
    results = list(ex.map(fetch, urls.items()))

for k, status, final_url, ln, txt in results:
    print(f'{k}: {status} | {ln} chars | {final_url}')
    with open(f'scratch/sub_{k}.txt', 'w', encoding='utf-8') as f:
        f.write(f'URL: {final_url}\n\n{txt}')
