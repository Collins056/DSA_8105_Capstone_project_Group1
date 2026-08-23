""" 
Health Facility Data-Quality Auditor
MSc Fundamentals of Programming - Capstone Project 1

Language: Python 3
Libraries: core Python only, plus openpyxl for reading the .xlsx workbook.
"""

from pathlib import Path

import openpyxl

DATA_FILE = Path(__file__).resolve().parent / "group_1.xlsx"

# Data Loading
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



#Analysis for Completeness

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


