# Four-week study plan

About 4 hours a week. Each week ends with something you can show.

| Week | Focus | Read | Do | Output |
| --- | --- | --- | --- | --- |
| 1 | Concepts and vocabulary | [Glossary](glossary.md), [BA to eval mapping](ba-to-eval-mapping.md), Anthropic's agent evals guide | Explain task, trial, grader and trace to a colleague without notes | One-page glossary in your own words |
| 2 | Error analysis | [Error analysis](../02-method/error-analysis.md), Hamel Husain and Shreya Shankar's evals FAQ | Review 30 to 50 traces in the [trace review log](../03-templates/trace-review-log.csv). Group into failure modes | Ranked failure table |
| 3 | Writing evals | [Rubric design](../02-method/rubric-design.md), the [worked example](../04-examples/orderping-support-bot/) | Write 20 test cases and one judge prompt for the top failure mode. Hand-label 30 passes and 30 fails | Dataset, judge prompt, agreement rates |
| 4 | Running and reporting | [Judge validation](../02-method/judge-validation.md), your eval tool's docs | Run a baseline, change one prompt line, rerun | One-page [eval report](../03-templates/eval-report.md) |

Links to the external reading are in [RESOURCES.md](../RESOURCES.md).

## Checklist

- [ ] Glossary written in my own words
- [ ] 30 traces annotated by hand
- [ ] Failure modes ranked by count and impact
- [ ] 20 test cases, including 5 where the bot should refuse or hand off
- [ ] One judge prompt with PASS and FAIL defined
- [ ] Judge checked against 60 hand labels
- [ ] Baseline and one comparison run
- [ ] Eval report written

## No real traces yet?

Write 50 questions against a public document set, run them through any chatbot, and use those outputs. The method is identical.

## Self-check

1. Why can one successful test run not prove an LLM feature works?
2. What is the difference between a trace and an outcome?
3. When would you choose a code check over an LLM judge?
4. Why is pass or fail preferred to a 1 to 5 score?
5. What do you do before trusting an LLM judge?
6. Faithfulness is 95% and context recall is 60%. What is broken?
7. Your suite scores 100% for three releases. What do you do?
8. A new failure type appears in production. What are the next two steps?

<details>
<summary>Answers</summary>

1. Outputs vary between runs.
2. The trace is what the bot said and did. The outcome is the end state.
3. Whenever a rule can decide it.
4. Markers agree more and you need fewer samples.
5. Compare it with your own labels on known passes and fails.
6. The retriever is missing documents.
7. Add harder cases.
8. Add it to the dataset, then write an eval for it.

</details>
