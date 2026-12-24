# Implementation Explanation

## Project

**AI Powered Customer Support and Issue Management System**  
Technical Readiness Assessment — individual practical project.

## How Python was used (Part 1)

Python handles deterministic data processing with course-level constructs only:

| Concept | Where demonstrated |
|---|---|
| Variables and data types | Customer dictionaries with `str`, `int`, `float` fields |
| Type conversion | `int(rating)`, `float(priority_score)` in `loader.py` |
| Strings | Cleaning and keyword search in `cleaner.py` / `classifier.py` |
| Lists and dictionaries | Records list; category keyword maps; count dictionaries |
| Operators | Comparisons for priority rules and sorting scores |
| Conditionals | Priority classification (`if` / `elif` / `else`) |
| Loops | Processing every customer record; counting keywords |
| Functions | Reusable load, clean, classify, summarise helpers |
| Exception handling | Invalid rating, empty complaint, missing file |

### Dataset

- File: `data/customers_raw.csv`
- 28 rows total (including header-driven data rows)
- At least 20 valid customer complaints across payment, delivery, product defect, customer service, and account categories
- Mix of high / moderate / low priorities
- Messy text (extra spaces, mixed case, punctuation) for cleaning demos
- Invalid rows (C026 bad rating, C028 empty complaint) to exercise exception handling

### Program flow

1. Load CSV into a list of dictionaries.
2. Display records in a readable format.
3. Clean complaint text.
4. Classify category and priority with keyword + conditional logic.
5. Count categories/priorities and frequent terms.
6. Export processed CSV, summary JSON, and anonymised AI input.

Run:

```bash
cd customer_support_system
python3 src/main.py
```

## How AI was used (Part 2)

AI analysis was performed with a **manual chat workflow** (Claude/ChatGPT-style), not live API calls.

1. Export anonymised complaints (`customers_anonymised_for_ai.json`).
2. Send **prompt v1** (broad ask) → unstructured output with unsafe recommendations.
3. Refine to **prompt v2** (closed labels, JSON schema, uncertainty rules).
4. Save AI JSON to `ai/outputs/ai_analysis_v2.json`.
5. Validate every important claim against the original CSV (`ai/validation_log.md`).
6. Draft selected customer replies with a mandatory human review checklist.

### Responsible data handling

- Customer names were not sent to the AI tool.
- Only IDs and complaint content needed for analysis were shared.
- AI conclusions were checked; invented facts (for example a fake deduction amount) were rejected.

## How Python and AI were integrated (Part 3)

`ai_integration.py` loads the validated AI JSON and:

- compares Python vs AI category/priority labels
- explains discrepancies (especially multi-topic complaints such as C020)
- ranks the three most critical issues
- feeds AI recommendations and action plan into the management report

Final artefacts:

- `data/customers_processed.csv`
- `data/summary.json`
- `data/comparison_results.json`
- `report/management_report.md`
- `docs/workflow.md`
- `docs/reliability_and_risks.md`

## Validation approach

| Step | Method |
|---|---|
| Structural | Ensure AI JSON has required keys and allowed enums |
| Factual | Confirm order IDs/amounts exist in source complaints |
| Comparative | Quantify Python/AI match rate and document mismatches |
| Safety | Block unverified refund/security promises from auto-send |

## What this enables for management

Leadership can see:

- total complaint volume and category/priority mix
- recurring problem themes
- urgent cases needing immediate attention
- AI-assisted recommendations that have been human-validated
- a practical action plan without reading every raw ticket manually
