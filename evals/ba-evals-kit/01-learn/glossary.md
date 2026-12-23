# Glossary

Sixteen terms cover most eval conversations with engineers.

| Term | Plain meaning |
| --- | --- |
| Eval | A test for an AI system: an input plus a way to grade the output |
| Task | One test case: a defined input plus success criteria |
| Trial | One attempt at a task. You run several because outputs vary |
| Trace (transcript) | The full record of one run: question, documents retrieved, tool calls, final answer |
| Outcome | What actually happened at the end. "Refund exists in the system", not "the bot said it refunded" |
| Grader (evaluator) | The logic that marks an output pass or fail |
| Eval suite | A set of tasks with a shared goal |
| Harness | The tooling that runs tasks, records traces, grades and totals the results |
| Dataset | The stored list of test inputs, often with expected answers |
| Reference answer (ground truth) | The known correct answer a grader compares against |
| Experiment | One run of a dataset against one version of the system |
| LLM-as-a-judge | A second model that marks outputs using a rubric you wrote |
| Error analysis | Reading traces, noting what went wrong, grouping the notes into categories |
| Failure mode | A named, recurring type of failure, for example "answers from outdated policy" |
| Offline eval | Run against a fixed dataset before release |
| Online eval | Scoring live production traffic after release |

## Terms people mix up

| Pair | Difference |
| --- | --- |
| Eval vs guardrail | An eval measures. A guardrail blocks a bad output live |
| Capability vs regression eval | "Can it do this yet?" (starts low) vs "does it still do this?" (stays near 100%) |
| Trace vs outcome | What the bot said and did vs the end state of the world |
| pass@k vs pass^k | At least one success in k attempts vs all k attempts succeed |
| Retriever vs generator | The part that fetches documents vs the part that writes the answer |

## RAG metrics

| Metric | Question it answers | Part diagnosed |
| --- | --- | --- |
| Context precision | Of the chunks fetched, how many were relevant? | Retriever |
| Context recall | Did it fetch everything needed to answer? | Retriever |
| Faithfulness | Is every claim supported by the fetched chunks? | Generator |
| Answer relevancy | Does the answer address the question asked? | Generator |
