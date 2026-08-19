""" 
Health Facility Data-Quality Auditor
MSc Fundamentals of Programming - Capstone Project 1

Language: Python 3
Libraries: core Python only, plus openpyxl for reading the .xlsx workbook.
"""

from pathlib import Path

import openpyxl

DATA_FILE = Path(__file__).resolve().parent / "group_1.xlsx"


# ---------------------------------------------------------------------------
# 1. DATA LOADING  (Member 1)
# ---------------------------------------------------------------------------
def load_data(filepath, sheet_name=None):
    """Read the health-facility worksheet into a list of dictionaries."""
    workbook = openpyxl.load_workbook(filepath, data_only=True)
    worksheet = workbook[sheet_name] if sheet_name else workbook.active

    rows = list(worksheet.iter_rows(values_only=True))
    headers = rows[0]
    records = []
    for row in rows[1:]:
        if all(value is None for value in row):
            continue
        record = dict(zip(headers, row))
        records.append(record)
    return records


# ---------------------------------------------------------------------------
# 2. VALIDATION  (Member 2)
# ---------------------------------------------------------------------------
def is_number(value):
    """True for int/float values, excluding booleans (bool is a subclass of int)."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def validate_record(record):
    """Return a list of rejection reasons for a record (empty list = valid)."""
    reasons = []

    facility_id = record.get("facility_id")
    facility_name = record.get("facility_name")
    expected = record.get("expected_records")
    complete = record.get("complete_records")
    errors = record.get("error_count")

    if facility_id is None or str(facility_id).strip() == "":
        reasons.append("Missing facility ID")

    if facility_name is None or str(facility_name).strip() == "":
        reasons.append("Missing facility name")

    if not is_number(expected):
        reasons.append("Expected records missing or not numeric")
    elif expected <= 0:
        reasons.append("Expected records must be greater than zero")

    if not is_number(complete):
        reasons.append("Complete records missing or not numeric")
    elif complete < 0:
        reasons.append("Complete records cannot be negative")

    if not is_number(errors):
        reasons.append("Error count missing or not numeric")
    elif errors < 0:
        reasons.append("Error count cannot be negative")

    if is_number(expected) and is_number(complete) and expected > 0 and complete > expected:
        reasons.append("Complete records exceed expected records")

    return reasons


def validate_records(records):
    """Split records into (valid_records, invalid_records)."""
    valid_records = []
    invalid_records = []
    for record in records:
        reasons = validate_record(record)
        if reasons:
            invalid_records.append((record, reasons))
        else:
            valid_records.append(record)
    return valid_records, invalid_records


def view_invalid_records(invalid_records):
    print("\n--- INVALID RECORDS ---")
    if not invalid_records:
        print("No invalid records found.")
        return
    for record, reasons in invalid_records:
        facility_id = record.get("facility_id", "UNKNOWN")
        facility_name = record.get("facility_name", "UNKNOWN")
        print(f"{facility_id} - {facility_name}:")
        for reason in reasons:
            print(f"    - {reason}")


# ---------------------------------------------------------------------------
# 3. COMPLETENESS ANALYSIS  (Member 3)
# ---------------------------------------------------------------------------
def calculate_completeness(record):
    """completeness = complete_records / expected_records * 100"""
    return (record["complete_records"] / record["expected_records"]) * 100


def classify_completeness(pct):
    """Excellent (>=90), Satisfactory (75-<90), Needs improvement (<75)."""
    if pct >= 90:
        return "Excellent"
    elif pct >= 75:
        return "Satisfactory"
    else:
        return "Needs improvement"


def build_analysis(valid_records):
    """Attach completeness_pct and classification to a copy of each valid record."""
    analysis = []
    for record in valid_records:
        pct = calculate_completeness(record)
        entry = dict(record)
        entry["completeness_pct"] = pct
        entry["classification"] = classify_completeness(pct)
        analysis.append(entry)
    return analysis


def analyse_facility_completeness(analysis):
    print("\n--- FACILITY COMPLETENESS ANALYSIS ---")
    if not analysis:
        print("No valid records to analyse.")
        return

    header = f"{'ID':<6}{'Facility':<20}{'Completeness':>13}   {'Classification'}"
    print(header)
    print("-" * len(header))
    for entry in analysis:
        print(f"{entry['facility_id']:<6}{entry['facility_name']:<20}"
              f"{entry['completeness_pct']:>12.1f}%   {entry['classification']}")

    counts = {"Excellent": 0, "Satisfactory": 0, "Needs improvement": 0}
    for entry in analysis:
        counts[entry["classification"]] += 1

    highest = max(analysis, key=lambda e: e["completeness_pct"])
    lowest = min(analysis, key=lambda e: e["completeness_pct"])
    on_time_count = sum(1 for entry in analysis if entry.get("submitted_on_time") is True)

    print("\nClassification counts:")
    for category, count in counts.items():
        print(f"  {category:<20}{count}")

    print(f"\nHighest completeness: {highest['facility_name']} ({highest['completeness_pct']:.1f}%)")
    print(f"Lowest completeness:  {lowest['facility_name']} ({lowest['completeness_pct']:.1f}%)")
    print(f"On-time submissions:  {on_time_count} of {len(analysis)}")


# ---------------------------------------------------------------------------
# 4. IMPROVEMENT REPORTING  (Member 4)
# ---------------------------------------------------------------------------
def view_facility_records(valid_records):
    print("\n--- VALID FACILITY RECORDS ---")
    if not valid_records:
        print("No valid records to display.")
        return
    header = (f"{'ID':<6}{'Facility':<20}{'County':<12}{'Expected':>10}"
              f"{'Complete':>10}{'On time':>9}{'Errors':>8}{'Type':<15}")
    print(header)
    print("-" * len(header))
    for r in valid_records:
        print(f"{r['facility_id']:<6}{r['facility_name']:<20}{r['county']:<12}"
              f"{r['expected_records']:>10}{r['complete_records']:>10}"
              f"{str(r['submitted_on_time']):>9}{r['error_count']:>8}{r['facility_type']:<15}")


def view_facilities_requiring_improvement(analysis):
    print("\n--- FACILITIES REQUIRING IMPROVEMENT (Needs improvement, <75%) ---")
    needing_improvement = [e for e in analysis if e["classification"] == "Needs improvement"]
    if not needing_improvement:
        print("No facilities currently fall below 75% completeness.")
        return
    for entry in needing_improvement:
        print(f"{entry['facility_id']:<6}{entry['facility_name']:<20}"
              f"{entry['completeness_pct']:>6.1f}%   ({entry['county']})")


def find_facility(analysis, search_term):
    """Search analysis records by facility ID or facility name (case-insensitive,
    partial match on name). Returns a list of matches (possibly empty)."""
    search_term = search_term.strip().lower()
    matches = []
    for entry in analysis:
        if str(entry["facility_id"]).lower() == search_term:
            matches.append(entry)
        elif search_term in str(entry["facility_name"]).lower():
            matches.append(entry)
    return matches


# ---------------------------------------------------------------------------
# 5. MENU SYSTEM, SUMMARY & INTEGRATION  (Member 5)
# ---------------------------------------------------------------------------
def view_dataset_summary(records, valid_records, invalid_records, analysis):
    print("\n--- DATASET SUMMARY ---")
    total = len(records)
    valid = len(valid_records)
    invalid = len(invalid_records)

    print(f"Total records:   {total}")
    print(f"Valid records:   {valid}")
    print(f"Invalid records: {invalid}")

    if analysis:
        avg_completeness = sum(e["completeness_pct"] for e in analysis) / len(analysis)
        on_time_count = sum(1 for e in analysis if e.get("submitted_on_time") is True)
        counts = {"Excellent": 0, "Satisfactory": 0, "Needs improvement": 0}
        for entry in analysis:
            counts[entry["classification"]] += 1

        print(f"Average completeness: {avg_completeness:.1f}%")
        print(f"On-time submissions:  {on_time_count} of {len(analysis)}")
        print("Facilities per classification:")
        for category, count in counts.items():
            print(f"  {category:<20}{count}")
    else:
        print("No valid records available for completeness statistics.")


def display_menu():
    print("\n==================================")
    print(" HEALTH FACILITY DATA-QUALITY AUDITOR")
    print("==================================")
    print("1. View facility records")
    print("2. Analyse facility completeness")
    print("3. View facilities requiring improvement")
    print("4. View invalid records")
    print("5. View dataset summary")
    print("6. Exit")


def main():
    records = load_data(DATA_FILE)
    valid_records, invalid_records = validate_records(records)
    analysis = build_analysis(valid_records)

    while True:
        display_menu()
        choice = input("Enter selection: ").strip()

        if choice == "1":
            view_facility_records(valid_records)
        elif choice == "2":
            analyse_facility_completeness(analysis)
        elif choice == "3":
            view_facilities_requiring_improvement(analysis)
        elif choice == "4":
            view_invalid_records(invalid_records)
        elif choice == "5":
            view_dataset_summary(records, valid_records, invalid_records, analysis)
        elif choice == "6":
            print("Program closed.")
            break
        else:
            print("Invalid selection. Please try again.")


if __name__ == "__main__":
    main()
