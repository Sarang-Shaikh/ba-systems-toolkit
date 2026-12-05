# Process Map and RACI

> Map the process as it is, then as it will be, then say who does what. Worked example: client onboarding for a banking data integration (illustrative).

## 1. As-is process

```mermaid
flowchart LR
  A[Sales hands over client] --> B[Client signs authority form]
  B --> C[Request sent to bank]
  C --> D{Bank confirms?}
  D -- No reply in 10 days --> C
  D -- Yes --> E[Technical setup]
  E --> F[Test data feed]
  F --> G{Feed correct?}
  G -- No --> E
  G -- Yes --> H[Go live and notify client]
```

## 2. Step table

| # | Step | Owner | System | Avg time | Wait time | Pain point |
|---|---|---|---|---|---|---|
| 1 | Handover from sales | Sales | CRM | 15 min | 1 day | Missing account details in 30% of handovers |
| 2 | Authority form signed | Client | E-sign | 10 min | 3 days | Form sent to wrong signatory |
| 3 | Request to bank | Integrations | Email | 10 min | 0 | Manual, no tracking |
| 4 | Bank confirmation | Bank | Email | 5 min | 8 days | Outside our control. No SLA |
| 5 | Technical setup | Integrations | Admin console | 30 min | 1 day | None noted |
| 6 | Test feed | Integrations | Data sync tool | 20 min | 1 day | None noted |
| 7 | Go live | Customer success | CRM | 10 min | 0 | Client not always told |
| All | **Total** | All | All | **100 min** | **14 days** | - |

Touch time is 100 minutes. Elapsed time is 14 days. 57% of the wait is step 4.

## 3. Improvement options

| # | Change | Step | Effort | Expected gain | In our control |
|---|---|---|---|---|---|
| 1 | Mandatory fields on the handover form | 1 | S | Removes 30% rework | Full |
| 2 | Signatory confirmed before sending the form | 2 | S | 1 to 2 days | Full |
| 3 | Tracked request with automatic 5-day chaser | 3, 4 | M | 2 to 3 days | Partial |
| 4 | Weekly status update generated from the tracker | All | S | Fewer status queries | Full |
| 5 | Agreed turnaround with each bank | 4 | L | Up to 5 days | None. Needs partner agreement |

## 4. To-be process

```mermaid
flowchart LR
  A[Validated handover] --> B[Signatory confirmed, form signed]
  B --> C[Tracked request to bank]
  C --> D{Confirmed in 5 days?}
  D -- No --> X[Automatic chaser and flag]
  X --> D
  D -- Yes --> E[Technical setup and test feed]
  E --> H[Go live, client notified automatically]
```

## 5. RACI

R = does the work. A = accountable, 1 per row. C = consulted. I = informed.

| Activity | Sales | Customer success | Integrations | Support | Client | Bank |
|---|---|---|---|---|---|---|
| Handover with complete details | R, A | I | C | - | - | - |
| Authority form | I | A | C | - | R | - |
| Request to bank | - | I | R, A | - | - | C |
| Bank confirmation | - | I | A | - | - | R |
| Technical setup and test | - | I | R, A | C | - | - |
| Go-live notice | I | R, A | C | I | I | - |
| Weekly status update | I | I | R, A | I | - | - |

## 6. RACI checks

- [x] Exactly 1 A per row
- [x] At least 1 R per row
- [x] No role is R on everything
- [x] External parties appear where the process depends on them

## 7. Weekly status format

| Client | Stage | Days in stage | Waiting on | Next action | Date |
|---|---|---|---|---|---|
| Client 1 | Bank confirmation | 6 | Bank | Chaser sent | 9 Dec |
| Client 2 | Test feed | 1 | Integrations | Validate 3 accounts | 8 Dec |
| Client 3 | Authority form | 4 | Client | Confirm signatory | 8 Dec |
