# WhatsApp Business Platform: Requirements Guide

> What a BA or PM has to specify before a WhatsApp product is built. Platform rules change, so confirm limits and pricing against Meta's current documentation before sign-off.

## 1. Platform rules that shape requirements

| Rule | What it means | Requirement it creates |
|---|---|---|
| Opt-in | A business needs the user's consent before messaging them | Capture and store consent with source, date and wording |
| Customer service window | Free-form replies are allowed for 24 hours after the user's last message | Track last inbound time per conversation |
| Templates | Outside the window, only pre-approved templates can be sent | Template library, approval lead time, variables |
| Template categories | Marketing, utility, authentication | Categorise correctly. Category drives cost and review |
| Quality rating and limits | Poor feedback lowers quality and can cap volume | Monitor blocks and reports. Throttle campaigns |
| Opt-out | Users must be able to stop messages | STOP handling and suppression list |

## 2. Message types

| Type | Use | Design note |
|---|---|---|
| Text | Answers, confirmations | Keep under 3 short lines |
| Template with variables | Order updates, reminders | 1 purpose per template |
| Reply buttons | 2 to 3 choices | Use for yes or no and quick paths |
| List message | Up to about 10 choices | Use for menus and time slots |
| Media | Receipts, images, documents | State size and format limits |
| Flows | Multi-field forms inside the chat | Use for bookings and onboarding |

## 3. Integration checklist

| # | Item | Decision |
|---|---|---|
| 1 | Cloud API direct, or through a business solution provider | Direct for control, provider for speed |
| 2 | Business verification and display name | Start early. It has lead time |
| 3 | Phone number | Dedicated number. Not one in personal use |
| 4 | Webhook endpoint | Inbound messages and status events: sent, delivered, read, failed |
| 5 | Signature verification on webhooks | Mandatory |
| 6 | Idempotency | Webhooks can repeat. Deduplicate on message id |
| 7 | Retry and queue | Queue outbound sends. Back off on rate limits |
| 8 | Template management | Who drafts, who submits, who approves internally |
| 9 | Human hand-off | Shared inbox or helpdesk integration |
| 10 | Data retention | Message content, media, consent records |

## 4. Event to message mapping

Worked example: post-purchase updates for an online store.

| Event | Source | Template | Category | Variables | Window needed |
|---|---|---|---|---|---|
| Order confirmed | Store platform | order_confirmed | Utility | name, order no, total | No |
| Shipped | Shipping platform | order_shipped | Utility | order no, carrier, tracking link | No |
| Out for delivery | Carrier event | out_for_delivery | Utility | order no, time window | No |
| Delivery delayed | Carrier event | delivery_delayed | Utility | order no, new date | No |
| Customer asks where is my order | Inbound message | Free-form reply | Service | Live status | Yes, inside 24 h |
| Return requested | Inbound message | Free-form, then return_label | Utility | label link | Yes, then no |
| Review request | 7 days after delivery | review_request | Marketing | name, product | No. Needs marketing opt-in |

## 5. Conversation requirements

| ID | Requirement |
|---|---|
| WA-1 | The first message after opt-in states who is messaging and how to stop |
| WA-2 | Every automated flow offers a path to a person within 2 steps |
| WA-3 | The bot never asks for card numbers or passwords in chat |
| WA-4 | If the service window is closed, the system uses an approved template or does not send |
| WA-5 | Failed sends are retried 3 times, then logged and surfaced |
| WA-6 | A user who sends STOP is suppressed within 1 minute across all campaigns |
| WA-7 | AI-generated replies use only data from the order or case record |
| WA-8 | Codes and vouchers are re-sendable on request, so they are not lost in chat history |

## 6. Metrics

| Metric | Formula | Target |
|---|---|---|
| Delivery rate | Delivered / Sent | 97%+ |
| Read rate | Read / Delivered | 80%+ for utility |
| Containment rate | Conversations closed without an agent / All conversations | 60%+ |
| Re-contact rate | Users who ask again within 48 h / Resolved | Under 10% |
| Opt-out rate | Opt-outs / Recipients per campaign | Under 1% |
| Block rate | Blocks / Recipients | Under 0.5% |
| Cost per resolved conversation | Messaging plus AI cost / Resolved | Below agent cost per contact |

Targets are starting points. Set your own from a 2-week baseline.

## 7. Risks

| Risk | Control |
|---|---|
| Number banned for policy breach | Official API only. No unofficial clients. Opt-in evidence |
| Template rejected before launch | Submit 2 weeks early with a fallback wording |
| Quality rating drops | Frequency caps, relevance rules, easy opt-out |
| Cost spike from marketing sends | Budget cap per campaign and per day |
| Personal data in chat logs | Masking, retention limits, access control |
