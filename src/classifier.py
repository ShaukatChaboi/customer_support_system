"""
Rule-based complaint classification using keywords and conditional logic.
Demonstrates loops, conditionals, and reusable functions.
"""

# Keyword dictionaries used by categorise_complaint()
CATEGORY_KEYWORDS = {
    "payment": [
        "payment",
        "charged",
        "charge",
        "refund",
        "invoice",
        "billing",
        "gst",
        "promo",
        "receipt",
        "bank",
        "deducted",
        "overcharged",
        "subscription",
    ],
    "delivery": [
        "delivery",
        "delivered",
        "package",
        "courier",
        "shipping",
        "transit",
        "arrive",
        "arrived",
        "tracking",
        "misdelivered",
        "stolen",
    ],
    "product_defect": [
        "defect",
        "defective",
        "broken",
        "cracked",
        "damaged",
        "stopped working",
        "motor",
        "battery",
        "freezes",
        "noise",
        "crackling",
        "burnt",
        "screen",
        "unusable",
        "replacement",
        "exchange",
    ],
    "customer_service": [
        "agent",
        "support",
        "hung up",
        "callback",
        "email",
        "chat",
        "faq",
        "response time",
        "manager",
        "escalating",
        "no one replied",
    ],
    "account": [
        "account",
        "password",
        "login",
        "log into",
        "reset",
        "two-factor",
        "authentication",
        "secure",
        "billing address",
        "profile",
    ],
}

URGENT_KEYWORDS = [
    "urgent",
    "immediately",
    "asap",
    "now",
    "stolen",
    "double charged",
    "double charge",
    "never received",
    "lock",
    "secure it",
    "demand",
    "broken",
    "cracked",
]


def count_keyword_hits(cleaned_text, keywords):
    """Count how many keywords appear in the cleaned complaint text."""
    hits = 0
    for keyword in keywords:
        if keyword in cleaned_text:
            hits += 1
    return hits


def categorise_complaint(cleaned_text):
    """
    Classify a complaint into one category using keyword scores.
    Returns (category_name, score_dict).
    """
    scores = {}
    for category_name, keywords in CATEGORY_KEYWORDS.items():
        scores[category_name] = count_keyword_hits(cleaned_text, keywords)

    best_category = "unknown"
    best_score = 0
    for category_name, score in scores.items():
        if score > best_score:
            best_score = score
            best_category = category_name

    # If no keywords matched, keep unknown
    if best_score == 0:
        best_category = "unknown"

    return best_category, scores


def classify_priority(cleaned_text, rating, priority_score, stored_priority):
    """
    Classify urgency as high, moderate, or low using conditional rules.

    Rules (simple and explainable for the assessment):
    - Start from stored priority when valid
    - Raise to high if urgent keywords found OR rating is 1 OR score >= 8.0
    - Raise to moderate if rating is 2 or score >= 5.0
    - Otherwise low
    """
    urgency_hits = count_keyword_hits(cleaned_text, URGENT_KEYWORDS)

    # Base level from stored priority
    if stored_priority == "high":
        level = "high"
    elif stored_priority == "moderate":
        level = "moderate"
    elif stored_priority == "low":
        level = "low"
    else:
        level = "moderate"

    # Upgrade based on signals
    if urgency_hits >= 1 or rating == 1 or priority_score >= 8.0:
        level = "high"
    elif rating == 2 or priority_score >= 5.0:
        if level == "low":
            level = "moderate"
        # keep high if already high
    else:
        # Only force low when no stronger signals exist and stored was not high
        if level != "high" and urgency_hits == 0 and rating >= 4 and priority_score < 4.0:
            level = "low"

    return level, urgency_hits


def classify_record(record):
    """
    Apply Python-based category and priority classification to one record.
    Mutates and returns the record with new fields.
    """
    category, category_scores = categorise_complaint(record["cleaned_text"])
    priority, urgency_hits = classify_priority(
        record["cleaned_text"],
        record["rating"],
        record["priority_score"],
        record["stored_priority"],
    )

    record["python_category"] = category
    record["category_scores"] = category_scores
    record["python_priority"] = priority
    record["urgency_hits"] = urgency_hits
    return record


def classify_all(records):
    """Loop through all records and classify each one."""
    classified = []
    for record in records:
        classified.append(classify_record(record))
    return classified


def identify_urgent_complaints(records):
    """Return only high-priority complaints using a conditional filter."""
    urgent = []
    for record in records:
        if record.get("python_priority") == "high":
            urgent.append(record)
    return urgent
