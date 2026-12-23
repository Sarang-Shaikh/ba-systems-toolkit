# Evals for Business Analysts

> An eval is an acceptance test for a system that does not give the same answer twice. This folder is the BA's working kit for AI and LLM features.

## Why a BA owns this

Classic requirements say: given X, the system returns Y. AI requirements say: given inputs like X, the system returns an acceptable Y at least N% of the time, and never returns Z. Someone has to define acceptable, N and Z. That is requirements work.

## Contents

| File | Use it to | Output |
|---|---|---|
| [Eval set design](eval-set-design.md) | Decide what goes in the test set and how big it is | A sampling plan |
| [Eval test cases](eval-test-cases.md) | Write cases a tester or a script can run | 20 worked cases |
| [Golden set sample](golden-set-sample.csv) | Start a dataset in the right shape | CSV with 15 rows |
| [LLM judge rubrics](llm-judge-rubrics.md) | Score open-ended answers consistently | 5 rubrics, 1 to 5 scale |
| [RAG eval](rag-eval.md) | Test retrieval and grounded answers separately | 8 metrics with pass bars |
| [Agent eval](agent-eval.md) | Test tool use and multi-step tasks | 7 metrics, trajectory checks |
| [Acceptance criteria for AI](acceptance-criteria-for-ai.md) | Write stories for probabilistic behaviour | 12 worked criteria |
| [Red team checklist](red-team-checklist.md) | Probe for prompt injection and unsafe output | 30 probes in 6 groups |
| [BA evals kit](ba-evals-kit/README.md) | Learn evals from scratch and copy a full worked example | Study plan, method, 5 templates, 20 cases, 4 pass or fail rubrics |

## The 6 eval types

| # | Type | Question it answers | Who runs it | When |
|---|---|---|---|---|
| 1 | Unit eval | Does one prompt or component behave? | Engineer | Every commit |
| 2 | Golden set regression | Did a change make anything worse? | CI pipeline | Every prompt, model or data change |
| 3 | Human review | Do experts agree the output is right? | SMEs | Before launch, then sampled weekly |
| 4 | LLM as judge | Can we score at volume? | Automated | Daily on a traffic sample |
| 5 | Red team | Can it be pushed off policy? | Security and BA | Before launch, then quarterly |
| 6 | Online eval | Is it working for real users? | Product | Continuous |

## Minimum viable eval, in 5 steps

1. Collect 100 real inputs. Not invented ones.
2. Have 2 SMEs write the expected answer for each. Resolve disagreements.
3. Pick 3 to 5 dimensions (correctness, groundedness, refusal, format, safety) and a pass bar for each.
4. Run the system, score every case, record the result with the version.
5. Re-run on every change. A drop of more than 2 points blocks release.

## Vocabulary

| Term | Plain meaning |
|---|---|
| Golden set | Fixed inputs with agreed correct outputs |
| Slice | A subset of the golden set, e.g. edge cases |
| Groundedness | Every claim in the answer can be traced to a supplied source |
| Hallucination | A claim with no support in the sources |
| Regression gate | A rule that blocks release when scores drop |
| Judge | A model or person that scores an output against a rubric |
| Trajectory | The sequence of steps and tool calls an agent took |
| Guardrail | A check that blocks or rewrites unsafe input or output |

## Related

- [Eval plan template](https://github.com/Sarang-Shaikh/ai-product-playbook/blob/main/templates/eval-plan.md) in ai-product-playbook
- [AI risk register](https://github.com/Sarang-Shaikh/ai-product-playbook/blob/main/templates/ai-risk-register.md)
