with open("scratch/final_details.txt", "r", encoding="utf-8") as f:
    text = f.read()

sec = [s for s in text.split("=== ") if s.startswith("aau_noneu")][0]
lines = [l.strip() for l in sec.splitlines() if l.strip()]
for i, l in enumerate(lines):
    if any(w in l.lower() for w in ["document", "toefl", "english", "language", "ets", "motivation", "cv", "recommend", "transcript", "diploma", "upload", "verify", "8892", "85"]):
        print(f"{i}: {l[:240]}")
