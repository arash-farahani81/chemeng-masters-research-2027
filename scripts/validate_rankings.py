import json

FILES = [
    "canada_candidates.json",
    "europe_nw_candidates.json",
    "europe_se_uk_candidates.json",
]

REQUIRED_FIELDS = [
    "qs_world_rank",
    "qs_chemeng_subject_rank",
    "the_world_rank",
    "ranking_source_year",
]


def main():
    p1_unis = set()
    for fn in FILES:
        with open(fn, "r", encoding="utf-8") as f:
            data = json.load(f)
        for p in data.get("programs", []):
            if p.get("relevance_priority") == "P1_core":
                p1_unis.add(p["university_name"].strip())

    with open("data/university_rankings.json", "r", encoding="utf-8") as f:
        rankings = json.load(f)

    missing = sorted(p1_unis - set(rankings.keys()))
    invalid = []
    for u in sorted(p1_unis & set(rankings.keys())):
        rec = rankings[u]
        if not isinstance(rec, dict):
            invalid.append((u, "not a dict"))
            continue
        for field in REQUIRED_FIELDS:
            val = rec.get(field)
            if not isinstance(val, str) or not val.strip():
                invalid.append((u, f"empty/null {field}"))

    print(f"Total unique P1_core universities: {len(p1_unis)}")
    print(f"Total entries in data/university_rankings.json: {len(rankings)}")
    print(f"Missing universities: {len(missing)}")
    if missing:
        for m in missing:
            print(f"  MISSING: {m}")
    print(f"Invalid/empty entries: {len(invalid)}")
    if invalid:
        for u, reason in invalid:
            print(f"  INVALID: {u} -> {reason}")

    assert not missing and not invalid, "Validation failed!"
    print("VALIDATION PASSED: 100% coverage with zero null/empty values.")


if __name__ == "__main__":
    main()
