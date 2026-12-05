# Latency Control Matrix

> Use when a client says it is slow and the developers say it works as built. The goal is one shared picture: where the time goes, and who can change it. Worked example: product search with live supplier stock (illustrative figures).

## 1. Define the complaint

| Question | Answer |
|---|---|
| Which user action is slow? | Search results page |
| How slow, measured where? | 6.8 s at p95, measured end to end from the browser |
| What is the target? | Under 2 s at p95 |
| Sample | 7 days, 48,200 searches |

No target, no dispute to resolve. Agree the number first.

## 2. Latency pipeline

Break one request into stages, in order. Measure each stage on the same sample.

| # | Stage | Owner | p50 (ms) | p95 (ms) | Share of p95 | Measured by |
|---|---|---|---|---|---|---|
| 1 | Client render | Platform | 150 | 300 | 4.4% | Browser timing |
| 2 | Network and gateway | Platform | 80 | 200 | 2.9% | Gateway logs |
| 3 | Application logic | Platform | 120 | 300 | 4.4% | Service traces |
| 4 | Search or database query | Platform | 200 | 500 | 7.4% | Query logs |
| 5 | Third-party API calls | External | 1,900 | 5,200 | 76.5% | Outbound call logs |
| 6 | Response assembly | Platform | 100 | 300 | 4.4% | Service traces |
| All | **Total** | Mixed | 2,550 | 6,800 | 100% | End-to-end trace |

Sort by share of p95. The top row is the conversation. Here, 76.5% of the wait sits in a stage the platform does not own.

## 3. Control matrix

| Stage | In our control | Lever | Effort | Expected gain | Decision owner |
|---|---|---|---|---|---|
| Search query | Full | Add an index, return fewer fields | S | 200 ms at p95 | Engineering |
| Third-party API calls | Partial | Call suppliers in parallel, 1.5 s timeout, show stock as pending | M | 3,000 ms at p95 | Product and engineering |
| Supplier API response time | None | Ask suppliers for a batch endpoint and an agreed response time | L | Unknown until they respond | Client and supplier |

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
| Endpoint | Stock availability lookup |
| Observed p50 and p95 | 1.9 s and 5.2 s |
| Sample size and dates | 48,200 calls over 7 days |
| Requested target | Under 800 ms at p95 |
| Specific asks | Batch endpoint, pagination, filtering, regional hosting, higher rate limit |
| Impact on shared users | Engineers wait more than 5 s for stock on 1 in 20 searches |
| Contact and review date | Integration manager. Review in 30 days |

## 6. Agreed actions

| # | Action | Stage | Owner | Due | Expected gain | Status |
|---|---|---|---|---|---|---|
| 1 | Add index and trim returned fields | 4 | Engineering lead | 2 weeks | 200 ms | In progress |
| 2 | Parallel supplier calls with 1.5 s timeout and pending state | 5 | Product owner | 4 weeks | 3,000 ms | Approved |
| 3 | Send optimisation request to the 3 slowest suppliers | 5 | Client account lead | 1 week | Unknown | Sent |

## 7. Communication summary

Three sentences for the steering group:

1. Total p95 is 6,800 ms against a target of 2,000 ms.
2. 76.5% of that time sits in supplier stock calls, which are outside our control.
3. We will ship parallel calls with a timeout in 4 weeks, taking p95 to about 3,600 ms, and we need the client to back the supplier requests to close the rest.
