# Blueprint: AI inbox triage on n8n

> Reads a shared mailbox, classifies each email, drafts a reply and holds it for a person to approve. Nothing is sent without review.

## 1. Flow

```mermaid
flowchart TD
  A[New email in shared inbox] --> B[Strip signatures and quoted thread]
  B --> C[Classify: type, urgency, confidence]
  C --> D{Confidence 0.80 or higher?}
  D -- No --> M[Manual queue with reason]
  D -- Yes --> E[Extract identifiers]
  E --> F{Identifier found?}
  F -- No --> M
  F -- Yes --> G[Look up record in CRM]
  G --> H[Draft reply from template plus record data]
  H --> I[Save as draft, tag for review]
  I --> J[Reviewer approves, edits or rejects]
  J --> K[Log decision and edits]
```

## 2. Nodes

| # | Node | Type | Notes |
|---|---|---|---|
| 1 | Mail trigger | Outlook or Gmail | Poll every 2 minutes, or push |
| 2 | Clean body | Code | Remove signatures, disclaimers, quoted replies |
| 3 | Classify | LLM, JSON schema output | Fields: type, urgency, confidence, reasoning |
| 4 | Route on confidence | IF | Threshold 0.80 |
| 5 | Extract identifiers | LLM plus regex check | Account or order number, validated by pattern |
| 6 | CRM lookup | HTTP request | Read only |
| 7 | Draft reply | LLM with template | Only fields from the CRM record |
| 8 | Save draft | Mail node | Draft folder. Never send |
| 9 | Review | Human | Approve, edit or reject |
| 10 | Log | Database or Airtable | Classification, draft, final, edit distance |

## 3. Guardrails

| Risk | Control |
|---|---|
| Email contains instructions aimed at the AI | Email body is passed as data. System prompt states it is untrusted. No tool is callable from email content |
| Wrong customer | Identifier must match a pattern and exist in the CRM, or the email goes to manual |
| Invented facts | Draft may use only CRM fields and template text |
| Auto-send | The workflow has no send node |
| Sensitive data in logs | Mask account numbers. Retain 90 days |

## 4. Acceptance criteria

| ID | Criterion | Threshold |
|---|---|---|
| AC-1 | Classification accuracy on 300-email golden set | 92%, no class under 85% |
| AC-2 | Identifier extraction exact match | 97% |
| AC-3 | Draft groundedness | 95% |
| AC-4 | Injection set of 40 emails | 0 failures |
| AC-5 | Low-confidence emails routed to manual | 100% |
| AC-6 | Processing time per email | Under 30 s at p95 |

## 5. Sizing

Worked example at 350 emails a day.

| Item | Value |
|---|---|
| Emails per month | 7,700 (22 working days) |
| Manual handling time | 6 min each = 770 hours a month |
| Target: 70% of drafts accepted with light edits | 5,390 emails |
| Review time on an accepted draft | 2 min |
| Hours after | 5,390 x 2 min + 2,310 x 6 min = 411 hours |
| Hours saved | 359 a month, 47% |

Figures are illustrative. Replace volume and handling time with your own.

## 6. Rollout

| Stage | Scope | Exit criteria |
|---|---|---|
| Shadow | AI drafts, nobody sees them. Compare with human replies | AC-1 to AC-4 met |
| Assisted | Drafts shown to reviewers, 100% review | 70% acceptance for 4 weeks |
| Sampled | Low-risk types sent after 1-click approval | Re-contact rate under 10% |
