# API and Data Mapping

> One document per integration. Complete it before build, not during UAT.

## 1. Integration summary

| Field | Entry |
|---|---|
| Integration name | |
| Source system | |
| Target system | |
| Pattern | REST request and response, webhook, event stream (Kafka, RabbitMQ), batch file |
| Direction | One way, two way |
| Trigger | User action, schedule, event |
| Volume | Average and peak per minute |
| Owner, source side | |
| Owner, target side | |

## 2. Endpoints or topics

| ID | Name | Method or topic | Purpose | Auth | Rate limit | SLA |
|---|---|---|---|---|---|---|
| E1 | | | | OAuth 2.0, API key, mTLS | | p95 latency, uptime |

## 3. Field mapping

| # | Source field | Type | Target field | Type | Required | Transformation | Example |
|---|---|---|---|---|---|---|---|
| 1 | | | | | Y or N | None, format, lookup, derive | |

Rules for this table:

- One row per field. No ranges, no etc.
- Every transformation is written as a rule a tester can check.
- Dates state the time zone. Money states the currency and minor units.

## 4. Reference data

| Code set | Source values | Target values | Unmapped value behaviour |
|---|---|---|---|
| | | | Reject, default, hold for review |

## 5. Error handling

| Condition | Detection | Response | Retry | Alert |
|---|---|---|---|---|
| Timeout | No response in N seconds | Fail gracefully, show cached or partial result | 3 attempts, exponential backoff | After 5 in 5 min |
| 4xx validation | Error code | Log, do not retry, surface to the user | None | Daily summary |
| 5xx provider error | Error code | Queue for retry | 3 attempts | Immediate |
| Duplicate message | Idempotency key | Ignore, return the original result | None | None |
| Out-of-order event | Sequence or timestamp | Hold or reorder | N/A | If backlog over threshold |
| Poison message | Fails N times | Move to dead-letter queue | None | Immediate |

## 6. Data controls

| Control | Requirement |
|---|---|
| Classification | Public, internal, personal, payment |
| In transit | TLS 1.2 or higher |
| At rest | Encrypted, key owner named |
| Masking | Fields masked in logs |
| Retention | Period and deletion method |
| Audit | Who called what, when, with what result |

## 7. Reconciliation

| Check | Frequency | Tolerance | Owner |
|---|---|---|---|
| Record count, source vs target | Daily | 0 | |
| Value total, source vs target | Daily | 0.00 | |
| Failed and dead-lettered items | Daily | Cleared within 1 business day | |

## 8. Test data and environments

| Environment | Base URL or broker | Credentials held by | Test data set |
|---|---|---|---|
| Sandbox | | | |
| UAT | | | |
| Production | | | N/A |

## Sign-off

| Role | Name | Date |
|---|---|---|
| Source system owner | | |
| Target system owner | | |
| Security | | |
