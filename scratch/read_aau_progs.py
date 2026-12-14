with open("scratch/aau_progs_next.txt", "r", encoding="utf-8") as f:
    text = f.read()

for sec in text.split("=== "):
    if not sec.strip(): continue
    lines = [l.strip() for l in sec.splitlines() if l.strip()]
    print("***", lines[0])
    for l in lines[1:]:
        low = l.lower()
        if any(w in low for w in ["admission requirement", "qualifying", "bachelor", "ects", "ranking", "selection", "motivation", "cv", "recommendation", "interview", "restricted", "experimental", "chemical engineering", "biotechnology", "thermal", "water", "september", "study start"]):
            if len(l) > 25 and not l.startswith(("See the list", "Read more", "Meet AAU")):
                print("  ", l[:300])
    print()
