# Requirements Specification

> Business-level spec. It states what the system must do and why. It does not state how to build it.

## 1. Document control

| Field | Entry |
|---|---|
| Title | |
| Version | |
| Author | |
| Approvers | Business owner, Product, Engineering lead |
| Status | Draft, In review, Approved |

## 2. Problem and outcome

| | |
|---|---|
| Problem | Who is affected, how often, what it costs |
| Outcome | The measurable change when this is live |
| Success measure | Metric, baseline, target, date |

## 3. Scope by phase

| Phase | Delivers | Depends on |
|---|---|---|
| 1 | Value from data and systems that exist today | Nothing new |
| 2 | Extensions that need a new integration or data source | Named dependency and owner |

**Out of scope:** list it, so nobody assumes it.

## 4. Users and scenarios

| ID | User | Scenario | Frequency |
|---|---|---|---|
| S1 | | When [situation], I need to [action], so that [outcome] | |

## 5. Business rules

One rule per row. Plain language. No field names, no tech.

| ID | Rule | Example | Source |
|---|---|---|---|
| BR1 | | Given, when, then | Who confirmed it |

## 6. Functional requirements

| ID | Requirement | Priority | Scenario | Rules | Acceptance test |
|---|---|---|---|---|---|
| FR1 | The system must ... | Must, Should, Could | S1 | BR1 | UAT-01 |

## 7. Data requirements

| Data item | Meaning | Source system | Freshness needed | Owner |
|---|---|---|---|---|
| | | | Real time, hourly, daily | |

## 8. Non-functional requirements

| ID | Category | Requirement | Measure |
|---|---|---|---|
| NFR1 | Performance | Response time | e.g. under 2 s at p95 |
| NFR2 | Availability | Uptime | e.g. 99.9% monthly |
| NFR3 | Security | Access, encryption, audit | Mapped control |
| NFR4 | Compliance | SOC 2, ISO 27001, PCI DSS as applicable | Evidence required |
| NFR5 | Volume | Peak load | Requests per minute |

## 9. Dependencies and control

| Dependency | Owner | In our control | Risk if late or slow | Mitigation |
|---|---|---|---|---|
| | | Yes or No | | |

## 10. Assumptions and open questions

| ID | Item | Type | Owner | Due | Status |
|---|---|---|---|---|---|
| A1 | | Assumption or Question | | | |

## 11. Traceability

| Scenario | Rule | Requirement | Test |
|---|---|---|---|
| S1 | BR1 | FR1 | UAT-01 |

Every row complete, or the requirement is not ready.

## Review checklist

- [ ] No solution design in sections 4 to 6
- [ ] Every requirement has a priority and an acceptance test
- [ ] Every NFR has a number
- [ ] Every external dependency has an owner outside the team
- [ ] Phase 1 can ship without Phase 2
