import json
import jsonschema

def main():
    with open("SCHEMA.json", "r", encoding="utf-8") as f:
        schema = json.load(f)

    with open("data/shards/nl_be_ch_at_verified.json", "r", encoding="utf-8") as f:
        verified = json.load(f)

    with open("data/shards/nl_be_ch_at_excluded.json", "r", encoding="utf-8") as f:
        excluded = json.load(f)

    with open("europe_nw_candidates.json", "r", encoding="utf-8") as f:
        nw = json.load(f)

    targets = {"Netherlands", "Belgium", "Switzerland", "Austria"}
    expected_ids = {
        p["id"].rstrip("-") for p in nw["programs"]
        if p.get("country") in targets and p.get("relevance_priority") == "P1_core"
    }

    print(f"Verified count: {len(verified)}")
    print(f"Excluded count: {len(excluded)}")
    print(f"Total (verified + excluded): {len(verified) + len(excluded)} (expected: {len(expected_ids)})")

    assert len(verified) + len(excluded) == len(expected_ids), f"Expected {len(expected_ids)} total, got {len(verified) + len(excluded)}"

    seen_ids = set()
    for prog in verified:
        jsonschema.validate(instance=prog, schema=schema)
        assert prog["deadline_non_eu"] >= "2026-12-27", f"{prog['id']} deadline {prog['deadline_non_eu']} < 2026-12-27"
        seen_ids.add(prog["id"].rstrip("-"))

    for prog in excluded:
        seen_ids.add(prog["id"].rstrip("-"))

    missing = expected_ids - seen_ids
    extra = seen_ids - expected_ids
    print(f"Missing IDs: {len(missing)}, Extra IDs: {len(extra)}")
    if missing:
        print("Missing:", sorted(missing))
    if extra:
        print("Extra:", sorted(extra))
    assert not missing and not extra, "ID mismatch!"
    print("NL/BE/CH/AT SHARD VALIDATION PASSED: 100% schema valid & 53/53 accounted for.")

if __name__ == "__main__":
    main()
