with open("scratch/aau_progs_next.txt", "r", encoding="utf-8") as f:
    text = f.read()

for sec in text.split("=== "):
    if not sec.strip(): continue
    lines = [l.strip() for l in sec.splitlines() if l.strip()]
    print("***", lines[0])
    for i, l in enumerate(lines):
        if "individual academic assessment" in l.lower() or "selection criteria" in l.lower() or "restricted admission" in l.lower() or "limited number of study places" in l.lower() or "motivation" in l.lower() or "ects" in l.lower():
            if len(l) > 40 and "New Master’s options" not in l:
                print("  ", l)
    print()
