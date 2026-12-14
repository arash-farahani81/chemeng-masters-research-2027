with open("scratch/aau_next_extracted.txt", "r", encoding="utf-8") as f:
    lines = [l.strip() for l in f.read().splitlines() if l.strip()]

seen = set()
for l in lines:
    low = l.lower()
    if any(w in low for w in ["toefl", "ielts", "8892", "ets", "4,5", "4.5", "85", "motivation", "cv", "curriculum vitae", "recommendation", "reference", "course description", "transcript", "diploma", "200 eur", "150 eur", "15 january", "january 15", "verify", "upload", "open"]):
        if l not in seen:
            seen.add(l)
            print("  ", l[:280])
