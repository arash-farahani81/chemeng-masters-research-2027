import json
import jsonschema

def main():
    with open("SCHEMA.json", "r", encoding="utf-8") as f:
        schema = json.load(f)

    with open("data/shards/de_verified.json", "r", encoding="utf-8") as f:
        verified = json.load(f)

    with open("data/shards/de_excluded.json", "r", encoding="utf-8") as f:
        excluded = json.load(f)

    with open("europe_nw_candidates.json", "r", encoding="utf-8") as f:
        nw = json.load(f)

    expected_ids = {
        p["id"] for p in nw["programs"]
        if p.get("country") == "Germany" and p.get("relevance_priority") == "P1_core"
    }

    print(f"Verified count: {len(verified)}")
    print(f"Excluded count: {len(excluded)}")
    print(f"Total (verified + excluded): {len(verified) + len(excluded)} (expected: {len(expected_ids)})")

    assert len(verified) + len(excluded) == 63, f"Expected 63 total, got {len(verified) + len(excluded)}"

    seen_ids = set()
    for idx, prog in enumerate(verified):
        jsonschema.validate(instance=prog, schema=schema)
        assert prog["deadline_non_eu"] >= "2026-12-27", f"{prog['id']} deadline {prog['deadline_non_eu']} < 2026-12-27"
        seen_ids.add(prog["id"])

    for prog in excluded:
        seen_ids.add(prog["id"])

    missing = expected_ids - seen_ids
    extra = seen_ids - expected_ids
    print(f"Missing IDs: {len(missing)}, Extra IDs: {len(extra)}")
    if missing:
        print("Missing:", sorted(missing))
    if extra:
        print("Extra:", sorted(extra))
    assert not missing and not extra, "ID mismatch!"
    print("DE SHARD VALIDATION PASSED: 100% schema valid & 63/63 accounted for.")

if __name__ == "__main__":
    main()
