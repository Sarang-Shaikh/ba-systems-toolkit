# Requirements Specification

> Business-level spec. It states what the system must do and why. It does not state how to build it. Worked example: order status self-service for a retailer (illustrative).

## 1. Document control

| Field | Entry |
|---|---|
| Title | Order Status Self-Service, Phase 1 |
| Version | 1.2 |
| Author | Senior Business Analyst |
| Approvers | Head of Customer Experience, Product Owner, Engineering Lead |
| Status | Approved |

## 2. Problem and outcome

| Item | Detail |
|---|---|
| Problem | Customers cannot see order progress, so they call. 4 in 10 calls to the contact centre are order status questions |
| Outcome | Customers find order status themselves in under 1 minute |
| Success measure | Order status contacts per 100 orders: baseline 40, target 28, within 2 quarters of launch |

## 3. Scope by phase

| Phase | Delivers | Depends on |
|---|---|---|
| 1 | Order lookup, shipment tracking and delay notices using data the order and carrier systems already hold | Nothing new |
| 2 | Manufacturing milestones for made-to-order items | Supplier milestone feed. Owner: Supply planning |

**Out of scope:** changing delivery dates, cancellations, refunds, marketplace seller orders.

## 4. Users and scenarios

| ID | User | Scenario | Frequency |
|---|---|---|---|
| S1 | Customer | When I am waiting for a delivery, I need to see where my order is, so that I can plan to be home | 2 to 3 times per order |
| S2 | Customer | When my delivery date moves, I need to be told, so that I do not have to chase | 1 in 5 orders |
| S3 | Contact centre agent | When a customer calls, I need 1 view of the order, so that I do not check 4 systems | 150 calls a day |

## 5. Business rules

One rule per row. Plain language. No field names, no tech.

| ID | Rule | Example | Source |
|---|---|---|---|
| BR1 | An order is shown only when order number and email both match | Given a correct order number and a wrong email, when submitted, then no order data is shown | Security lead, written |
| BR2 | Each shipment on an order has its own status and date | Given an order with 3 shipments, when viewed, then 3 statuses are shown | Operations manager, workshop 2 |
| BR6 | A delay notice is sent when the expected date moves by 2 or more days | Given a move of 1 day, when recorded, then no notice is sent | CX lead, written |

## 6. Functional requirements

| ID | Requirement | Priority | Scenario | Rules | Acceptance test |
|---|---|---|---|---|---|
| FR1 | The system must let a customer look up an order with order number and email | Must | S1 | BR1 | UAT-01 to 05 |
| FR2 | The system must show status and expected date per shipment | Must | S1 | BR2 | UAT-06 to 09 |
| FR9 | The system must send a notice when the expected date moves by 2 or more days | Must | S2 | BR6 | UAT-21 to 24 |
| FR14 | The system must give agents 1 consolidated order view | Should | S3 | BR2 | UAT-31 to 33 |

## 7. Data requirements

| Data item | Meaning | Source system | Freshness needed | Owner |
|---|---|---|---|---|
| Order status | Current stage of the order | Order management | Real time | Digital |
| Shipment tracking event | Carrier scan or milestone | Carrier aggregator | Real time | Operations |
| Expected delivery date | Current best estimate | Supply planning | Daily | Supply planning |
| Contact preference | Channel and opt-in | CRM | Real time | Customer experience |

## 8. Non-functional requirements

| ID | Category | Requirement | Measure |
|---|---|---|---|
| NFR1 | Performance | Order lookup response time | Under 2 s at p95 |
| NFR2 | Availability | Uptime | 99.9% monthly |
| NFR3 | Security | Rate limit failed lookups. Encrypt in transit and at rest. Log every lookup | 5 attempts per 10 min. TLS 1.2+. Audit log kept 12 months |
| NFR4 | Compliance | Privacy law and internal security standard | Privacy impact assessment signed off |
| NFR5 | Volume | Peak load | 600 lookups per minute |

## 9. Dependencies and control

| Dependency | Owner | In our control | Risk if late or slow | Mitigation |
|---|---|---|---|---|
| Carrier tracking feed | Carrier aggregator vendor | No | Stale tracking shown to customers | Show last-updated time. Alert at 2 hours |
| Order system API | Digital team | Yes | Lookup unavailable | Cache last known status for 15 minutes |
| SMS and email gateway | Messaging vendor | No | Delay notices not delivered | Retry 3 times, then show in order lookup |

## 10. Assumptions and open questions

| ID | Item | Type | Owner | Due | Status |
|---|---|---|---|---|---|
| A1 | Customers have the order number from their confirmation email | Assumption | CX lead | 12 Dec | Confirmed |
| A2 | Is expected date available for store-fulfilled orders? | Question | Operations manager | 15 Dec | Open |
| A3 | Marketplace seller orders stay out of scope until phase 3 | Assumption | Product owner | 12 Dec | Confirmed |

## 11. Traceability

| Scenario | Rule | Requirement | Test |
|---|---|---|---|
| S1 | BR1 | FR1 | UAT-01 to 05 |
| S1 | BR2 | FR2 | UAT-06 to 09 |
| S2 | BR6 | FR9 | UAT-21 to 24 |
| S3 | BR2 | FR14 | UAT-31 to 33 |

Every row complete, or the requirement is not ready.

## Review checklist

- [x] No solution design in sections 4 to 6
- [x] Every requirement has a priority and an acceptance test
- [x] Every NFR has a number
- [x] Every external dependency has an owner outside the team
- [x] Phase 1 can ship without Phase 2
