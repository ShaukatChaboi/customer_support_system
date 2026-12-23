# Reliability, Accuracy Checks, Risks, and Expansion

## 1. Producing consistent results for similar queries

### Python consistency

- Complaint text is always cleaned with the same steps (lowercase, punctuation removal, whitespace normalisation).
- Categories come from fixed keyword dictionaries in `classifier.py`.
- Priority uses the same conditional rules: urgent keywords, rating, and priority score.
- Because the logic is deterministic, two complaints with the same cleaned text receive the same labels.

### AI consistency

- Use the same prompt version (v2) and the same closed category/priority lists.
- Feed the same anonymised schema every time.
- Prefer low creativity / low temperature settings when the AI tool supports them.
- Spot-check near-duplicate complaints (for example two late-delivery cases) and confirm labels stay stable.
- Keep prompt text under version control so results can be reproduced later.

### Combined approach

- Treat Python labels as a stable baseline.
- Use AI for nuance (tone, multi-topic understanding, draft wording).
- When they disagree, record the discrepancy and apply a human decision rule (for example: financial keywords → payment primary).

## 2. Checking AI responses before sharing with customers

Before any AI-assisted reply is sent:

1. **Schema check** — required fields present; category/priority in allowed lists.
2. **Fact check** — order IDs, amounts, and dates must appear in the original complaint or trusted systems.
3. **Policy check** — no refund, replacement, or compensation promise unless policy confirms it.
4. **Tone check** — professional, empathetic, no blame.
5. **Risk gate** — high-priority, security, and payment cases need supervisor approval.
6. **Validation log** — unsupported claims are recorded and removed (see `ai/validation_log.md`).

Example caught during this project: AI draft for C006 invented a "Rs 12,000" amount that does not exist in the complaint. That text must not reach the customer.

## 3. Risks of using AI for customer support

| Risk | Impact | Mitigation |
|---|---|---|
| Incorrect or hallucinated replies | Wrong refunds, legal/trust damage | Human review gate; fact checks |
| Sensitive data exposure | Privacy breach if names/emails sent to external AI | Anonymised exports only |
| Prompt injection in complaint text | Model may follow malicious instructions inside a ticket | Treat complaint text as untrusted data |
| Inconsistent tone or category drift | Uneven customer experience | Fixed prompt version + Python baseline |
| Over-reliance on AI | Staff stop verifying facts | Training + mandatory validation log |
| Bias | Uneven treatment of similar cases | Sample audits across categories |

## 4. Expanding into an AI assistant for support employees

A practical next step is an **agent-assist** tool (not fully autonomous replies):

1. Ticket arrives in the queue.
2. Python pre-classifies category and priority instantly.
3. AI suggests a draft reply and a short case summary.
4. Agent edits, approves, or rejects the draft.
5. System stores the final sent reply and any corrections.
6. Corrections feed prompt improvements and keyword updates.

Additional features:

- Side-by-side Python vs AI labels on the agent screen.
- Automatic redaction of emails/phone numbers before AI calls.
- Audit log of every AI suggestion and human override.
- Feedback buttons ("accurate", "wrong category", "unsafe promise") to improve quality over time.

This keeps humans accountable while reducing time spent on repetitive triage and first-draft writing.
