# Vendor Evaluation Scorecard

> Score vendors against your architecture and commercials, not their demo. Worked example: self-service ordering platform for a multi-site retailer (illustrative, vendors anonymised).

## 1. Hard constraints

A vendor that fails any constraint is out, whatever its score.

| # | Constraint | Vendor A | Vendor B | Vendor C | Vendor D |
|---|---|---|---|---|---|
| 1 | Integrates through our middleware, not directly to the ERP | Pass | Pass | Fail | Pass |
| 2 | ERP stays the system of record for products and prices | Pass | Pass | Pass | Pass |
| 3 | Supports our existing loyalty scheme | Pass | Fail | Pass | Pass |
| 4 | Documented open API | Pass | Pass | Pass | Fail |
| All | **Result** | **In** | **Out** | **Out** | **Out** |

## 2. Weighted criteria

Score 1 to 5. Weighted score = score x weight.

| Criterion | Weight | Vendor A | Weighted | Notes |
|---|---|---|---|---|
| Functional fit | 25% | 4 | 1.00 | Kiosk, web and app ordering |
| API quality and coverage | 20% | 5 | 1.00 | OpenAPI specs published |
| Integration effort | 15% | 3 | 0.45 | Middleware changes needed |
| Total cost over 3 years | 20% | 3 | 0.60 | Per-site licence is the main driver |
| Vendor stability and support | 10% | 4 | 0.40 | Regional support hours |
| Security and compliance | 10% | 4 | 0.40 | Certification evidence supplied |
| **Total** | **100%** | 3.8 average | **3.85** | Proceed, subject to section 3 |

## 3. Commercial traps to check

| Trap | Question to ask | Why |
|---|---|---|
| Undefined licence unit | What exactly is 1 access point? | A loose definition can double the licence count |
| Recurring vs one-off | What recurs per site per month? | Recurring cost outweighs build cost by year 2 |
| Hours cut from testing | Where did the reduced estimate come from? | Cheaper quotes often remove test effort |
| Missing capability | Which requirements are not in the estimate? | Silence is not inclusion |
| Exit cost | What do we own if we leave? | Keys, images, data export, source access |

## 4. Estimate review

| Area | In vendor estimate | Hours | Comment |
|---|---|---|---|
| Product and price sync | Yes | 80 | - |
| Order submission | Yes | 120 | - |
| Payment | Yes | 60 | - |
| Customer identification | No | 0 | Gap. Required for loyalty |
| Loyalty earn and burn | No | 0 | Gap |
| Testing | Yes | 40 | Reduced from 100 in v1. Challenge |
| **Total** | 4 of 6 areas | **300** | 2 capability gaps |

Figures are a worked example.

## 5. Exit readiness

Ask this of the incumbent and of the new vendor. Worked example below.

| Artefact | Who holds it | Risk if withheld |
|---|---|---|
| Source code | Incumbent vendor repository | Cannot change the product |
| Signing keys and certificates | Incumbent vendor | Cannot release app updates |
| Container images and package registries | Incumbent vendor cloud account | Cannot rebuild |
| Infrastructure definitions | Shared: client owns the accounts, vendor holds the templates | Cannot redeploy |
| Hardcoded addresses and secrets | Embedded in 4 infrastructure stacks | Breaks on migration |
| Operational knowledge | 1 named engineer at the vendor | Single person dependency |

Keep an ownership map with a confidence rating per artefact and update it weekly during a transition.

## 6. Recommendation format

1. Vendor A meets all 4 constraints and scores 3.85 of 5.
2. 2 capability gaps must be priced before signature: customer identification and loyalty.
3. Licence unit to be defined in writing. Estimated exposure: up to 2x licence count.
4. Decision needed from the sponsor by [date].
