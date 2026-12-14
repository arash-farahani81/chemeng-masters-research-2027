# Research Workspace Handoff

- **Python executable:** `"C:\Program Files\Derivative\TouchDesigner\bin\python.exe"` (`requests` and `jsonschema` installed).
- **Schema & Profile:** `SCHEMA.json` (updated with relaxed `degree_type` and required `university_ranking`), `PROFILE.md` (`TODAY = 2026-12-13`, `CUTOFF_DATE = 2026-12-27`, AUT BSc ChemEng, GPA `14.7/20`).

## Completed & Validated Files
1. **Candidate Pools (tagged & deduplicated via `scripts/tag_candidates.py`):**
   - `canada_candidates.json` (107 total: 92 `P1_core`, 15 `P2_adjacent`)
   - `europe_nw_candidates.json` (244 total: 192 `P1_core`, 52 `P2_adjacent`)
   - `europe_se_uk_candidates.json` (164 total: 158 `P1_core`, 6 `P2_adjacent`)
2. **Norway Exclusion:** `data/norway_excluded.json` (all 6 universities passed Dec 1 / Nov 15, 2026 deadlines).
3. **University Rankings:** `data/university_rankings.json` (254/254 `P1_core` universities validated via `scripts/validate_rankings.py`).
4. **Verified Shards (`SCHEMA.json`-validated):**
   - **Germany (63/63):** `data/shards/de_verified.json` (62) + `data/shards/de_excluded.json` (1) — validated by `scripts/validate_de_shard.py`.
   - **Italy / Ireland / Spain / Portugal / non-UK EMJM (74/74):** `data/shards/it_ie_es_pt_verified.json` (60) + `data/shards/it_ie_es_pt_excluded.json` (14) — validated by `scripts/validate_it_ie_es_pt_shard.py`.
   - **NL / BE / CH / AT (53/53):** `data/shards/nl_be_ch_at_verified.json` (47) + `data/shards/nl_be_ch_at_excluded.json` (6) — validated by `scripts/validate_nl_be_ch_at_shard.py`.
   - **Nordics (44/44):** `data/shards/nordics_verified.json` (43) + `data/shards/nordics_excluded.json` (1) — validated by `scripts/validate_nordics_shard.py`.
   - **France (32/32):** `data/shards/fr_verified.json` (28) + `data/shards/fr_excluded.json` (4) — validated by `scripts/validate_fr_shard.py`.

## Remaining to Verify
1. **United Kingdom (84 `P1_core` programs):** Pre-grouped input ready in `data/uk_p1_grouped.json`; validator ready in `scripts/validate_uk_shard.py`. Output targets: `data/shards/uk_verified.json` & `data/shards/uk_excluded.json`.
2. **Canada (92 `P1_core` programs):** Pre-grouped input ready in `data/ca_p1_grouped.json`; validator ready in `scripts/validate_ca_shards.py`. Output targets: `data/shards/ca_ontario_*.json`, `ca_qc_atl_*.json`, `ca_west_*.json`, merged into `data/shards/canada_verified.json` & `data/shards/canada_excluded.json`.
3. **Final Merge & Ranking:** Merge all verified shards (`de`, `it_ie_es_pt`, `nl_be_ch_at`, `nordics`, `fr`, `uk`, `canada`) and run final ranking/shortlisting.
