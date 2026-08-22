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

