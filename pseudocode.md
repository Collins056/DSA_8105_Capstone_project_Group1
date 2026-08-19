START

    CREATE facility_records as a list of health facility records

    CREATE valid_records as an empty list
    CREATE invalid_records as an empty list


    // INITIALIZE COUNTERS

    SET total_records = 0
    SET valid_count = 0
    SET invalid_count = 0

    SET excellent_count = 0
    SET satisfactory_count = 0
    SET needs_improvement_count = 0

    SET on_time_count = 0


    // INITIALIZE HIGHEST AND LOWEST COMPLETENESS

    SET highest_completeness = NONE
    SET lowest_completeness = NONE

    SET highest_facility = NONE
    SET lowest_facility = NONE


    FOR each record in facility_records

        INCREMENT total_records by 1

        CREATE errors as an empty list


        // --------------------------------------------
        // VALIDATE FACILITY ID
        // --------------------------------------------

        IF facility_id is missing

            ADD "Facility ID is missing" to errors

        END IF


        // --------------------------------------------
        // VALIDATE FACILITY NAME
        // --------------------------------------------

        IF facility_name is missing

            ADD "Facility name is missing" to errors

        END IF


        // --------------------------------------------
        // VALIDATE EXPECTED RECORDS
        // --------------------------------------------

        IF expected_records is missing

            ADD "Expected records is missing" to errors

        ELSE IF expected_records <= 0

            ADD "Expected records must be greater than zero"
            to errors

        END IF


        // --------------------------------------------
        // VALIDATE COMPLETE RECORDS
        // --------------------------------------------

        IF complete_records is missing

            ADD "Complete records is missing" to errors

        ELSE IF complete_records < 0

            ADD "Complete records cannot be negative"
            to errors

        END IF


        // --------------------------------------------
        // VALIDATE ERROR COUNT
        // --------------------------------------------

        IF error_count is missing

            ADD "Error count is missing" to errors

        ELSE IF error_count < 0

            ADD "Error count cannot be negative"
            to errors

        END IF


        // --------------------------------------------
        // CHECK LOGICAL CONSISTENCY
        // --------------------------------------------

        IF expected_records is valid
           AND complete_records is valid
           AND complete_records > expected_records

            ADD "Complete records cannot exceed expected records"
            to errors

        END IF


        // ============================================
        // CHECK WHETHER RECORD IS INVALID
        // ============================================

        IF errors is NOT empty

            ADD record and rejection reasons
            to invalid_records

            INCREMENT invalid_count by 1

            CONTINUE to next facility record

        END IF


        // ============================================
        // VALID RECORD
        // ============================================

        ADD record to valid_records

        INCREMENT valid_count by 1


        // --------------------------------------------
        // CALCULATE COMPLETENESS
        // --------------------------------------------

        CALCULATE completeness =
            (complete_records / expected_records) × 100


        // --------------------------------------------
        // CLASSIFY COMPLETENESS
        // --------------------------------------------

        IF completeness >= 90

            SET classification = "Excellent"

            INCREMENT excellent_count by 1


        ELSE IF completeness >= 75

            SET classification = "Satisfactory"

            INCREMENT satisfactory_count by 1


        ELSE

            SET classification = "Needs Improvement"

            INCREMENT needs_improvement_count by 1

        END IF


        ADD completeness to record

        ADD classification to record


        // --------------------------------------------
        // COUNT ON-TIME SUBMISSIONS
        // --------------------------------------------

        IF submitted_on_time = TRUE

            INCREMENT on_time_count by 1

        END IF


        // --------------------------------------------
        // FIND HIGHEST COMPLETENESS
        // --------------------------------------------

        IF highest_completeness is NONE
           OR completeness > highest_completeness

            SET highest_completeness = completeness
            SET highest_facility = facility_name

        END IF


        // --------------------------------------------
        // FIND LOWEST COMPLETENESS
        // --------------------------------------------

        IF lowest_completeness is NONE
           OR completeness < lowest_completeness

            SET lowest_completeness = completeness
            SET lowest_facility = facility_name

        END IF


    END FOR


    // ================================================
    // MAIN MENU
    // ================================================

    REPEAT

        DISPLAY "HEALTH FACILITY DATA-QUALITY AUDITOR"

        DISPLAY "1. View facility records"
        DISPLAY "2. Analyse facility completeness"
        DISPLAY "3. View facilities requiring improvement"
        DISPLAY "4. View invalid records"
        DISPLAY "5. View dataset summary"
        DISPLAY "6. Exit"

        INPUT user_choice


        IF user_choice = 1

            DISPLAY all valid facility records
            DISPLAY completeness
            DISPLAY classification


        ELSE IF user_choice = 2

            DISPLAY "Excellent:", excellent_count

            DISPLAY "Satisfactory:", satisfactory_count

            DISPLAY "Needs Improvement:",
                    needs_improvement_count

            DISPLAY highest_facility
            DISPLAY highest_completeness

            DISPLAY lowest_facility
            DISPLAY lowest_completeness

            DISPLAY "On-time submissions:",
                    on_time_count


        ELSE IF user_choice = 3

            FOR each record in valid_records

                IF classification = "Needs Improvement"

                    DISPLAY facility details
                    DISPLAY completeness

                END IF

            END FOR


        ELSE IF user_choice = 4

            FOR each record in invalid_records

                DISPLAY facility details
                DISPLAY rejection reason(s)

            END FOR


        ELSE IF user_choice = 5

            DISPLAY "DATASET SUMMARY"

            DISPLAY "Total records:", total_records

            DISPLAY "Valid records:", valid_count

            DISPLAY "Invalid records:", invalid_count

            DISPLAY "Excellent:", excellent_count

            DISPLAY "Satisfactory:", satisfactory_count

            DISPLAY "Needs Improvement:",
                    needs_improvement_count

            DISPLAY "On-time submissions:",
                    on_time_count


        ELSE IF user_choice = 6

            DISPLAY "Program closed."

            EXIT loop


        ELSE

            DISPLAY "Invalid selection. Please try again."

        END IF


    UNTIL user_choice = 6


END
