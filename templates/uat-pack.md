# UAT Pack

> Worked example: order status self-service for a retailer (illustrative). Sign-off with evidence. Every scenario traces to a requirement in the [requirements spec](requirements-spec.md).

## 1. Scope

| Field | Entry |
|---|---|
| Release | Order Status Self-Service 1.0 |
| UAT window | 2 to 13 February, 10 working days |
| Environment | UAT, refreshed with masked production data |
| UAT lead | Senior Business Analyst |
| Business sign-off owner | Head of Customer Experience |

## 2. Entry criteria

- [x] All Must requirements built and deployed to UAT
- [x] System and integration testing passed, 0 open Severity 1 or 2 defects
- [x] Test data loaded and verified
- [x] Testers named, trained and given access
- [x] Third-party sandboxes available

## 3. Scenarios

| ID | Requirement | Scenario | Steps | Expected result | Actual | Pass or Fail | Evidence | Tester | Date |
|---|---|---|---|---|---|---|---|---|---|
| UAT-01 | FR1 | Look up with valid order number and email | Given a valid pair, when submitted, then the order shows | Status, items, expected date shown | As expected | Pass | SS-001 | Tester 1 | 3 Feb |
| UAT-02 | FR1 | Look up with wrong email | Given a valid order number and wrong email, when submitted | Generic not-found. No order data | As expected | Pass | SS-002 | Tester 1 | 3 Feb |
| UAT-06 | FR2 | Order with 3 shipments | Given 3 shipments, when viewed | 3 statuses and dates | 2 shown | Fail | SS-006, D-01 | Tester 2 | 4 Feb |
| UAT-21 | FR9 | Expected date moves 3 days | Given a 3-day move, when recorded | Notice within 1 hour with old and new dates | Notice in 12 min | Pass | LOG-021 | Tester 3 | 5 Feb |
| UAT-22 | FR9 | Customer opted out | Given opt-out, when date moves | No notice. Change visible in lookup | As expected | Pass | LOG-022 | Tester 3 | 5 Feb |

Cover each of these for every Must requirement:

| Type | Example |
|---|---|
| Happy path | Standard user, standard data |
| Boundary | Minimum, maximum, zero, empty |
| Negative | Invalid input, missing permission |
| Integration failure | Third party slow or down |
| Role based | Each role sees only what it should |

## 4. Defect severity

| Severity | Definition | Fix target | Blocks sign-off |
|---|---|---|---|
| 1 Critical | Core process cannot complete, data loss, security issue | 1 business day | Yes |
| 2 High | Major function wrong, no workaround | 2 business days | Yes |
| 3 Medium | Function wrong, workaround exists | Before go-live or agreed date | No, with agreed plan |
| 4 Low | Cosmetic | Backlog | No |

## 5. Defect log

| ID | Scenario | Summary | Severity | Raised | Owner | Status | Retest result |
|---|---|---|---|---|---|---|---|
| D-01 | UAT-06 | Third shipment missing when 2 shipments share a carrier | 2 High | 4 Feb | Engineering lead | Fixed | Pass, 6 Feb |
| D-02 | UAT-14 | Expected date shown in US format | 3 Medium | 5 Feb | Front-end developer | Fixed | Pass, 9 Feb |
| D-03 | UAT-27 | Footer link misaligned on mobile | 4 Low | 6 Feb | Front-end developer | Backlog | Not retested |

## 6. Daily status

| Date | Planned | Run | Passed | Failed | Blocked | Pass rate | Open S1 | Open S2 |
|---|---|---|---|---|---|---|---|---|
| 3 Feb | 12 | 12 | 12 | 0 | 0 | 100% | 0 | 0 |
| 4 Feb | 24 | 22 | 20 | 2 | 2 | 91% | 0 | 1 |
| 6 Feb | 36 | 36 | 34 | 2 | 0 | 94% | 0 | 0 |
| 12 Feb | 40 | 40 | 39 | 1 | 0 | 98% | 0 | 0 |

Daily status is cumulative. Pass rate = passed / run.

## 7. Exit criteria

- [x] 100% of Must scenarios run
- [x] 95% or more of all scenarios passed
- [x] 0 open Severity 1 or 2 defects
- [x] Severity 3 defects have an owner and a date
- [x] Rollback plan tested
- [x] Support team briefed

## 8. Sign-off

| Decision | Go with conditions |
|---|---|
| Conditions | D-03 fixed in the first patch release. Monitoring dashboard live before launch |

| Role | Name | Date |
|---|---|---|
| Business owner | Head of Customer Experience | 13 Feb |
| Product | Product Owner | 13 Feb |
| Engineering | Engineering Lead | 13 Feb |
