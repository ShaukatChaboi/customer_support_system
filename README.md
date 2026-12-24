# AI-Powered Customer Support and Issue Management System

A customer-support analysis project that processes complaint records in Python, then combines those results with a documented manual AI chat workflow. The pipeline classifies complaints, summarises trends, compares Python and AI labels, and writes a management report for operational follow-up.

This is a command-line Python program plus saved AI artefacts. It is not a live web application, and it does not call a live large-language-model API.

## Repository

Public source: [https://github.com/ShaukatChaboi/customer_support_system](https://github.com/ShaukatChaboi/customer_support_system)

Clone:

```bash
git clone https://github.com/ShaukatChaboi/customer_support_system.git
cd customer_support_system
```

## Overview

Customer complaints arrive as a CSV. Python loads, cleans, and classifies each record with keyword rules and conditional logic. Invalid rows are skipped with a reason. Python then writes an anonymised export that can be analysed with an AI chat tool.

AI analysis in this repository was performed manually (ChatGPT / Claude-style chat). Prompt v1 produced loosely structured prose and unsafe recommendations. Prompt v2 required closed labels and a JSON schema. Those AI outputs were checked against the original dataset; unsupported claims were rejected. The Python program reads the validated v2 JSON, compares classifications, ranks critical issues, and generates the management report.

The sample dataset uses **fictional names and invented complaints**. It is not real customer data.

AI outputs are **decision support only**. They were validated before use. See [`ai/validation_log.md`](ai/validation_log.md).

## Requirements

- Python 3.8 or later
- Standard library only (`csv`, `json`, `os`, `sys`, `datetime`)
- No third-party packages, pandas, or external ML libraries

## How to run

From the project root (the folder that contains `src/` and `data/`):

```bash
python3 src/main.py
```

If you have just cloned the repository, open a terminal in that folder first. No extra install step is required.

A successful run prints customer records, high-priority complaints, category and priority counts, skipped invalid rows, a Python versus AI comparison, the top three critical issues, and `PIPELINE COMPLETED SUCCESSFULLY`.

The program regenerates these files:

- `data/customers_processed.csv`
- `data/summary.json`
- `data/customers_anonymised_for_ai.json`
- `data/comparison_results.json`
- `report/management_report.md`

The saved AI analysis (`ai/outputs/ai_analysis_v2.json`) is an input to the comparison step. If that file is missing, the script still writes Python-only artefacts and asks for Part 2 to be completed first.

## Workflow

```text
customers_raw.csv
    -> Python load, type conversion, and exception handling
    -> text cleaning
    -> keyword category and rule-based priority
    -> counts, frequent terms, and summary
    -> anonymised export (no customer names)
    -> manual AI analysis (prompt v1, then refined prompt v2)
    -> human validation against the original CSV
    -> Python vs AI comparison and top critical issues
    -> management report
```

1. **Intake.** Read `data/customers_raw.csv`. Convert ratings and scores. Skip rows with an invalid rating or an empty complaint.
2. **Cleaning.** Lowercase complaint text, remove punctuation, and normalise spacing.
3. **Python classification.** Assign one category from keyword dictionaries and one priority from rating, score, stored priority, and urgent keywords.
4. **Summary.** Count categories and priorities, compute the average rating, and list frequent complaint terms.
5. **Anonymised export.** Write customer IDs, complaint text, rating, and priority score for AI analysis. Customer names are omitted.
6. **Manual AI step.** Analyse the anonymised file in a chat tool using the saved prompts. This step is not automated by `src/main.py`.
7. **Validation.** Check AI labels and quoted facts against the source CSV. Record accepts and rejects in the validation log.
8. **Integration.** Compare Python and AI labels, explain mismatches, rank the three most critical issues, and write the management report.

Human review is required before any AI-drafted customer reply is used. Selected drafts and a review checklist are in [`ai/outputs/response_drafts_selected.md`](ai/outputs/response_drafts_selected.md).

## Project structure

```text
customer_support_system/
├── data/
│   ├── customers_raw.csv                 # sample input (fictional)
│   ├── customers_processed.csv           # Python + AI labels
│   ├── customers_anonymised_for_ai.json  # names removed
│   ├── summary.json
│   └── comparison_results.json
├── src/
│   ├── main.py                           # entry point
│   ├── loader.py                         # CSV load and row validation
│   ├── cleaner.py                        # text and label normalisation
│   ├── classifier.py                     # keyword category and priority rules
│   ├── stats.py                          # counts and frequent terms
│   ├── ai_integration.py                 # Python vs AI comparison
│   └── report.py                         # exports and management report
├── ai/
│   ├── prompts/
│   │   ├── prompt_v1.txt
│   │   └── prompt_v2.txt
│   ├── outputs/
│   │   ├── ai_analysis_v1.txt
│   │   ├── ai_analysis_v2.json
│   │   └── response_drafts_selected.md
│   └── validation_log.md
├── docs/
│   ├── workflow.md
│   ├── reliability_and_risks.md
│   └── implementation_explanation.md
├── report/
│   └── management_report.md
├── HOW_TO_SUBMIT.md
├── Submission.html                       # source for the submission PDF
├── Submission.pdf                        # single assessment submission file
└── README.md
```

`Submission.pdf` is the assessment evidence pack. Submit it together with `customer_support_system_submission.zip`, which contains the complete source code and all required artefacts. `Submission.html` is the printable source for the PDF. Neither file is required to run the pipeline.

## Dataset

`data/customers_raw.csv` contains 28 data rows with columns for customer ID, display name, stored category, stored priority, priority score, rating, and complaint text.

- Valid complaints processed: 26
- Skipped rows: C026 (invalid rating) and C028 (empty complaint)
- Categories in the sample: payment, delivery, product defect, customer service, and account
- C027 has a missing display name on purpose; the loader stores the name as `Unknown` and still processes the row

Names, complaint wording, order IDs, and amounts in this dataset are fictional and exist only to demonstrate processing, classification, and validation.

On the current sample, Python and the validated AI JSON match on 24 of 26 records (92.3%). The documented mismatches are C020 (a multi-topic complaint) and C027 (priority). Details are in `data/comparison_results.json` and `report/management_report.md`.

## AI analysis and validation

| Artefact | Role |
|---|---|
| `ai/prompts/prompt_v1.txt` | Initial broad prompt |
| `ai/outputs/ai_analysis_v1.txt` | Unstructured v1 output, including unsafe recommendations |
| `ai/prompts/prompt_v2.txt` | Refined prompt with closed labels and a JSON schema |
| `ai/outputs/ai_analysis_v2.json` | Structured analysis used by the Python pipeline |
| `ai/validation_log.md` | Fact checks, rejected claims, and discrepancy notes |

Checks included confirming customer IDs, allowed category and priority labels, and whether quoted order IDs or amounts appear in the original complaint. One early C006 draft mentioned a "Rs 12,000" deduction that does not appear in the source text; the validated v2 output was corrected to remove that amount before integration.

To repeat AI analysis, paste `data/customers_anonymised_for_ai.json` into the chat tool with `ai/prompts/prompt_v2.txt`, save the JSON, then re-run `python3 src/main.py`. Chat-model results can vary; treat new output as unverified until it is checked and logged.

## Privacy

Do not paste real customer personally identifiable information into AI tools. That includes real names, email addresses, phone numbers, postal addresses, and payment details.

For any re-run of AI analysis, use the anonymised export (`data/customers_anonymised_for_ai.json`). Customer names in the raw CSV are fictional display values for local processing demos and were kept out of the AI prompt context.

If this workflow is later applied to operational tickets, redact identifiers before any external AI call, and keep AI drafts behind a human review gate.

## Limitations

- **Keyword classifier.** Python assigns one category from fixed keyword lists. Multi-topic complaints can be labelled differently from a meaning-based reading, as with C020.
- **Rule-based priority.** Urgency is inferred from stored priority, rating, score, and a short urgent-keyword list, not from a trained model.
- **Manual AI step.** `src/main.py` does not send prompts or receive live model responses. AI files in this repository are saved from a prior chat session.
- **Sample dataset.** Results describe 26 fictional complaints. They are an illustration of the method, not a production support metric.
- **AI reliability.** Chat models can invent amounts, policies, or promises. Unvalidated AI text must not be treated as fact or sent to customers.

Further notes on consistency, review gates, and risks are in [`docs/reliability_and_risks.md`](docs/reliability_and_risks.md).

## Documentation

| Document | Contents |
|---|---|
| [`docs/workflow.md`](docs/workflow.md) | End-to-end Python and AI workflow |
| [`docs/implementation_explanation.md`](docs/implementation_explanation.md) | How Python and AI were used and how results were validated |
| [`docs/reliability_and_risks.md`](docs/reliability_and_risks.md) | Consistency, review, risks, and expansion notes |
| [`report/management_report.md`](report/management_report.md) | Totals, top issues, comparison, and action plan |
| [`ai/validation_log.md`](ai/validation_log.md) | Validation record for AI outputs |

## Assessment submission

This repository can be submitted as an individual technical assessment. Submit `Submission.pdf` together with `customer_support_system_submission.zip`; the archive contains all six required assignment items. The PDF includes the GitHub repository link and an evidence summary.

https://github.com/ShaukatChaboi/customer_support_system

Required artefacts, run checks, and a short cover note are in **[HOW_TO_SUBMIT.md](HOW_TO_SUBMIT.md)**.
