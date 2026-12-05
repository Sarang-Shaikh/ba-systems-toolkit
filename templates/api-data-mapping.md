# API and Data Mapping

> One document per integration. Complete it before build, not during UAT. Worked example: carrier tracking events into an order visibility service (illustrative).

## 1. Integration summary

| Field | Entry |
|---|---|
| Integration name | Carrier tracking events |
| Source system | Carrier aggregator |
| Target system | Order visibility service |
| Pattern | Webhook in, queued on RabbitMQ, REST call out for backfill |
| Direction | One way, source to target |
| Trigger | Event: carrier status change |
| Volume | 40 average, 300 peak per minute |
| Owner, source side | Vendor integration manager |
| Owner, target side | Digital engineering lead |

## 2. Endpoints or topics

| ID | Name | Method or topic | Purpose | Auth | Rate limit | SLA |
|---|---|---|---|---|---|---|
| E1 | Tracking webhook | POST /webhooks/tracking | Receive status changes | Signed payload, shared secret | 600 per minute | Acknowledge under 1 s |
| E2 | Tracking backfill | GET /shipments/{id}/events | Recover missed events | OAuth 2.0 | 120 per minute | p95 under 800 ms, 99.9% uptime |

## 3. Field mapping

| # | Source field | Type | Target field | Type | Required | Transformation | Example |
|---|---|---|---|---|---|---|---|
| 1 | tracking_number | String | shipment.tracking_number | String(30) | Y | None | AU123456789 |
| 2 | event_code | String | tracking_event.status | Enum | Y | Lookup: carrier code to normalised status | OFD to out_for_delivery |
| 3 | event_time | ISO 8601 with offset | tracking_event.occurred_at | Datetime, UTC | Y | Convert to UTC | 2026-11-03T13:14:00+11:00 to 02:14:00Z |
| 4 | location.suburb | String | tracking_event.location | String(60) | N | Title case | PARRAMATTA to Parramatta |
| 5 | eta | Date, local | shipment.expected_date | Date | N | None. Null allowed | 2026-11-05 |
| 6 | event_id | UUID | tracking_event.source_event_id | UUID | Y | None. Used as idempotency key | 7f3c... |

Rules for this table:

- One row per field. No ranges, no etc.
- Every transformation is written as a rule a tester can check.
- Dates state the time zone. Money states the currency and minor units.

## 4. Reference data

| Code set | Source values | Target values | Unmapped value behaviour |
|---|---|---|---|
| Carrier event code | 42 carrier codes | 7 normalised statuses | Hold for review, alert, show last known status |
| Carrier name | 9 carrier ids | Display names | Default to Carrier |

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
| Classification | Personal: delivery suburb and tracking number |
| In transit | TLS 1.2 or higher |
| At rest | Encrypted. Key owner: platform security |
| Masking | Tracking number masked to last 4 in logs |
| Retention | 24 months, automated purge |
| Audit | Who called what, when, with what result |

## 7. Reconciliation

| Check | Frequency | Tolerance | Owner |
|---|---|---|---|
| Record count, source vs target | Daily | 0 | Digital engineering lead |
| Value total, source vs target | Daily | Not applicable. No monetary values | Digital engineering lead |
| Failed and dead-lettered items | Daily | Cleared within 1 business day | Operations analyst |

## 8. Test data and environments

| Environment | Base URL or broker | Credentials held by | Test data set |
|---|---|---|---|
| Sandbox | sandbox.vendor.example | Engineering lead, in the secrets vault | 50 synthetic shipments |
| UAT | uat.vendor.example | Engineering lead, in the secrets vault | 500 replayed, masked events |
| Production | api.vendor.example | Platform security, in the secrets vault | Not applicable |

## Sign-off

| Role | Name | Date |
|---|---|---|
| Source system owner | Vendor integration manager | 2026-11-20 |
| Target system owner | Digital engineering lead | 2026-11-20 |
| Security | Security lead | 2026-11-21 |
