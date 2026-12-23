# AI Suggested Response Drafts (Selected High-Priority Complaints)

**Status:** Draft guidance for human agents only. Do **not** send to customers until the review checklist below is completed.

**Source:** `ai_analysis_v2.json` (prompt v2)

---

## Review checklist (must pass before sending)

1. Facts in the draft match the original complaint (order IDs, amounts, dates).
2. No invented policy promises (refund timelines, compensation amounts).
3. Tone is empathetic and professional; no blame toward the customer.
4. Next step and owner are clear.
5. High-priority / refund / security cases require supervisor approval.
6. No unnecessary personal data is included in the reply.

---

## Draft A — C001 (payment / double charge)

**AI draft outline**

> Acknowledge the double-charge report for order #4821, open a payment investigation, confirm the timeline for a refund decision, and escalate to billing.

**Human-ready candidate (after review)**

> Hello, thank you for reporting this. We have opened investigation case linked to order #4821 regarding a possible duplicate charge of Rs 3500. Our billing team will confirm the payment records and share the outcome of any refund decision. We will update you within one business day.

**Review notes:** Order ID and amount appear in the original complaint. Do not promise an automatic refund until finance confirms.

---

## Draft B — C012 (delivery / missing package)

**AI draft outline**

> Open a missing-delivery investigation with proof-of-delivery review; offer interim status updates.

**Human-ready candidate (after review)**

> Hello, we are sorry that your package shows as delivered but has not reached you. We have started a missing-delivery investigation with the courier and will review the proof-of-delivery details. We will share an update within 24 hours with the next options available under our delivery policy.

**Review notes:** Do not immediately promise a free replacement until investigation completes.

---

## Draft C — C010 (account / security)

**AI draft outline**

> Force logout of sessions, require password reset and 2FA review, and share a security checklist. Do not confirm attacker identity without evidence.

**Human-ready candidate (after review)**

> Hello, thank you for reporting the suspected login attempt. For your protection we recommend securing the account now: reset your password, review active sessions, and confirm two-factor authentication is enabled. Our security support team can guide you through verification steps. We will not disclose speculative details about any third party until account logs are reviewed.

**Review notes:** Security replies must avoid confirming unverified attacker claims.

---

## Draft D — C020 (multi-topic: payment + defect)

**AI draft outline**

> Split into two linked tickets (billing investigation + DOA/defect claim). Avoid combining into a single unresolved thread.

**Human-ready candidate (after review)**

> Hello, we understand there are two serious concerns: a possible double charge and a damaged product. We are opening two linked cases so each issue is tracked clearly — one with billing and one with product quality. You will receive separate updates for each case, starting within one business day.

**Review notes:** Multi-topic complaints should not be forced into one category for workflow purposes.

---

## Draft E — C003 (product defect / blender)

**AI draft outline**

> Collect proof of purchase and photos, start warranty/defect ticket, outline replacement vs repair options without promising a specific outcome until verified.

**Human-ready candidate (after review)**

> Hello, we are sorry your blender stopped working so quickly. Please share your order details and a short video or photo of the issue. We will open a warranty assessment and then confirm whether repair or replacement applies under the product warranty terms.

**Review notes:** Avoid promising "replacement NOW" even though the customer requested it, until eligibility is verified.
