# :toolbox: BA and Systems Toolkit

[![Docs check](https://github.com/Sarang-Shaikh/ba-systems-toolkit/actions/workflows/docs-check.yml/badge.svg)](https://github.com/Sarang-Shaikh/ba-systems-toolkit/actions/workflows/docs-check.yml)
![Status](https://img.shields.io/badge/status-active-0F766E?style=flat-square)
![Resources](https://img.shields.io/badge/resources-24-2563EB?style=flat-square)
![Evals](https://img.shields.io/badge/evals-9%20files-7C3AED?style=flat-square)
![Worked examples](https://img.shields.io/badge/worked%20examples-every%20file-475569?style=flat-square)

A working library for Technical Business and Systems Analysts on platform, payments, loyalty, integration and AI delivery. 24 resources in 4 folders. Every file is filled with a worked example, so you can see what good looks like before you replace it with your own.

## Start here

| I need to | Open |
|---|---|
| Write requirements for an AI feature | [Acceptance criteria for AI](evals/acceptance-criteria-for-ai.md) |
| Learn evals from scratch | [BA evals kit](evals/ba-evals-kit/README.md) |
| Build a test set for an LLM | [Eval set design](evals/eval-set-design.md), then [Eval test cases](evals/eval-test-cases.md) |
| Specify a WhatsApp product | [WhatsApp Business Platform requirements](guides/whatsapp-business-platform-requirements.md) |
| Choose between Zapier, n8n and Airtable | [Tool selection](automation/tool-selection.md) |
| Settle a performance dispute | [Latency control matrix](templates/latency-control-matrix.md) |
| Compare vendors | [Vendor evaluation scorecard](templates/vendor-evaluation-scorecard.md) |
| Stop assumptions being built as rules | [Traceability conventions](templates/traceability-conventions.md) |

## :test_tube: evals/ (9)

| File | What it gives you |
|---|---|
| [README](evals/README.md) | The 6 eval types, a 5-step minimum viable eval, vocabulary |
| [Eval set design](evals/eval-set-design.md) | Sizing with margins of error, 6 slices, sourcing mix, labelling rules |
| [Eval test cases](evals/eval-test-cases.md) | 20 worked cases across 5 slices with pass and fail conditions |
| [Golden set sample](evals/golden-set-sample.csv) | 15-row CSV in a ready-to-extend schema |
| [LLM judge rubrics](evals/llm-judge-rubrics.md) | 5 rubrics on a 1 to 5 scale, judge prompt, calibration log |
| [RAG eval](evals/rag-eval.md) | 8 retrieval and generation metrics, diagnosis table |
| [Agent eval](evals/agent-eval.md) | 7 metrics, trajectory rules, write-back constraints, review gates |
| [Acceptance criteria for AI](evals/acceptance-criteria-for-ai.md) | Pattern, 12 worked criteria, definition of ready and done |
| [Red team checklist](evals/red-team-checklist.md) | 30 probes in 6 groups, including indirect prompt injection |
| [BA evals kit](evals/ba-evals-kit/README.md) | Starter kit for BAs new to evals: glossary, 4-week plan, method, templates, a 20-case worked example, bad vs good pairs, rubric library |

## :clipboard: templates/ (10)

| File | Solves |
|---|---|
| [Requirements spec](templates/requirements-spec.md) | Specs that mix what and how |
| [User stories and acceptance criteria](templates/user-stories-and-acceptance-criteria.md) | Stories nobody can test |
| [Process map and RACI](templates/process-map-and-raci.md) | Unclear ownership and hidden wait time |
| [Data dictionary](templates/data-dictionary.md) | 5 systems, 5 meanings of status |
| [API and data mapping](templates/api-data-mapping.md) | Integration surprises found in UAT |
| [Latency control matrix](templates/latency-control-matrix.md) | Arguments about why something is slow |
| [Vendor evaluation scorecard](templates/vendor-evaluation-scorecard.md) | Demos that hide commercial traps |
| [Traceability conventions](templates/traceability-conventions.md) | Inferences built as rules |
| [Workshop question log](templates/workshop-question-log.md) | The same question asked every month |
| [UAT pack](templates/uat-pack.md) | Sign-off without evidence |

## :zap: automation/ (4)

| File | What it gives you |
|---|---|
| [Tool selection](automation/tool-selection.md) | Zapier vs n8n vs Airtable vs Make, with a scoring sheet |
| [WhatsApp order status on n8n](automation/n8n-whatsapp-order-status.md) | Flow, 9 nodes, requirements, 8 test cases |
| [AI inbox triage on n8n](automation/n8n-ai-inbox-triage.md) | Human-in-the-loop email triage with guardrails and sizing |
| [Lead pipeline on Airtable and Zapier](automation/zapier-and-airtable-lead-pipeline.md) | Base design, 6 Zaps, rules and funnel metrics |

## :speech_balloon: guides/ (1)

| File | What it gives you |
|---|---|
| [WhatsApp Business Platform requirements](guides/whatsapp-business-platform-requirements.md) | Platform rules, integration checklist, event-to-template mapping, metrics |

## :computer: Code and articles

| Item | What it is |
|---|---|
| [Eval scoring tool](evals/tools/README.md) | Python script that scores an eval run against per-slice pass bars and returns ship or fix, with the margin of error. 5 unit tests, no dependencies |
| [Acceptance criteria for systems that are sometimes wrong](articles/acceptance-criteria-for-systems-that-are-sometimes-wrong.md) | Article: how to write requirements a tester can fail when the system is probabilistic |

[![Tests](https://github.com/Sarang-Shaikh/ba-systems-toolkit/actions/workflows/tests.yml/badge.svg)](https://github.com/Sarang-Shaikh/ba-systems-toolkit/actions/workflows/tests.yml)

## Ground rules

1. **Specs say what, not how.** Business rules, data and outcomes. Design belongs to the build team.
2. **Every requirement has an ID, an owner and an acceptance test.** If it cannot be tested, it is a wish.
3. **Separate what you control from what you do not.** Third-party APIs, partner SLAs and client decisions get their own column.
4. **Numbers over adjectives.** Under 2 s at p95, not fast. 99.9% monthly, not reliable.
5. **Confirmed, inferred or to be confirmed.** Tag every row. Never mix them silently.
6. **Deterministic before probabilistic.** Code for facts and arithmetic. Models for language.
7. **No eval, no launch.** A threshold, a never-list and a fallback for every AI story.

## Where these came from

| Resource | Origin |
|---|---|
| Requirements spec | A two-phase supplier decisioning spec for a UK trade platform |
| Latency control matrix | A search performance dispute where the slow layer was a third-party stock API |
| Data dictionary | A unified order-visibility programme across 6+ retail systems |
| Traceability and question log | AI co-worker delivery for a bank |
| Vendor evaluation scorecard | A vendor exit and platform procurement for a fuel and EV retailer |
| Process map and RACI | Banking integration onboarding at a fintech |
| WhatsApp and automation blueprints | My own WhatsApp products |

Write-ups are in [case-studies](https://github.com/Sarang-Shaikh/case-studies). Examples inside the files use illustrative data, not client data.

## Related

- [ai-product-playbook](https://github.com/Sarang-Shaikh/ai-product-playbook): PRD, eval plan, risk register and prioritisation for AI features

## Author

[Sarang Shaikh](https://github.com/Sarang-Shaikh), AI/ML Product Lead and Technical Business and Systems Analyst, Sydney.
