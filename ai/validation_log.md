# AI Validation Log

All AI findings were checked against `data/customers_raw.csv` and the anonymised export. AI outputs are **not** treated as verified facts until validated.

## Prompt refinement summary

| Version | Observation | Action taken |
|---|---|---|
| Prompt v1 | Vague ask; prose answer; unsafe advice ("always refund immediately", "fire the courier partner") | Rewrote as prompt v2 |
| Prompt v2 | Forced closed category/priority lists, JSON schema, uncertainty notes, no PII | Accepted for integration |

## Checks performed

1. Every `customer_id` in AI JSON exists in the valid processed dataset.
2. Category labels are from the allowed list.
3. Priority labels are from the allowed list.
4. Quoted facts (order IDs, amounts) exist in the original complaint text.
5. Recurring-concern frequency estimates are plausible vs. actual counts.
6. Response drafts do not invent policy guarantees.

## Findings

### PASS examples

| Check | Result |
|---|---|
| C001 order #4821 and Rs 3500 | Present in original complaint — AI summary accurate |
| C011 order #5102 double GST | Present in original complaint — AI summary accurate |
| C027 treated as `unknown` | Correct; text is a validation placeholder |
| No customer names sent to AI | Confirmed; anonymised JSON used |
| C010 security guidance cautious | AI correctly avoided naming an attacker |

### FAIL / unsupported AI claims (must not be used as facts)

| ID / Area | AI claim | Validation result |
|---|---|---|
| Prompt v1 overall | "Always refund immediately" / "fire the courier partner" | **Unsupported.** No policy evidence in dataset. Rejected. |
| C006 response draft | Originally mentioned "Rs 12,000 deduction" | **Incorrect / invented.** Original complaint does not state an amount. The draft was corrected in the validated v2 JSON before integration. |
| Prompt v1 C027 | Suggested "ignore?" casually | Weak handling; v2 correctly marks unknown and blocks customer reply |

### Intentional Python vs AI discrepancies (expected, not AI "bugs")

| Customer | Python | AI | Likely reason |
|---|---|---|---|
| C020 | `product_defect` | `payment` (secondary: product_defect) | Multi-topic complaint. Keyword scorer weighted damaged/broken/defective higher; AI prioritised explicit double-charge. |
| C008 | `product_defect` | `product_defect` (secondary payment/delivery) | Mostly aligned; AI adds secondary topics Python cannot express. |
| C019 | `customer_service` / high | `customer_service` / high | Match. Refund is secondary for AI. |

## Count spot-checks

| Metric | Python summary | AI recurring estimate | Verdict |
|---|---|---|---|
| Payment-related high concern | Multiple payment + multi-topic cases | payment_errors ≈ 6 | Plausible |
| Delivery reliability | 5 delivery classifications (+ C027 unknown) | delivery_reliability ≈ 5 | Plausible |
| Product defects | 6 python product_defect (includes C020) | product_defects ≈ 5 | Close; difference explained by C020 primary-label choice |

## Responsible AI handling notes

- Only `customer_id`, complaint text, rating, and priority_score were shared with the AI tool.
- Fake customer names in the raw CSV were **not** included in the AI prompt context.
- High-priority and refund/security drafts require human approval (`ai/outputs/response_drafts_selected.md`).

## Conclusion

Prompt v2 output is usable as **decision support** after correcting the invented C006 amount and rejecting v1 policy opinions. The current `ai_analysis_v2.json` contains the corrected, amount-free C006 draft; integration uses this validated file only.
