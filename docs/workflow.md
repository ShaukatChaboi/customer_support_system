# Python and AI Workflow Documentation

## Purpose

This document explains how customer information moves from raw intake through Python processing, AI analysis, validation, and the final management report.

## End-to-end workflow

```text
[customers_raw.csv]
        |
        v
[Python loader] --try/except--> skip invalid rows (bad rating, empty complaint)
        |
        v
[String cleaner] --> lowercase, strip, remove punctuation, normalise spaces
        |
        +--> [Keyword classifier] --> python_category, python_priority
        |
        +--> [Stats module] --> counts, frequent terms, summary.json
        |
        +--> [Anonymised export] --> customer_id + complaint text only
                    |
                    v
            [AI Prompt v1] --> prose output (too vague / unsafe advice)
                    |
                    v
            [Refine to Prompt v2] --> strict JSON schema
                    |
                    v
            [ai_analysis_v2.json]
                    |
                    v
            [Human validation log] --> accept / reject AI claims
                    |
                    v
[Compare Python vs AI] --> discrepancies + explanations
        |
        v
[Top 3 critical issues] + [Action plan] + [Response drafts]
        |
        v
[Management report]  (for leadership decisions)
```

## Mermaid view

```mermaid
flowchart TD
    rawCsv[customers_raw.csv] --> loadClean[Load clean and type-convert]
    loadClean --> pyClassify[Python category and priority]
    loadClean --> stats[Statistical summary]
    loadClean --> anonymise[Anonymised AI export]
    anonymise --> promptV1[Prompt v1]
    promptV1 --> refine[Refine prompts]
    refine --> promptV2[Prompt v2]
    promptV2 --> aiJson[AI JSON output]
    aiJson --> validate[Human validation]
    pyClassify --> compare[Compare classifications]
    validate --> compare
    compare --> topIssues[Top 3 issues and action plan]
    stats --> report[Management report]
    topIssues --> report
    aiJson --> reviewGate[Human review before customer replies]
```

## Stage responsibilities

| Stage | Owner | Output |
|---|---|---|
| Data creation | Analyst | `data/customers_raw.csv` |
| Python processing | `src/main.py` | processed CSV, summary JSON, anonymised export |
| AI analysis | Manual chat with Claude/ChatGPT | prompts + AI JSON/text |
| Validation | Analyst | `ai/validation_log.md` |
| Integration | `ai_integration.py` | comparison JSON, top issues |
| Reporting | `report.py` | `report/management_report.md` |

## Consistency design

- **Python side:** Same cleaning function and fixed keyword dictionaries run on every record, so similar wording tends to produce the same category/priority.
- **AI side:** Prompt v2 uses a closed category list, fixed JSON schema, and the same anonymised input file. Re-running the same prompt version on near-duplicate complaints supports more consistent labelling.
- **Comparison side:** Discrepancies are expected for multi-topic complaints and are explained rather than hidden.

## Data privacy in the workflow

1. Raw CSV may contain fake display names for local processing demos.
2. Before AI analysis, names are removed.
3. Only `customer_id`, complaint text, rating, and priority score are shared with the AI tool.
4. AI drafts are not sent to customers without a human review gate.
