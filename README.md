# :toolbox: BA and Systems Toolkit

![Status](https://img.shields.io/badge/status-active-0F766E?style=flat-square)
![Templates](https://img.shields.io/badge/templates-4-2563EB?style=flat-square)
![Use](https://img.shields.io/badge/use-free%20to%20adapt-475569?style=flat-square)

Templates I use as a Technical Business and Systems Analyst on platform, payments, loyalty and integration work. Built for regulated, multi-party delivery where the spec has to survive contact with engineering.

## Contents

| File | Solves | Output |
|---|---|---|
| :clipboard: [Requirements spec](templates/requirements-spec.md) | Specs that mix what and how | A business-level spec engineers can design against |
| :electric_plug: [API and data mapping](templates/api-data-mapping.md) | Integration surprises found in UAT | Field-level mapping with error and retry rules |
| :stopwatch: [Latency control matrix](templates/latency-control-matrix.md) | Arguments about why something is slow | One view of where time goes and who controls it |
| :white_check_mark: [UAT pack](templates/uat-pack.md) | Sign-off without evidence | Traceable test scenarios with entry and exit criteria |

## Ground rules

1. **Specs say what, not how.** Business rules, data and outcomes. Design belongs to the build team.
2. **Every requirement has an ID, an owner and an acceptance test.** If it cannot be tested, it is a wish.
3. **Separate what you control from what you do not.** Third-party APIs, partner SLAs and client decisions get their own column.
4. **Numbers over adjectives.** Under 2 s at p95, not fast. 99.9% monthly, not reliable.
5. **Phase it.** Phase 1 ships value on existing data. Phase 2 adds the dependencies.

## Where these came from

| Template | Origin |
|---|---|
| Requirements spec | A two-phase supplier decisioning spec for a UK trade platform |
| Latency control matrix | A search performance dispute where the slow layer was a third-party stock API |
| API and data mapping | Payments and banking integrations, event-driven systems on Kafka and RabbitMQ |
| UAT pack | Enterprise banking and SaaS releases under SAFe |

Write-ups are in [case-studies](https://github.com/Sarang-Shaikh/case-studies).

## Related

- [ai-product-playbook](https://github.com/Sarang-Shaikh/ai-product-playbook): PRD, eval plan and risk register for AI features

## Author

[Sarang Shaikh](https://github.com/Sarang-Shaikh), AI/ML Product Lead and Technical Business and Systems Analyst, Sydney.
