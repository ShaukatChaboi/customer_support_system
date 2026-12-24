"""
Integrate AI analysis outputs with Python classifications.
Compares results, lists discrepancies, and ranks top critical issues.
"""

import json
import os


ALLOWED_CATEGORIES = {
    "payment",
    "delivery",
    "product_defect",
    "customer_service",
    "account",
    "unknown",
}
ALLOWED_PRIORITIES = {"high", "moderate", "low"}
REQUIRED_COMPLAINT_FIELDS = {
    "customer_id",
    "nature_of_complaint",
    "category",
    "priority",
    "customer_expectation",
    "response_suggestion",
    "uncertainty_notes",
}


def validate_ai_analysis(data):
    """Validate the closed-label AI schema before it enters the pipeline."""
    complaints = data.get("complaints")
    if not isinstance(complaints, list):
        raise ValueError("AI analysis JSON missing a 'complaints' list.")

    seen_ids = set()
    for index, item in enumerate(complaints, start=1):
        if not isinstance(item, dict):
            raise ValueError("AI complaint entry " + str(index) + " must be an object.")

        missing_fields = REQUIRED_COMPLAINT_FIELDS - set(item.keys())
        if missing_fields:
            raise ValueError(
                "AI complaint entry "
                + str(index)
                + " missing fields: "
                + ", ".join(sorted(missing_fields))
            )

        customer_id = str(item["customer_id"]).strip()
        if customer_id == "":
            raise ValueError("AI complaint entry " + str(index) + " has an empty customer_id.")
        if customer_id in seen_ids:
            raise ValueError("AI analysis has duplicate customer_id: " + customer_id)
        seen_ids.add(customer_id)

        category = str(item["category"]).strip().lower().replace(" ", "_")
        priority = str(item["priority"]).strip().lower()
        if category not in ALLOWED_CATEGORIES:
            raise ValueError("AI analysis has invalid category for " + customer_id + ": " + category)
        if priority not in ALLOWED_PRIORITIES:
            raise ValueError("AI analysis has invalid priority for " + customer_id + ": " + priority)


def load_ai_analysis(json_path):
    """Load AI-generated analysis from a JSON file."""
    if not os.path.exists(json_path):
        raise FileNotFoundError("AI analysis file not found: " + str(json_path))

    try:
        with open(json_path, "r", encoding="utf-8") as file_handle:
            data = json.load(file_handle)
    except json.JSONDecodeError as error:
        raise ValueError("AI analysis JSON is invalid: " + str(error))

    validate_ai_analysis(data)

    return data


def index_ai_by_customer_id(ai_data):
    """Build a lookup dictionary of AI results keyed by customer_id."""
    lookup = {}
    for item in ai_data.get("complaints", []):
        customer_id = item.get("customer_id", "").strip()
        if customer_id != "":
            lookup[customer_id] = item
    return lookup


def compare_classifications(records, ai_data):
    """
    Compare Python-based classifications with AI classifications.
    Returns a list of discrepancy dictionaries and match statistics.
    """
    ai_lookup = index_ai_by_customer_id(ai_data)
    discrepancies = []
    matches = 0
    compared = 0

    for record in records:
        customer_id = record["customer_id"]
        ai_item = ai_lookup.get(customer_id)

        if ai_item is None:
            discrepancies.append(
                {
                    "customer_id": customer_id,
                    "type": "missing_ai",
                    "detail": "No AI classification found for this customer.",
                    "python_category": record.get("python_category"),
                    "python_priority": record.get("python_priority"),
                    "ai_category": None,
                    "ai_priority": None,
                }
            )
            continue

        compared += 1
        ai_category = str(ai_item.get("category", "")).strip().lower().replace(" ", "_")
        ai_priority = str(ai_item.get("priority", "")).strip().lower()

        category_match = record.get("python_category") == ai_category
        priority_match = record.get("python_priority") == ai_priority

        if category_match and priority_match:
            matches += 1
        else:
            reason_parts = []
            if not category_match:
                reason_parts.append(
                    "category Python="
                    + str(record.get("python_category"))
                    + " vs AI="
                    + str(ai_category)
                )
            if not priority_match:
                reason_parts.append(
                    "priority Python="
                    + str(record.get("python_priority"))
                    + " vs AI="
                    + str(ai_priority)
                )

            discrepancies.append(
                {
                    "customer_id": customer_id,
                    "type": "mismatch",
                    "detail": "; ".join(reason_parts),
                    "python_category": record.get("python_category"),
                    "python_priority": record.get("python_priority"),
                    "ai_category": ai_category,
                    "ai_priority": ai_priority,
                    "complaint_excerpt": record["complaint_text"][:120],
                    "possible_reason": explain_discrepancy(
                        record, ai_category, ai_priority
                    ),
                }
            )

        # Attach AI fields onto the record for later reporting
        record["ai_category"] = ai_category
        record["ai_priority"] = ai_priority
        record["ai_nature"] = ai_item.get("nature_of_complaint", "")
        record["ai_response_suggestion"] = ai_item.get("response_suggestion", "")
        record["ai_customer_expectation"] = ai_item.get("customer_expectation", "")

    stats = {
        "compared": compared,
        "matches": matches,
        "discrepancies": len(discrepancies),
        "match_rate_percent": round((matches / compared) * 100, 1) if compared > 0 else 0.0,
    }
    return discrepancies, stats


