"""
Generate the final management report from Python stats and AI insights.
"""

import json
import os
from datetime import datetime


def ensure_directory(path):
    """Create a directory if it does not already exist."""
    if not os.path.exists(path):
        os.makedirs(path)


def write_processed_csv(records, output_path):
    """Save processed customer records to CSV."""
    import csv

    fieldnames = [
        "customer_id",
        "customer_name",
        "stored_category",
        "stored_priority",
        "priority_score",
        "rating",
        "python_category",
        "python_priority",
        "ai_category",
        "ai_priority",
        "urgency_hits",
        "complaint_text",
        "cleaned_text",
    ]

    with open(output_path, "w", encoding="utf-8", newline="") as file_handle:
        writer = csv.DictWriter(file_handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        for record in records:
            writer.writerow(record)


def write_summary_json(summary, output_path):
    """Save the Python summary dictionary as JSON."""
    with open(output_path, "w", encoding="utf-8") as file_handle:
        json.dump(summary, file_handle, indent=2)


def write_anonymised_export(records, output_path):
    """
    Export only customer_id and complaint text for AI analysis.
    Names and other personal details are intentionally excluded.
    """
    payload = []
    for record in records:
        payload.append(
            {
                "customer_id": record["customer_id"],
                "complaint_text": record["complaint_text"],
                "rating": record["rating"],
                "priority_score": record["priority_score"],
            }
        )

    with open(output_path, "w", encoding="utf-8") as file_handle:
        json.dump(payload, file_handle, indent=2)


def generate_management_report(
    summary,
    discrepancies,
    comparison_stats,
    top_issues,
    ai_data,
    output_path,
):
    """
    Create the final management report markdown file.
    Covers totals, distributions, top issues, AI recommendations, and improvements.
    """
    lines = []
    lines.append("# Management Report: Customer Support and Issue Management")
    lines.append("")
    lines.append("Generated: " + datetime.now().strftime("%Y-%m-%d %H:%M"))
    lines.append("")
    lines.append("## 1. Executive Summary")
    lines.append("")
    lines.append(
        "This report summarises customer complaints processed by the Python pipeline "
        "and cross-checked against AI analysis. All AI findings were validated against "
        "the original dataset before inclusion."
    )
    lines.append("")
    lines.append("## 2. Complaint Totals")
    lines.append("")
    lines.append("- **Total valid customer complaints:** " + str(summary["total_valid_complaints"]))
    lines.append("- **Invalid / skipped rows:** " + str(summary["total_skipped_rows"]))
    lines.append("- **Average customer rating:** " + str(summary["average_rating"]) + " / 5")
    lines.append("")

    lines.append("## 3. Distribution of Complaints by Category")
    lines.append("")
    lines.append("| Category | Count |")
    lines.append("|---|---|")
    for category, count in summary["category_distribution"].items():
        lines.append("| " + str(category) + " | " + str(count) + " |")
    lines.append("")

    lines.append("## 4. Priority Distribution")
    lines.append("")
    lines.append("| Priority | Count |")
    lines.append("|---|---|")
    for priority, count in summary["priority_distribution"].items():
        lines.append("| " + str(priority) + " | " + str(count) + " |")
    lines.append("")

    lines.append("## 5. Most Frequently Reported Customer Issues")
    lines.append("")
    lines.append("Frequent terms extracted from cleaned complaint text:")
    lines.append("")
    for term, count in summary["most_frequent_issue_terms"]:
        lines.append("- **" + term + "** (" + str(count) + " mentions)")
    lines.append("")

    lines.append("## 6. Three Most Critical Customer Support Issues")
    lines.append("")
    rank = 1
    for issue in top_issues:
        lines.append(
            str(rank)
            + ". **"
            + str(issue["issue"]).replace("_", " ").title()
            + "** — score "
            + str(issue["score"])
            + " (high-priority count: "
            + str(issue["high_priority_count"])
            + "; mentioned by AI: "
            + str(issue["ai_mentioned"])
            + ")"
        )
        for evidence in issue.get("evidence", []):
            if evidence:
                lines.append("   - AI note: " + str(evidence))
        rank += 1
    lines.append("")

    lines.append("## 7. Python vs AI Comparison")
    lines.append("")
    lines.append("- Records compared: " + str(comparison_stats["compared"]))
    lines.append("- Exact matches: " + str(comparison_stats["matches"]))
    lines.append("- Discrepancies: " + str(comparison_stats["discrepancies"]))
    lines.append("- Match rate: " + str(comparison_stats["match_rate_percent"]) + "%")
    lines.append("")

    if len(discrepancies) > 0:
        lines.append("### Notable discrepancies")
        lines.append("")
        for item in discrepancies[:8]:
            lines.append(
                "- **"
                + item["customer_id"]
                + "**: "
                + item["detail"]
                + " — "
                + str(item.get("possible_reason", ""))
            )
        lines.append("")

    lines.append("## 8. AI Generated Recommendations")
    lines.append("")
    recommendations = ai_data.get("process_recommendations", [])
    if len(recommendations) == 0:
        lines.append("- No AI recommendations were available.")
    else:
        for recommendation in recommendations:
            lines.append("- " + str(recommendation))
    lines.append("")

    lines.append("## 9. Suggested Improvements to Customer Support")
    lines.append("")
    improvements = ai_data.get("improvement_areas", [])
    if len(improvements) == 0:
        lines.append("- Review high-priority payment and delivery tickets daily.")
        lines.append("- Introduce a human approval step before sending AI draft replies.")
        lines.append("- Expand FAQ content for password resets and promo-code failures.")
    else:
        for improvement in improvements:
            lines.append("- " + str(improvement))
    lines.append("")

    lines.append("## 10. Action Plan for Recurring Problems")
    lines.append("")
    action_plan = ai_data.get("action_plan", [])
    if len(action_plan) == 0:
        lines.append("1. Create a same-day queue for high-priority payment and delivery complaints.")
        lines.append("2. Audit double-charge cases and add a payment-reconciliation alert.")
        lines.append("3. Improve packaging QC for fragile items and damaged-on-arrival claims.")
        lines.append("4. Publish self-service guides for password reset and 2FA SMS issues.")
        lines.append("5. Retrain agents on callback commitments and warranty escalations.")
    else:
        step = 1
        for action in action_plan:
            lines.append(str(step) + ". " + str(action))
            step += 1
    lines.append("")

    lines.append("## 11. Validation Note")
    lines.append("")
    lines.append(
        "AI outputs are decision-support only. Findings were checked against the original "
        "customer dataset (see `ai/validation_log.md`). Incorrect or unsupported AI claims "
        "must not be treated as verified facts."
    )
    lines.append("")

    ensure_directory(os.path.dirname(output_path))
    with open(output_path, "w", encoding="utf-8") as file_handle:
        file_handle.write("\n".join(lines))

    return "\n".join(lines)
