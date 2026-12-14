with open("scratch/final_details.txt", "r", encoding="utf-8") as f:
    text = f.read()

for sec in text.split("=== "):
    if not sec.strip() or "ERROR" in sec[:80]: continue
    lines = [l.strip() for l in sec.splitlines() if l.strip()]
    print("***", lines[0])
    for l in lines[1:]:
        low = l.lower()
        if any(w in low for w in ["biotech", "chemical", "engineering", "eur", "dkk", "toefl", "85", "8892", "ets", "code", "upload", "mybest", "home", "150", "200", "15 january", "january 15", "motivation", "cv", "recommendation", "gpa", "iran", "scholarship", "waiver", "deadline", "faculty of", "natural", "technical"]):
            print("  ", l[:220])
    print()
