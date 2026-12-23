"""
Load and organise customer records from CSV into Python data structures.
Includes type conversion and exception handling for invalid rows.
"""

import csv
import os

from cleaner import clean_complaint_text, normalise_category_label, normalise_priority_label


REQUIRED_FIELDS = [
    "customer_id",
    "customer_name",
    "query_category",
    "complaint_priority",
    "priority_score",
    "rating",
    "complaint_text",
]


def load_customers(csv_path):
    """
    Load customer records from a CSV file.

    Returns:
        valid_records (list of dict): successfully loaded records
        skipped_rows (list of dict): rows skipped due to errors
    """
    valid_records = []
    skipped_rows = []

    if not os.path.exists(csv_path):
        raise FileNotFoundError("Customer dataset not found: " + str(csv_path))

    try:
        with open(csv_path, "r", encoding="utf-8", newline="") as file_handle:
            reader = csv.DictReader(file_handle)

            if reader.fieldnames is None:
                raise ValueError("CSV file has no header row.")

            row_number = 1  # header is row 1; data starts at 2
            for row in reader:
                row_number += 1
                try:
                    record = parse_customer_row(row, row_number)
                    valid_records.append(record)
                except Exception as error:
                    skipped_rows.append(
                        {
                            "row_number": row_number,
                            "customer_id": row.get("customer_id", ""),
                            "reason": str(error),
                        }
                    )
    except FileNotFoundError:
        raise
    except Exception as error:
        raise RuntimeError("Failed to read customer CSV: " + str(error))

    return valid_records, skipped_rows


def parse_customer_row(row, row_number):
    """
    Convert one CSV row into a typed customer dictionary.
    Raises ValueError when required data is missing or invalid.
    """
    customer_id = str(row.get("customer_id", "")).strip()
    customer_name = str(row.get("customer_name", "")).strip()
    complaint_text = str(row.get("complaint_text", "")).strip()

    if customer_id == "":
        raise ValueError("Missing customer_id on row " + str(row_number))

    if complaint_text == "":
        raise ValueError("Empty complaint_text for " + customer_id)

    # Type conversions: strings from CSV -> int / float
    try:
        rating = int(str(row.get("rating", "")).strip())
    except (TypeError, ValueError):
        raise ValueError("Invalid rating for " + customer_id)

    if rating < 1 or rating > 5:
        raise ValueError("Rating out of range (1-5) for " + customer_id)

    try:
        priority_score = float(str(row.get("priority_score", "")).strip())
    except (TypeError, ValueError):
        raise ValueError("Invalid priority_score for " + customer_id)

    stored_category = normalise_category_label(row.get("query_category", ""))
    stored_priority = normalise_priority_label(row.get("complaint_priority", ""))
    cleaned_text = clean_complaint_text(complaint_text)

    record = {
        "customer_id": customer_id,
        "customer_name": customer_name if customer_name != "" else "Unknown",
        "stored_category": stored_category,
        "stored_priority": stored_priority,
        "priority_score": priority_score,
        "rating": rating,
        "complaint_text": complaint_text,
        "cleaned_text": cleaned_text,
        "row_number": row_number,
    }
    return record


def display_records(records):
    """Print all customer records in a readable table-like format."""
    print("=" * 100)
    print("CUSTOMER RECORDS")
    print("=" * 100)

    if len(records) == 0:
        print("No valid customer records found.")
        return

    for record in records:
        print("-" * 100)
        print("Customer ID   :", record["customer_id"])
        print("Name          :", record["customer_name"])
        print("Stored Cat.   :", record["stored_category"])
        print("Stored Pri.   :", record["stored_priority"])
        print("Priority Score:", record["priority_score"], "(type:", type(record["priority_score"]).__name__ + ")")
        print("Rating        :", record["rating"], "(type:", type(record["rating"]).__name__ + ")")
        print("Complaint     :", record["complaint_text"])
        print("Cleaned Text  :", record["cleaned_text"])

    print("-" * 100)
    print("Total valid records displayed:", len(records))
