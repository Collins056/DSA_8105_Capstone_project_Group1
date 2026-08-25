#creating the Menu for the program and calling the functions to display the data and analysis results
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
