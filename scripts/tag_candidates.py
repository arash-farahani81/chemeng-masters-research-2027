import json
import os
import re
from collections import defaultdict

FILES = [
    "canada_candidates.json",
    "europe_nw_candidates.json",
    "europe_se_uk_candidates.json",
]

P2_KEYWORDS = [
    "molecular biology",
    "wood technology",
    "wood science",
    "food technology",
    "food science",
    "food engineering",
    "tissue engineering",
    "packaging design",
    "packaging",
    "civil engineering",
    "mechanical engineering",
    "nuclear engineering",
    "aerospace",
    "automotive",
    "electrical engineering",
    "computer science",
    "software",
    "part-time",
    "part time",
    "lightweight engineering",
    "biomedical technologies",
    "medical engineering",
    "georesources",
    "chemoinformatics",
    "analytical chemistry",
    "textile",
    "paper technology",
    "forestry",
    "agricultural",
    "marine",
    "mining",
]

P1_KEYWORDS = [
    "chemical engineering",
    "process engineering",
    "biochemical engineering",
    "bioprocess engineering",
    "bioprocess",
    "polymer engineering",
    "polymer",
    "catalysis",
    "membrane",
    "sustainable chemical",
    "green chemical",
    "petroleum",
    "refining",
    "oil and gas",
    "process technology",
    "chemical and process",
    "chemical & process",
    "chemical & biochemical",
    "chemical and biochemical",
    "chemical technology",
    "pharmaceutical engineering",
    "electrochemical",
    "reaction engineering",
    "separation",
    "industrial chemistry",
    "applied chemistry",
    "energy process",
    "hydrogen",
    "carbon capture",
    "biorefinery",
    "bioeconomy",
]


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (text or "").lower()).strip()


def classify_relevance(prog: dict) -> str:
    prog_name = (prog.get("program_name") or "").lower()
    cat = (prog.get("related_discipline_category") or "").lower()
    notes = (prog.get("notes") or "").lower()
    intake = (prog.get("upcoming_intake_and_deadline_status") or "").lower()
    combined = f"{prog_name} | {cat}"

    # Check explicit part-time incompatibility for Non-EU visas
    if "part-time" in prog_name or "part time" in prog_name or "part-time only" in notes or "part-time only" in intake:
        return "P2_adjacent"

    # Check P2 keywords in program name or category first if no strong P1 ChemEng/Process core
    has_p1_core = any(k in combined for k in [
        "chemical engineering",
        "process engineering",
        "biochemical engineering",
        "bioprocess",
        "polymer engineering",
        "catalysis",
        "membrane",
        "sustainable chemical",
        "green chemical",
        "petroleum",
        "refining",
        "pharmaceutical engineering",
        "chemical & process",
        "chemical and process",
        "chemical technology",
        "biorefinery",
    ])

    if has_p1_core:
        # Even if it mentions something else, a core ChemEng/Process/Polymer/Catalysis/Membrane/Refining degree is P1
        return "P1_core"

    if any(k in combined for k in P2_KEYWORDS):
        return "P2_adjacent"

    if any(k in combined for k in P1_KEYWORDS):
        return "P1_core"

    return "P2_adjacent"


def make_dedup_key(prog: dict) -> tuple:
    return (
        norm(prog.get("university_name", "")),
        norm(prog.get("program_name", "")),
        norm(prog.get("degree_type", "")),
    )


def main():
    seen_ids = set()
    seen_keys = set()
    summary = defaultdict(lambda: {"P1_core": 0, "P2_adjacent": 0, "total": 0})
    file_stats = []

    for fname in FILES:
        if not os.path.exists(fname):
            print(f"ERROR: Missing file {fname}")
            continue

        with open(fname, "r", encoding="utf-8") as f:
            data = json.load(f)

        programs = data.get("programs", [])
        deduped = []
        removed = 0

        for p in programs:
            pid = p.get("id", "").strip()
            key = make_dedup_key(p)

            if pid in seen_ids or key in seen_keys:
                removed += 1
                continue

            seen_ids.add(pid)
            seen_keys.add(key)

            rel = classify_relevance(p)
            p["relevance_priority"] = rel
            deduped.append(p)

            country = p.get("country", "Unknown")
            summary[country][rel] += 1
            summary[country]["total"] += 1

        data["programs"] = deduped
        if "metadata" in data:
            data["metadata"]["total_programs"] = len(deduped)
            data["metadata"]["countries_covered"] = sorted({p.get("country", "Unknown") for p in deduped})

        with open(fname, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        file_stats.append((fname, len(programs), len(deduped), removed))

    print("\n=== FILE INTEGRITY & DEDUPLICATION ===")
    for fname, orig, final, rem in file_stats:
        print(f"{fname:30s} | original: {orig:4d} | final: {final:4d} | duplicates_removed: {rem:3d}")

    print("\n=== CANDIDATE SUMMARY BY COUNTRY & RELEVANCE_PRIORITY ===")
    print(f"{'Country':40s} | {'P1_core':>8s} | {'P2_adjacent':>11s} | {'Total':>7s}")
    print("-" * 75)
    tot_p1 = tot_p2 = tot_all = 0
    for country in sorted(summary.keys()):
        c = summary[country]
        print(f"{country:40s} | {c['P1_core']:8d} | {c['P2_adjacent']:11d} | {c['total']:7d}")
        tot_p1 += c["P1_core"]
        tot_p2 += c["P2_adjacent"]
        tot_all += c["total"]
    print("-" * 75)
    print(f"{'TOTAL':40s} | {tot_p1:8d} | {tot_p2:11d} | {tot_all:7d}")


if __name__ == "__main__":
    main()
