# User Stories and Acceptance Criteria

> Worked example: order status self-service for a retailer (illustrative). Structure: epic, story, criteria, trace.

## 1. Story map

| Epic | Stories | Must | Should | Could |
|---|---|---|---|---|
| E1 Order lookup | 4 | 3 | 1 | 0 |
| E2 Shipment tracking | 3 | 2 | 1 | 0 |
| E3 Proactive updates | 4 | 2 | 1 | 1 |
| E4 Hand-off to agent | 2 | 2 | 0 | 0 |
| E5 Reporting | 2 | 0 | 1 | 1 |
| **Total** | **15** | **9** | **4** | **2** |

## 2. Story format

    As a [user]
    I want [capability]
    So that [outcome]

A story is ready when it passes INVEST: Independent, Negotiable, Valuable, Estimable, Small, Testable.

## 3. Worked stories

### US-01 Look up an order by number

As a customer, I want to enter my order number and email, so that I can see my order status without calling.

| # | Given | When | Then |
|---|---|---|---|
| 1 | A valid order number and matching email | I submit | I see status, items and expected date |
| 2 | A valid order number and wrong email | I submit | I see a generic not-found message. No order data shown |
| 3 | An order with 3 shipments | I view it | Each shipment shows its own status and date |
| 4 | The order system is unavailable | I submit | I see a retry message and the support contact |
| 5 | 5 failed attempts in 10 minutes | I submit again | I am rate limited for 15 minutes |

Priority: Must. Requirement: FR1. Tests: UAT-01 to UAT-05.

### US-07 Proactive delay notice

As a customer, I want to be told when my delivery date moves, so that I do not have to chase.

| # | Given | When | Then |
|---|---|---|---|
| 1 | Expected date moves by 2 or more days | The change is recorded | I get a message within 1 hour with old and new dates |
| 2 | I have opted out of messages | The date moves | No message is sent. The change shows in order lookup |
| 3 | The date moves twice in 24 hours | The second change is recorded | I get 1 message with the latest date |
| 4 | A made-to-order item with a lead time over 8 weeks | The order is placed | I get a milestone update at least every 14 days |

Priority: Must. Requirement: FR9. Tests: UAT-21 to UAT-24.

### US-12 Hand off to an agent

As a customer, I want to reach a person when self-service cannot help, so that I am not stuck.

| # | Given | When | Then |
|---|---|---|---|
| 1 | I choose talk to an agent | During business hours | A case is created with my order and the last 5 interactions |
| 2 | I choose talk to an agent | Outside business hours | I am told the next available time and a case is created |
| 3 | A case is created | The agent opens it | They do not need to ask for my order number |

Priority: Must. Requirement: FR14. Tests: UAT-31 to UAT-33.

## 4. Criteria quality checklist

- [x] Each criterion has 1 trigger and 1 observable result
- [x] Negative and failure paths are covered, not only the happy path
- [x] Numbers replace adjectives: within 1 hour, not promptly
- [x] No solution design: no table names, no endpoints
- [x] Each story traces to a requirement and a test

## 5. Splitting patterns

| Pattern | Example |
|---|---|
| By workflow step | Look up, then track, then notify |
| By business rule | Standard orders first, made-to-order second |
| By data variation | Single shipment first, split shipments second |
| By channel | Web first, WhatsApp second |
| Happy path first | Success case first, failure handling next |

## 6. Trace

| Story | Requirement | Rule | Tests | Status |
|---|---|---|---|---|
| US-01 | FR1 | BR1, BR2 | UAT-01 to 05 | Ready |
| US-07 | FR9 | BR6 | UAT-21 to 24 | Ready |
| US-12 | FR14 | BR9 | UAT-31 to 33 | Ready |
