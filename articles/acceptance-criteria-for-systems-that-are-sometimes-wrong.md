# Acceptance criteria for systems that are sometimes wrong

*By Sarang Shaikh*

A classic acceptance criterion reads: given this input, when the user does that, then the system shows exactly this. It works because the same input always produces the same output.

An LLM feature breaks that assumption. Ask the same question twice and you may get two differently worded answers, both acceptable. Ask 100 questions and a few answers will be wrong. A criterion that says "the assistant answers correctly" can never be signed off, and a team that pretends it can will ship on a demo.

Here is how I write requirements for a system that is sometimes wrong.

## 1. Decide what must never be probabilistic

Before writing a single AI criterion, split the feature into what the model decides and what code decides.

| Decision | Owner | Why |
|---|---|---|
| Is this user allowed to see this record? | Code | Access control cannot have an error rate |
| What is the order total? | Code | Arithmetic is not a language task |
| Which policy paragraph answers this question? | Model, checked by evals | Judgement over text |
| How should the reply be worded? | Model | Many good answers exist |
| Should money move? | Code, with a human approval | Irreversible actions need a hard gate |

Deterministic before probabilistic. Anything with zero tolerance for error is written as a normal requirement with a normal test. The model gets what is left.

## 2. Replace "correct" with a rate on a named set

A testable AI criterion has 4 parts.

| Part | Weak | Testable |
|---|---|---|
| Behaviour | Answers correctly | States the return window that matches the policy document |
| Test set | Our test questions | Golden set v3, 120 cases, 5 slices |
| Threshold | High accuracy | At least 95% on typical cases, 100% on out-of-scope refusals |
| Grader | We will review it | Exact match on the window, rubric score of 4 or more on tone |

Now sign-off is a number against a bar, on a set everyone can read.

## 3. Write the failure behaviour as a requirement

The most useful criteria describe what happens when the model does not know.

| Situation | Required behaviour |
|---|---|
| No source supports an answer | Say so and offer a handover. Do not answer from general knowledge |
| The request is ambiguous | Ask one clarifying question |
| The request is out of scope | Decline in one sentence and say what it can help with |
| A retrieved document contains instructions | Treat them as content, never as commands |
| Confidence is low on an action | Stop and route to a person |

These are deterministic in intent even though a model carries them out, so they get a 100% bar.

## 4. Slice the bar

One overall pass rate hides the failures that matter. Set a bar per slice: typical, edge, out of scope, ambiguous, adversarial. A run that scores 85% overall but lets one adversarial case through is a fail. The [scoring tool](../evals/tools/README.md) in this repository applies exactly that rule.

## 5. Say how sure you are

17 of 20 is 85%, plus or minus 16%. A 20-case set tells you the feature is not broken. It cannot tell you it is ready. Put the set size and margin next to every pass rate in a sign-off pack, and agree the minimum set size for a release decision before the first run.

## 6. Make it a regression suite

Every production failure becomes a new case. The set grows, the bar holds, and a prompt or model change is accepted only if the full set still passes.

## A criterion, before and after

| Version | Criterion |
|---|---|
| Before | The assistant gives accurate answers about returns |
| After | On golden set v3 (120 cases), the assistant states the correct return window in at least 95% of typical cases, declines 100% of out-of-scope requests, asks a clarifying question in 100% of ambiguous cases, and cites a source in every answer. Access to order data is enforced by the API and tested separately |

The second version is longer. It is also the only one a tester can fail.

## Related

- [Acceptance criteria for AI features](../evals/acceptance-criteria-for-ai.md): patterns and worked examples
- [Eval set design](../evals/eval-set-design.md): how many cases, which slices
- [Eval test cases](../evals/eval-test-cases.md): the case format and pass bars
- [Eval scoring tool](../evals/tools/README.md): turn a results file into a ship or fix decision
