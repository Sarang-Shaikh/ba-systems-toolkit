# UAT Pack

> Sign-off with evidence. Every scenario traces to a requirement in the [requirements spec](requirements-spec.md).

## 1. Scope

| Field | Entry |
|---|---|
| Release | |
| UAT window | Start and end dates |
| Environment | |
| UAT lead | |
| Business sign-off owner | |

## 2. Entry criteria

- [ ] All Must requirements built and deployed to UAT
- [ ] System and integration testing passed, 0 open Severity 1 or 2 defects
- [ ] Test data loaded and verified
- [ ] Testers named, trained and given access
- [ ] Third-party sandboxes available

## 3. Scenarios

| ID | Requirement | Scenario | Steps | Expected result | Actual | Pass or Fail | Evidence | Tester | Date |
|---|---|---|---|---|---|---|---|---|---|
| UAT-01 | FR1 | | Given, when, then | | | | Screenshot or log ref | | |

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
| D-01 | | | | | | | |

## 6. Daily status

| Date | Planned | Run | Passed | Failed | Blocked | Pass rate | Open S1 | Open S2 |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

## 7. Exit criteria

- [ ] 100% of Must scenarios run
- [ ] 95% or more of all scenarios passed
- [ ] 0 open Severity 1 or 2 defects
- [ ] Severity 3 defects have an owner and a date
- [ ] Rollback plan tested
- [ ] Support team briefed

## 8. Sign-off

| Decision | Go, Go with conditions, No go |
|---|---|
| Conditions | |

| Role | Name | Date |
|---|---|---|
| Business owner | | |
| Product | | |
| Engineering | | |
