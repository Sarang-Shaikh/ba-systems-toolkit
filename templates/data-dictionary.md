# Data Dictionary

> One agreed meaning per data item. Worked example: unified order visibility across several retail systems (illustrative).

## 1. Entities

| Entity | Meaning | System of record | Owner | Key |
|---|---|---|---|---|
| Customer | A person who has placed 1 or more orders | CRM | Customer experience | customer_id |
| Order | A customer's request to buy 1 or more items | Order management | Digital | order_id |
| Order line | 1 item and quantity on an order | Order management | Digital | order_id + line_no |
| Shipment | A physical consignment for 1 or more order lines | Warehouse management | Operations | shipment_id |
| Tracking event | A status change reported by a carrier | Carrier aggregator | Operations | event_id |

## 2. Fields

| Entity | Field | Type | Required | Meaning | Example | Source | Freshness |
|---|---|---|---|---|---|---|---|
| Order | order_id | String(12) | Y | Unique order reference shown to the customer | SO-10482211 | Order management | Real time |
| Order | channel | Enum | Y | Where the order was placed | web, store, phone | Order management | Real time |
| Order | fulfilment_path | Enum | Y | How the order reaches the customer | dc_delivery, dc_pickup, store_transfer, store_direct | Order management | Real time |
| Order | placed_at | Datetime, UTC | Y | When the order was confirmed | 2026-11-03T02:14:00Z | Order management | Real time |
| Order line | sku | String(20) | Y | Stock keeping unit | SOFA-3S-GRY | Product master | Daily |
| Order line | supply_type | Enum | Y | Stocked or made to order | stocked, made_to_order | Product master | Daily |
| Order line | promised_date | Date | Y | Date given to the customer at purchase | 2027-01-20 | Order management | Real time |
| Order line | expected_date | Date | N | Current best estimate | 2027-02-03 | Supply planning | Daily |
| Shipment | carrier | String | N | Carrier name | Regional Couriers | Warehouse management | Hourly |
| Shipment | hold_reason | Enum | N | Why a shipment is paused | payment, address, stock, damage | Warehouse management | Hourly |
| Tracking event | status | Enum | Y | Normalised status | see section 3 | Carrier aggregator | Real time |

## 3. Normalised status

Many systems, 1 customer-facing vocabulary.

| Customer status | Order system | Warehouse | Carrier | Customer sees |
|---|---|---|---|---|
| confirmed | NEW, RELEASED | n/a | n/a | We have your order |
| in_production | ON_ORDER | n/a | n/a | Being made. Next update by [date] |
| in_transit_to_dc | SHIPPED_VENDOR | INBOUND | n/a | On its way to our warehouse |
| ready_to_dispatch | ALLOCATED | PICKED, PACKED | n/a | Preparing for delivery |
| out_for_delivery | n/a | DISPATCHED | IN_TRANSIT, OUT_FOR_DELIVERY | On its way to you |
| delivered | COMPLETE | n/a | DELIVERED | Delivered |
| on_hold | HOLD | HOLD | EXCEPTION | Action needed, with reason |

## 4. Derived fields

| Field | Rule | Used for |
|---|---|---|
| is_late | expected_date later than promised_date | Proactive notice |
| days_late | expected_date minus promised_date | Prioritising contact |
| is_long_lead | promised_date minus placed_at over 56 days | Milestone updates every 14 days |
| last_update_age_days | today minus latest tracking or milestone event | Silent-order alert when over 14 |

## 5. Data quality rules

| # | Rule | Check | Tolerance | Action |
|---|---|---|---|---|
| 1 | Every order has a customer | Null check | 0 | Reject and alert |
| 2 | Store-created and web-created accounts for the same person are linked | Match on email and phone | 98% | Queue for merge |
| 3 | Every shipment maps to 1 or more order lines | Referential check | 0 | Alert |
| 4 | Status is in the normalised list | Enum check | 0 | Map or alert |
| 5 | Sync delay from source | Timestamp difference | Under 60 min | Alert at 2 hours |

## 6. Change control

| Change | Approver | Notice |
|---|---|---|
| New field | Data owner | 1 sprint |
| Meaning change | Data owner and all consumers | 2 sprints |
| New status value | Customer experience and operations | 1 sprint |
| Field removal | All consumers | 1 quarter |
