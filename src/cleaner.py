"""
String cleaning helpers for customer complaint text.
Uses basic Python string methods as required by the assessment.
"""


def clean_complaint_text(text):
    """
    Clean complaint text:
    - strip leading/trailing whitespace
    - convert to lowercase
    - replace multiple spaces with a single space
    - remove common punctuation for keyword matching
    """
    if text is None:
        return ""

    cleaned = str(text).strip().lower()

    # Remove common punctuation characters
    punctuation = ".,!?;:\"'()[]{}<>@#$%^&*_+=~`|/\\"
    for mark in punctuation:
        cleaned = cleaned.replace(mark, " ")

    # Collapse multiple spaces into one
    parts = cleaned.split()
    cleaned = " ".join(parts)
    return cleaned


def normalise_category_label(label):
    """Normalise a category label for consistent comparisons."""
    if label is None:
        return "unknown"
    cleaned = str(label).strip().lower().replace(" ", "_").replace("-", "_")
    return cleaned


def normalise_priority_label(label):
    """Normalise a priority label to high, moderate, or low."""
    if label is None:
        return "unknown"

    cleaned = str(label).strip().lower()

    if cleaned in ("high", "urgent", "critical"):
        return "high"
    if cleaned in ("moderate", "medium", "normal"):
        return "moderate"
    if cleaned in ("low", "minor"):
        return "low"
    return cleaned
