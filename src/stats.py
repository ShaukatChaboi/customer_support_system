"""
Statistical summaries of customer complaints.
Uses loops and dictionaries to count categories and priorities.
"""


def count_by_field(records, field_name):
    """Count how many records share each value of field_name."""
    counts = {}
    for record in records:
        key = record.get(field_name, "unknown")
        if key in counts:
            counts[key] = counts[key] + 1
        else:
            counts[key] = 1
    return counts


def count_complaints_by_category(records):
    """Count complaints using the Python-derived category."""
    return count_by_field(records, "python_category")


def count_complaints_by_priority(records):
    """Count complaints using the Python-derived priority."""
    return count_by_field(records, "python_priority")


def average_rating(records):
    """Calculate the average customer rating."""
    if len(records) == 0:
        return 0.0

    total = 0
    for record in records:
        total = total + record["rating"]
    return round(total / len(records), 2)


def most_frequent_issues(records, top_n=5):
    """
    Find frequently reported issue keywords across cleaned complaints.
    Simple word-frequency approach suitable for the course level.
    """
    stop_words = {
        "a", "an", "the", "and", "or", "but", "to", "of", "in", "on", "for",
        "is", "was", "were", "my", "me", "i", "it", "this", "that", "with",
        "from", "at", "be", "are", "as", "by", "so", "if", "not", "no",
        "please", "very", "just", "still", "about", "when", "after", "before",
    }

    word_counts = {}
    for record in records:
        words = record["cleaned_text"].split()
        for word in words:
            if len(word) < 4:
                continue
            if word in stop_words:
                continue
            if word in word_counts:
                word_counts[word] = word_counts[word] + 1
            else:
                word_counts[word] = 1

    # Convert to list of (word, count) and sort descending
    ranked = []
    for word, count in word_counts.items():
        ranked.append((word, count))

    # Simple selection sort for top items (keeps dependencies zero)
    for i in range(len(ranked)):
        max_index = i
        for j in range(i + 1, len(ranked)):
            if ranked[j][1] > ranked[max_index][1]:
                max_index = j
        temp = ranked[i]
        ranked[i] = ranked[max_index]
        ranked[max_index] = temp

    return ranked[:top_n]


def build_summary(records, skipped_rows):
    """Build a dictionary summary of processed customer information."""
    category_counts = count_complaints_by_category(records)
    priority_counts = count_complaints_by_priority(records)
    frequent = most_frequent_issues(records, top_n=8)

    summary = {
        "total_valid_complaints": len(records),
        "total_skipped_rows": len(skipped_rows),
        "category_distribution": category_counts,
        "priority_distribution": priority_counts,
        "average_rating": average_rating(records),
        "most_frequent_issue_terms": frequent,
        "skipped_details": skipped_rows,
    }
    return summary


def print_summary(summary):
    """Display the processed summary in a readable format."""
    print("=" * 100)
    print("PROCESSED CUSTOMER INFORMATION SUMMARY")
    print("=" * 100)
    print("Total valid complaints :", summary["total_valid_complaints"])
    print("Skipped / invalid rows :", summary["total_skipped_rows"])
    print("Average rating         :", summary["average_rating"])

    print("\nComplaints by category:")
    for category, count in summary["category_distribution"].items():
        print("  -", category, ":", count)

    print("\nComplaints by priority:")
    for priority, count in summary["priority_distribution"].items():
        print("  -", priority, ":", count)

    print("\nMost frequent issue terms:")
    for term, count in summary["most_frequent_issue_terms"]:
        print("  -", term, ":", count)

    if summary["total_skipped_rows"] > 0:
        print("\nSkipped rows:")
        for item in summary["skipped_details"]:
            print(
                "  - Row",
                item["row_number"],
                "| ID:",
                item["customer_id"],
                "| Reason:",
                item["reason"],
            )
