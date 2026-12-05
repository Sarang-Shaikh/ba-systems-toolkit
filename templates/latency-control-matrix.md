# Latency Control Matrix

> Use when a client says it is slow and the developers say it works as built. The goal is one shared picture: where the time goes, and who can change it.

## 1. Define the complaint

| Question | Answer |
|---|---|
| Which user action is slow? | e.g. search results page |
| How slow, measured where? | Browser, API gateway, service logs |
| What is the target? | e.g. under 2 s at p95 |
| Sample | Date range, request count |

No target, no dispute to resolve. Agree the number first.

## 2. Latency pipeline

Break one request into stages, in order. Measure each stage on the same sample.

| # | Stage | Owner | p50 (ms) | p95 (ms) | Share of p95 | Measured by |
|---|---|---|---|---|---|---|
| 1 | Client render | Platform | | | | Browser timing |
| 2 | Network and gateway | Platform | | | | Gateway logs |
| 3 | Application logic | Platform | | | | Service traces |
| 4 | Search or database query | Platform | | | | Query logs |
| 5 | Third-party API calls | External | | | | Outbound call logs |
| 6 | Response assembly | Platform | | | | Service traces |
| | **Total** | | | | 100% | |

Sort by share of p95. The top row is the conversation.

## 3. Control matrix

| Stage | In our control | Lever | Effort | Expected gain | Decision owner |
|---|---|---|---|---|---|
| | Full | Code, query or index change | S, M, L | ms at p95 | Engineering |
| | Partial | Caching, timeouts, parallel calls, degrade gracefully | S, M, L | ms at p95 | Product and engineering |
| | None | Request to the third party, contract or SLA change | S, M, L | Unknown until they respond | Client and supplier |

Three honest labels: Full, Partial, None. Most deadlocks come from arguing about a None row as if it were Full.

## 4. Options for stages outside our control

| Option | What the user sees | Trade-off |
|---|---|---|
| Timeout and show partial results | Fast page, some data marked pending | Completeness |
| Cache with a freshness label | Fast page, data up to N minutes old | Accuracy |
| Load asynchronously | Results first, live data fills in | Build effort |
| Call in parallel, not in sequence | Same data, sooner | Load on the third party |
| Ask the third party to optimise | No change until delivered | Time and influence |

## 5. Third-party optimisation request

Send one page per supplier.

| Field | Entry |
|---|---|
| Endpoint | |
| Observed p50 and p95 | |
| Sample size and dates | |
| Requested target | |
| Specific asks | Batch endpoint, pagination, filtering, regional hosting, higher rate limit |
| Impact on shared users | |
| Contact and review date | |

## 6. Agreed actions

| # | Action | Stage | Owner | Due | Expected gain | Status |
|---|---|---|---|---|---|---|
| 1 | | | | | | |

## 7. Communication summary

Three sentences for the steering group:

1. Total p95 is X ms against a target of Y ms.
2. Z% of that time sits in [stage], which is [in or outside] our control.
3. We will do [actions] by [date], and we need [decision] from [owner].
