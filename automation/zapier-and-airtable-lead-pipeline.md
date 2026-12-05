# Blueprint: lead pipeline on Airtable and Zapier

> Airtable is the system of record. Zapier moves leads in, routes them and chases them. Built for a small sales team with no developer.

## 1. Airtable base

| Table | Purpose | Key fields |
|---|---|---|
| Leads | 1 row per inquiry | Name, Phone, Email, Source, Stage, Owner, Created, Last contact, Next action date |
| Companies | 1 row per company | Name, Category, City, Website |
| Interactions | 1 row per touch | Lead, Channel, Direction, Summary, Timestamp |
| Owners | Sales team | Name, Email, Active, Open leads (rollup) |

### Stage field

| Stage | Definition | Exit event |
|---|---|---|
| New | Inquiry received, no reply yet | First reply sent |
| Cold | Replied, need not confirmed | Need confirmed |
| Warm | Need confirmed, engaging | Quote or proposal sent |
| Proposal | Offer sent | Accepted or declined |
| Won | Sale agreed | Terminal stage |
| Lost | Declined or silent 30 days | Terminal stage. Can be reopened |

### Views

| View | Filter | Used by |
|---|---|---|
| My leads today | Owner = me, Next action date is today or earlier | Sales |
| Unanswered | Stage = New, Created over 1 hour ago | Team lead |
| Stale warm | Stage = Warm, Last contact over 5 days ago | Team lead |
| Funnel this month | Grouped by Stage | Owner |

## 2. Zaps

| # | Trigger | Actions | Purpose |
|---|---|---|---|
| 1 | Website form submitted | Find or create Company, create Lead, assign Owner round-robin, notify owner in Slack | Capture |
| 2 | New WhatsApp inquiry (via provider webhook) | Find Lead by phone, else create. Add Interaction | Capture |
| 3 | Lead in New for 60 minutes | Notify team lead | Speed to first reply |
| 4 | Stage changes to Warm | Create follow-up task in 2 days | Cadence |
| 5 | Stage changes to Won | Create customer in accounting tool, send welcome email | Handover |
| 6 | Every Monday 8 am | Email funnel summary from the Funnel view | Reporting |

## 3. Rules

| ID | Rule |
|---|---|
| BR1 | A phone number or email identifies a lead. Duplicates are merged, not created |
| BR2 | Every lead has exactly 1 owner |
| BR3 | A New lead gets a first reply within 60 minutes in business hours |
| BR4 | A Warm lead is contacted at least every 5 days |
| BR5 | A lead with no reply for 30 days moves to Lost with reason silent |

## 4. Metrics, all from the base

| Metric | Formula | Target |
|---|---|---|
| Time to first reply | First outbound Interaction minus Created | Under 60 min |
| New to Warm rate | Warm / New | 40% |
| Warm to Won rate | Won / Warm | 25% |
| End-to-end conversion | Won / New | 10% |
| Leads per owner | Open leads rollup | Under 40 |

Targets are illustrative. 40% x 25% = 10%.

## 5. Failure handling

| Failure | Detection | Response |
|---|---|---|
| Zap errors | Zapier task history alert | Email to admin, auto-replay once |
| Duplicate lead | Find step returns a match | Update, do not create |
| Owner inactive | Active = false | Skip in round-robin |
| Form spam | Honeypot field filled | Filter step stops the Zap |

## 6. When this stops being enough

| Signal | Next step |
|---|---|
| Over 50,000 records | Move data to Postgres, keep Airtable as a view or retire it |
| Branching logic in most Zaps | Move orchestration to n8n |
| Need for AI replies on WhatsApp | See the [WhatsApp order status blueprint](n8n-whatsapp-order-status.md) for the pattern |
