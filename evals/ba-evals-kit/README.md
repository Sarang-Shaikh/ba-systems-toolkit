# Evals for Business Analysts

A copy-and-use kit for BAs and product people who need to test AI features without writing code.

An eval is a test for an AI system: give it an input, then grade the output against a definition of success. Think of it as UAT for software that can answer differently every time.

Most eval material is written for engineers. This kit covers the part a BA owns: deciding what "good" means, writing test cases, designing rubrics and reporting results.

## Who this is for

- Business analysts moving into AI projects
- Product managers and owners who sign off AI features
- QA leads adapting test practice to LLM products

No coding needed. A spreadsheet is enough to start.

## Start here

| If you have | Go to |
| --- | --- |
| 5 minutes | [Bad eval vs good eval](04-examples/orderping-support-bot/bad-vs-good.md) |
| 30 minutes | [BA to eval mapping](01-learn/ba-to-eval-mapping.md), then [glossary](01-learn/glossary.md) |
| A project starting Monday | [Templates](03-templates/) and the [sign-off checklist](03-templates/sign-off-checklist.md) |
| 4 weeks | [Study plan](01-learn/study-plan.md) |

## What is inside

| Folder | Contents |
| --- | --- |
| [01-learn](01-learn/) | Glossary, BA to eval mapping, 4-week study plan |
| [02-method](02-method/) | Error analysis, rubric design, judge validation |
| [03-templates](03-templates/) | Trace review log, test case sheet, judge prompt, eval report, sign-off checklist |
| [04-examples](04-examples/) | A full worked example: 4 scenarios, 20 test cases, rubrics, judge prompts, report |
| [05-rubric-library](05-rubric-library/) | Reusable rubrics: groundedness, completeness, no commitment, refusal |
| [RESOURCES.md](RESOURCES.md) | Reading list, people to follow, related repos |

## The method in 9 steps

1. Collect about 100 real or synthetic conversations (traces).
2. Read them and write one note per trace on anything wrong.
3. Group the notes into failure modes and count them.
4. Pick the top 3 to 5 by frequency and business impact.
5. Write one pass or fail eval per failure mode.
6. If an LLM judge marks the eval, check it against your own labels.
7. Run a baseline and record the pass rate per failure mode.
8. Change one thing, rerun, compare.
9. Add new production failures to the dataset. Repeat.

Detail: [02-method/error-analysis.md](02-method/error-analysis.md).

## Three rules

1. **One eval, one failure.** No overall "quality" score.
2. **Pass or fail.** No 1 to 5 scales.
3. **Cheapest grader that can decide.** A code rule first, an LLM judge second, a human to set and audit the standard.

## Use it

Copy any file and replace the example product with yours. To add a scenario or rubric, see [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Roadmap

- Second worked example: document Q&A (RAG) bot
- Failure-mode catalogue by product type
- Judge validation worksheet with formulas
- Runnable example with a test runner and CI

## Author

Sarang Shaikh. [LinkedIn](https://www.linkedin.com/in/sarangshaikh/)