def explain_discrepancy(record, ai_category, ai_priority):
    """
    Provide a short human-readable reason for a classification difference.
    These explanations help management understand method limits.
    """
    reasons = []

    # Multi-topic complaints often confuse keyword classifiers
    scores = record.get("category_scores", {})
    high_scores = []
    for name, score in scores.items():
        if score >= 2:
            high_scores.append(name)
    if len(high_scores) >= 2:
        reasons.append(
            "Complaint spans multiple topics ("
            + ", ".join(high_scores)
            + "); keyword logic picks one winner while AI may choose differently."
        )

    if record.get("python_category") != ai_category:
        reasons.append(
            "Python uses fixed keyword lists; AI uses full-sentence meaning and tone."
        )

    if record.get("python_priority") != ai_priority:
        reasons.append(
            "Python priority uses rating/score/urgent keywords; AI may infer urgency from emotional tone."
        )

    if len(reasons) == 0:
        reasons.append("Different classification methods produced different labels.")

    return " ".join(reasons)


def identify_top_critical_issues(records, ai_data, top_n=3):
    """
    Identify the three most critical customer support issues.
    Combines high-priority frequency with AI recurring-concern signals.
    """
    # Count high-priority complaints per Python category
    high_by_category = {}
    for record in records:
        if record.get("python_priority") == "high":
            category = record.get("python_category", "unknown")
            if category in high_by_category:
                high_by_category[category] = high_by_category[category] + 1
            else:
                high_by_category[category] = 1

    recurring = ai_data.get("recurring_concerns", [])

    # Merge AI recurring concerns with Python high-priority counts
    issue_scores = {}

    for category, count in high_by_category.items():
        issue_scores[category] = {
            "issue": category,
            "high_priority_count": count,
            "ai_mentioned": False,
            "score": count * 2,
            "evidence": [],
        }

    # Map AI recurring labels onto Python category names when possible
    label_aliases = {
        "payment_errors": "payment",
        "payment_issues": "payment",
        "delivery_reliability": "delivery",
        "delivery_delays": "delivery",
        "product_defects": "product_defect",
        "support_follow_through": "customer_service",
        "customer_service_quality": "customer_service",
        "account_access_security": "account",
        "account_security": "account",
    }

    for item in recurring:
        raw_label = str(item.get("issue", "")).strip().lower().replace(" ", "_")
        label = label_aliases.get(raw_label, raw_label)
        frequency = int(item.get("frequency_estimate", 1))
        if label not in issue_scores:
            issue_scores[label] = {
                "issue": label,
                "high_priority_count": 0,
                "ai_mentioned": True,
                "score": frequency,
                "evidence": [item.get("summary", "")],
            }
        else:
            issue_scores[label]["ai_mentioned"] = True
            issue_scores[label]["score"] = issue_scores[label]["score"] + frequency
            issue_scores[label]["evidence"].append(item.get("summary", ""))

    ranked = []
    for key, value in issue_scores.items():
        ranked.append(value)

    # Sort by score descending (simple selection sort)
    for i in range(len(ranked)):
        max_index = i
        for j in range(i + 1, len(ranked)):
            if ranked[j]["score"] > ranked[max_index]["score"]:
                max_index = j
        temp = ranked[i]
        ranked[i] = ranked[max_index]
        ranked[max_index] = temp

    return ranked[:top_n]


def print_comparison(discrepancies, stats):
    """Display Python vs AI comparison results."""
    print("=" * 100)
    print("PYTHON vs AI CLASSIFICATION COMPARISON")
    print("=" * 100)
    print("Compared records     :", stats["compared"])
    print("Exact matches        :", stats["matches"])
    print("Discrepancies        :", stats["discrepancies"])
    print("Match rate           :", str(stats["match_rate_percent"]) + "%")

    if len(discrepancies) == 0:
        print("\nNo discrepancies found.")
        return

    print("\nDiscrepancy details:")
    for item in discrepancies:
        print("-" * 100)
        print("Customer ID :", item["customer_id"])
        print("Type        :", item["type"])
        print("Detail      :", item["detail"])
        if item.get("possible_reason"):
            print("Reason      :", item["possible_reason"])


def save_comparison_json(path, discrepancies, stats, top_issues):
    """Save comparison artefacts for the submission package."""
    payload = {
        "comparison_stats": stats,
        "discrepancies": discrepancies,
        "top_critical_issues": top_issues,
    }
    with open(path, "w", encoding="utf-8") as file_handle:
        json.dump(payload, file_handle, indent=2)
