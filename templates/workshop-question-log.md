# Workshop Question Log

> One log per workstream. Every question has a status, an owner and what it blocks. Worked example: AI assistant for a shared operations inbox (illustrative).

## Summary

| Status | Count | Share |
|---|---|---|
| ANSWERED | 14 | 58% |
| PARTIAL | 6 | 25% |
| OPEN | 4 | 17% |
| **Total** | **24** | **100%** |

Blocking build today: 3 (Q-07, Q-15, Q-19).

## Log

| ID | Area | Question | Status | Answer or gap | Source | Owner | Due | Blocks |
|---|---|---|---|---|---|---|---|---|
| Q-01 | Process | How many emails arrive per day? | ANSWERED | 350 average, 600 peak on Mondays | Ops report, Oct | - | - | - |
| Q-02 | Process | How many request types exist? | ANSWERED | 9 | Process narrative v2 | - | - | - |
| Q-03 | Process | What is the current handling time? | ANSWERED | 6 minutes average | Ops SME, workshop 1 | - | - | - |
| Q-07 | Data | How is the customer identifier derived from an email? | OPEN | No rule documented | - | Tech lead | 10 Dec | Document search, CRM lookup |
| Q-08 | Data | Can we get 200 redacted sample emails? | PARTIAL | 80 received. 120 pending privacy review | Data request 3 | Ops lead | 12 Dec | Eval set |
| Q-11 | Systems | Which system is the record for case status? | ANSWERED | Case manager | Solution overview v2.1 | - | - | - |
| Q-12 | Systems | Does the document system expose a search API? | PARTIAL | Yes for metadata. Full text not confirmed | Vendor call notes | Architect | 9 Dec | Draft reply |
| Q-15 | Security | Application or delegated mailbox permissions? | OPEN | Security review scheduled | - | Security | 11 Dec | Mailbox integration |
| Q-16 | Security | Where must data be hosted? | ANSWERED | In-region only | Security standard s3 | - | - | - |
| Q-19 | Rules | Does rule H apply to non-partner accounts? | OPEN | Source doc contradicts rules v3. Likely error | - | Product owner | 9 Dec | Cleansing logic |
| Q-21 | UAT | Who signs off? | ANSWERED | Ops manager and risk partner | Charter | - | - | - |
| Q-23 | Operations | Who reviews AI drafts in stage 1? | ANSWERED | Existing team, 100% review | Workshop 4 | - | - | - |

12 of 24 rows shown.

## Question quality

| Weak | Strong |
|---|---|
| How does the process work? | What triggers a case, and who touches it before it closes? |
| Is the data good? | What share of emails contain the account number in the body? |
| Any security concerns? | May the service read all mailbox folders, or only the inbox? |
| What do you want the AI to do? | Which 3 request types take the most time per week? |

## Rules

1. Ask each question once. Log it before the workshop ends.
2. PARTIAL always states the remaining gap.
3. OPEN always has an owner and a date.
4. An answer without a source is logged as verbal and chased in writing.
5. Review the log at the start of every session. Lead with what blocks build.

## Data and sample request list

| # | Item | Why | Format | Status |
|---|---|---|---|---|
| 1 | 200 redacted inbound emails | Eval set and classifier design | EML or PDF | 80 of 200 |
| 2 | Reply templates | Draft generation | DOCX | Received |
| 3 | Business rules document | Requirements | PDF | Received, v3 |
| 4 | 3 months of volume by request type | Sizing and prioritisation | CSV | Received |
| 5 | API specifications | Contracts | OpenAPI | 1 of 2 |
