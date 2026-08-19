# Tests — Health Facility Data-Quality Auditor

Five completed tests covering normal, invalid, boundary, search and
menu-control behaviour, as required by the assignment brief. All tests
were run against `group_1.xlsx` using `main.py`.

| # | Test | Input / Condition | Expected Result | Actual Result | Status |
|---|------|-------------------|------------------|----------------|--------|
| 1 | Normal | Facility **F001** (Mwangaza HC, Nairobi, expected=800, complete=675, errors=1) — a fully valid record | Record is accepted and appears in `valid_records`; completeness = 84.4%, classified **Satisfactory** | Record accepted; completeness calculated as `84.4%`, classification `Satisfactory` — matches | Pass |
| 2 | Missing/Invalid | Facility **F006** (Mwangaza HC) has `complete_records = None` (blank cell) | Rejected with reason "Complete records missing or not numeric"; excluded from all calculations | `view_invalid_records()` output: `F006 - Mwangaza HC: - Complete records missing or not numeric`; record does not appear in `valid_records` | Pass |
| 3 | Boundary | Facility **F008** (Upendo Clinic, expected=900, complete=675) — completeness is exactly **75.0%**, the lower edge of Satisfactory | Classified as **Satisfactory** (75%–<90%), not Needs improvement | `classify_completeness(75.0)` returned `Satisfactory`; confirmed in `analyse_facility_completeness()` output: `F008 Upendo Clinic 75.0% Satisfactory` | Pass |
| 4 | Search | `find_facility(analysis, "F001")` (existing) and `find_facility(analysis, "F999")` (non-existing) | Existing ID returns the matching record; non-existing ID returns an empty result / not-found | `find_facility("F001")` returned the Mwangaza HC record; `find_facility("F999")` returned `[]` | Pass |
| 5 | Menu control | Enter `9` (invalid option) at the menu, then enter `6` (Exit) | Program prints "Invalid selection." and redisplays the menu after `9`; program prints "Program closed." and terminates after `6` | Output showed `Invalid selection. Please try again.` after `9`, menu redisplayed, then `Program closed.` after `6`, loop terminated | Pass |

## Additional invalid-record cases observed in the dataset

The dataset contains further anomalies beyond test #2, all correctly
rejected by `validate_record()`:

- **F011** — `expected_records = -900` → "Expected records must be
  greater than zero".
- **F012, F013, F018, F019, F020** — `complete_records` exceeds
  `expected_records` → "Complete records exceed expected records".

Total: 20 records supplied, 13 valid, 7 invalid — consistent across all
test runs.

## How to reproduce

```bash
python main.py
# Menu-control test: type 9, press Enter, then type 6, press Enter
```

```python
# Boundary / search tests (run from a Python shell in this folder)
from main import load_data, validate_records, build_analysis, find_facility

records = load_data("group_1.xlsx")
valid, invalid = validate_records(records)
analysis = build_analysis(valid)

print(find_facility(analysis, "F008"))   # boundary case
print(find_facility(analysis, "F001"))   # search — found
print(find_facility(analysis, "F999"))   # search — not found
```
