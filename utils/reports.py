
def generate_report(validation, action_log):

    report = """
========================================
       AI DATASET QUALITY AGENT
             CLEANING REPORT
========================================

1. DATASET INFORMATION
"""

    report += f"\nOriginal Rows: {validation['rows_before']}"
    report += f"\nCleaned Rows: {validation['rows_after']}"

    report += f"\nOriginal Columns: {validation['columns_before']}"
    report += f"\nCleaned Columns: {validation['columns_after']}"

    report += "\n\n2. CLEANING OPERATIONS\n"

    if action_log:

        for action in action_log:
            report += f"\n- {action}"

    else:
        report += "\nNo cleaning operations performed."

    report += "\n\n3. VALIDATION RESULTS\n"

    report += (
        f"\nDuplicates Before: "
        f"{validation['duplicates_before']}"
    )

    report += (
        f"\nDuplicates After: "
        f"{validation['duplicates_after']}"
    )

    report += "\n\n4. MISSING VALUES AFTER CLEANING\n"

    for column, count in validation["missing_after"].items():

        report += f"{column}: {count}\n"

    report += """
========================================
             END OF REPORT
========================================
"""

    return report
