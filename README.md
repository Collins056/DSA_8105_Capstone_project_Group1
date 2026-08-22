# DSA_8105_Capstone_project_Group1 (Health Facility Data-Quality Auditor)
## Problem

A county health department receives reports from health facilities containing expected records, complete records, submission timeliness, and error counts. Some records may contain missing, negative, or logically inconsistent values.

This project develops a **menu-driven Python program** to validate the records and analyse facility data quality.
## Objectives

The program will:

* Store and validate health facility records.
* Identify and report invalid records with reasons.
* Calculate completeness for facilities as (Completeness = (Complete Records / Expected Records) × 100)
* Classify facilities as:

  * **Excellent:** ≥ 90%
  * **Satisfactory:** 75%–<90%
  * **Needs Improvement:** <75%, based on completeness. 
* Count facilities in each classification.
* Identify the highest and lowest completeness.
* Count on-time submissions.
* Display total, valid, and invalid record counts.
* Provide a formatted summary.

## Validation Rules

A record is valid when:

1. Facility ID and facility name are provided.
2. Expected records are greater than zero.
3. Complete records are not negative.
4. Error count is not negative.
5. Complete records do not exceed expected records.

Invalid records must be rejected and displayed with the reason for rejection.

## Program Requirements

* Python / Core Python only
* Menu-driven program
* Use a `while` loop for the menu
* Use `input()` for user selections
* Use `if–elif–else` for menu control
* Each menu option calls a separate function
* Use `break` to exit the program
* Invalid menu selections return the user to the menu
* Prepare pseudocode or a flowchart before coding

## Running the Program

1. Open the Python program in your Python environment.
2. Run the program.
3. Select an option from the menu.
4. Follow the instructions displayed.
5. Select **Exit** when finished.

No external libraries such as **pandas** or **numpy** are required.

## Dataset

**Worksheet:** `01_Health_Quality`

The dataset contains health facility information including facility ID, facility name, expected records, complete records, timeliness, error count, and facility type.
