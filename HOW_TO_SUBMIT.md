# How to Submit

Follow this guide when you are ready to submit the **AI Powered Customer Support and Issue Management System** project.

This is **individual work**. You must be able to explain the Python code, the AI prompts, the validation log, and the management report in your own words if asked.

**Public repository:** [https://github.com/ShaukatChaboi/customer_support_system](https://github.com/ShaukatChaboi/customer_support_system)

Clone:

```bash
git clone https://github.com/ShaukatChaboi/customer_support_system.git
```

## Primary submission method

Submit these two files:

1. `Submission.pdf` — the assessment evidence pack.
2. `customer_support_system_submission.zip` — the complete source code and all required assessment artefacts.

That PDF is the assessment cover and evidence pack. It includes:

- the project title
- the GitHub repository link: https://github.com/ShaukatChaboi/customer_support_system
- how to submit
- a mapping of the six required assignment items to files in the repository
- how to run the program
- key results (dataset, Python processing, AI analysis, comparison, management report, reliability)
- a note that AI outputs were validated against the original dataset

`Submission.html` is the printable source used to generate `Submission.pdf`. Reviewers can clone the repository from the link in the PDF to inspect source, data, AI artefacts, and documentation.

The ZIP is the local copy that satisfies the requirement to submit source code, datasets, prompts and outputs, documentation, and the management report. The GitHub link in the PDF is a convenient reviewer reference, not the only copy of the work.

Do not include `__pycache__`, `.pyc` files, or unrelated folders from outside `customer_support_system`.

## Checklist: required submission items

These six items live in the public repository. The submitted PDF maps each item to its file.

| # | Required item | Where it lives |
|---|---|---|
| 1 | Complete Python source code | `src/main.py`, `src/loader.py`, `src/cleaner.py`, `src/classifier.py`, `src/stats.py`, `src/ai_integration.py`, `src/report.py`, `src/__init__.py` |
| 2 | Self-created sample dataset **and** processed version | `data/customers_raw.csv` (raw) and `data/customers_processed.csv` (processed). Supporting artefacts: `data/summary.json`, `data/comparison_results.json`, `data/customers_anonymised_for_ai.json` |
| 3 | AI prompts and corresponding outputs | `ai/prompts/prompt_v1.txt`, `ai/prompts/prompt_v2.txt`, `ai/outputs/ai_analysis_v1.txt`, `ai/outputs/ai_analysis_v2.json`, `ai/outputs/response_drafts_selected.md`, `ai/validation_log.md` |
| 4 | Documentation of the Python and AI workflow | `docs/workflow.md` (also `docs/reliability_and_risks.md` for consistency, review, risks, and expansion) |
| 5 | Final management report | `report/management_report.md` |
| 6 | Brief implementation explanation (how Python and AI were used and how results were validated) | `docs/implementation_explanation.md` |

## How to run and prove the program works

From the project folder:

```bash
cd customer_support_system
python3 src/main.py
```

You should see:

1. All customer records printed
2. High-priority complaints listed
3. Category and priority counts
4. Skipped invalid rows (C026 invalid rating, C028 empty complaint)
5. Python vs AI comparison (about 92.3% match)
6. Top 3 critical issues
7. `PIPELINE COMPLETED SUCCESSFULLY`

After a successful run, these files should exist and look current:

- `data/customers_processed.csv`
- `data/summary.json`
- `data/comparison_results.json`
- `report/management_report.md`

Python 3.8+ is enough. The project uses the standard library only.

## Create the submission ZIP

Exclude cache files. Submit the ZIP together with `Submission.pdf`.

**Linux / macOS:**

```bash
cd "/path/to/parent-of-customer_support_system"
zip -r customer_support_system_submission.zip customer_support_system \
  -x "customer_support_system/src/__pycache__/*" \
  -x "*/__pycache__/*" \
  -x "*.pyc"
```

**Windows (PowerShell), from the parent folder:**

```powershell
Compress-Archive -Path customer_support_system -DestinationPath customer_support_system_submission.zip
```

If you used PowerShell, open the zip and delete any `__pycache__` folders before uploading.

Suggested zip name: `customer_support_system_submission.zip`

## Suggested LMS / email wording

Subject: Technical Readiness Assessment submission — Customer Support System

```text
Hello,

Please find attached my individual Technical Readiness Assessment PDF for:
AI Powered Customer Support and Issue Management System.

The PDF includes the GitHub repository link, how-to-submit notes, and the
assignment artefact checklist. Source code, datasets, AI prompts and outputs,
workflow documentation, the management report, and the implementation
explanation are in the public repository:

https://github.com/ShaukatChaboi/customer_support_system

I ran `python3 src/main.py` successfully before submitting. AI outputs were
checked against the original dataset; unsupported claims were not treated as
facts.

Thank you,
[Your name]
```

## Privacy note

The dataset in this project uses **fictional** names and complaints. Do **not** replace it with real customer PII (real names, emails, phone numbers, addresses, or payment details). If you re-run AI analysis, keep using the anonymised export (`data/customers_anonymised_for_ai.json`) and do not paste customer names into an AI tool.

## Before you click submit

1. Run `python3 src/main.py` and confirm it completes.
2. Confirm the public repository is available at https://github.com/ShaukatChaboi/customer_support_system
3. Open `Submission.pdf` and confirm it shows the GitHub link and the six-item mapping.
4. Skim `report/management_report.md` and `docs/implementation_explanation.md`.
5. Be ready to explain: why C020 is classified differently by Python and AI; how C006’s unsupported “Rs 12,000” AI amount was detected and corrected before integration; and why customer names were kept out of the AI prompt.
6. Upload `Submission.pdf` and `customer_support_system_submission.zip`.
