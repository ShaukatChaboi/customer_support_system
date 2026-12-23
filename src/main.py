"""
AI Powered Customer Support and Issue Management System
Main entry point: loads data, classifies with Python, integrates AI analysis,
and generates the management report.
"""

import json
import os
import sys

# Ensure this folder is on the import path when running as a script
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

from loader import load_customers, display_records
from classifier import classify_all, identify_urgent_complaints
from stats import build_summary, print_summary
from ai_integration import (
    load_ai_analysis,
    compare_classifications,
    identify_top_critical_issues,
    print_comparison,
    save_comparison_json,
)
from report import (
    write_processed_csv,
    write_summary_json,
    write_anonymised_export,
    generate_management_report,
)


def get_paths():
    """Return standard input/output paths for the project."""
    data_dir = os.path.join(PROJECT_ROOT, "data")
    ai_dir = os.path.join(PROJECT_ROOT, "ai", "outputs")
    report_dir = os.path.join(PROJECT_ROOT, "report")

    return {
        "raw_csv": os.path.join(data_dir, "customers_raw.csv"),
        "processed_csv": os.path.join(data_dir, "customers_processed.csv"),
        "summary_json": os.path.join(data_dir, "summary.json"),
        "anonymised_json": os.path.join(data_dir, "customers_anonymised_for_ai.json"),
        "ai_analysis": os.path.join(ai_dir, "ai_analysis_v2.json"),
        "comparison_json": os.path.join(data_dir, "comparison_results.json"),
        "management_report": os.path.join(report_dir, "management_report.md"),
    }


def run_python_processing(paths):
    """Part 1: load, clean, classify, summarise customer data."""
    print("\n>>> PART 1: PYTHON BASED DATA PROCESSING\n")

    records, skipped_rows = load_customers(paths["raw_csv"])
    display_records(records)

    classified = classify_all(records)
    urgent = identify_urgent_complaints(classified)

    print("\n" + "=" * 100)
    print("HIGH PRIORITY COMPLAINTS (Python classification)")
    print("=" * 100)
    if len(urgent) == 0:
        print("No high priority complaints identified.")
    else:
        for record in urgent:
            print(
                "-",
                record["customer_id"],
                "|",
                record["python_category"],
                "| rating",
                record["rating"],
                "|",
                record["complaint_text"][:80],
            )

    summary = build_summary(classified, skipped_rows)
    print_summary(summary)

    write_anonymised_export(classified, paths["anonymised_json"])
    print("\nAnonymised AI export written to:", paths["anonymised_json"])

    return classified, summary, skipped_rows


def run_ai_integration(paths, classified, summary):
    """Part 3: compare Python results with AI analysis and build the report."""
    print("\n>>> PART 3: INTEGRATED PYTHON AND AI ANALYSIS\n")

    if not os.path.exists(paths["ai_analysis"]):
        print("AI analysis file not found yet:", paths["ai_analysis"])
        print("Run Part 2 prompts first, then re-run this script.")
        # Still save Python-only artefacts
        write_processed_csv(classified, paths["processed_csv"])
        write_summary_json(summary, paths["summary_json"])
        return None

    ai_data = load_ai_analysis(paths["ai_analysis"])
    discrepancies, comparison_stats = compare_classifications(classified, ai_data)
    print_comparison(discrepancies, comparison_stats)

    top_issues = identify_top_critical_issues(classified, ai_data, top_n=3)
    print("\n" + "=" * 100)
    print("TOP 3 CRITICAL CUSTOMER SUPPORT ISSUES")
    print("=" * 100)
    rank = 1
    for issue in top_issues:
        print(
            rank,
            ".",
            issue["issue"],
            "| score:",
            issue["score"],
            "| high-priority count:",
            issue["high_priority_count"],
        )
        rank += 1

    save_comparison_json(
        paths["comparison_json"], discrepancies, comparison_stats, top_issues
    )
    write_processed_csv(classified, paths["processed_csv"])
    write_summary_json(summary, paths["summary_json"])

    report_text = generate_management_report(
        summary,
        discrepancies,
        comparison_stats,
        top_issues,
        ai_data,
        paths["management_report"],
    )
    print("\nManagement report written to:", paths["management_report"])
    print("\n--- Management Report Preview (first 40 lines) ---")
    preview_lines = report_text.splitlines()[:40]
    for line in preview_lines:
        print(line)

    return {
        "discrepancies": discrepancies,
        "comparison_stats": comparison_stats,
        "top_issues": top_issues,
        "ai_data": ai_data,
    }


def main():
    """Run the full Customer Support and Issue Management pipeline."""
    print("=" * 100)
    print("AI POWERED CUSTOMER SUPPORT AND ISSUE MANAGEMENT SYSTEM")
    print("=" * 100)

    try:
        paths = get_paths()
        classified, summary, skipped_rows = run_python_processing(paths)
        run_ai_integration(paths, classified, summary)

        print("\n" + "=" * 100)
        print("PIPELINE COMPLETED SUCCESSFULLY")
        print("=" * 100)
        print("Processed CSV :", paths["processed_csv"])
        print("Summary JSON  :", paths["summary_json"])
        print("Comparison    :", paths["comparison_json"])
        print("Report        :", paths["management_report"])
        return 0
    except FileNotFoundError as error:
        print("ERROR: File not found.", error)
        return 1
    except ValueError as error:
        print("ERROR: Invalid data.", error)
        return 1
    except Exception as error:
        print("ERROR: Unexpected failure.", error)
        return 1


if __name__ == "__main__":
    sys.exit(main())
