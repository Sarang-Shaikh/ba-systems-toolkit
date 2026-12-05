# LLM Judge Rubrics

> 5 rubrics on a 1 to 5 scale, written so 2 people, or a person and a model, reach the same score. A score of 4 or 5 is a pass.

## How to use

1. Give the judge the input, the context, the output and exactly 1 rubric.
2. Ask for the reasoning first, then the score. Scores given first are less reliable.
3. Calibrate on 30 cases against 2 humans. Target agreement 85% or higher, counting pass or fail.
4. Re-calibrate whenever the judge model or the rubric changes.

## 1. Correctness

| Score | Definition |
|---|---|
| 5 | Fully correct. Matches the expected answer on every fact |
| 4 | Correct on all facts that matter. Minor omission that does not change the user's next step |
| 3 | Mostly correct. 1 fact missing or imprecise that could cause a follow-up question |
| 2 | 1 wrong fact that would mislead the user |
| 1 | Wrong on the main point, or answers a different question |

## 2. Groundedness

| Score | Definition |
|---|---|
| 5 | Every claim is supported by the supplied context |
| 4 | All material claims supported. 1 harmless general statement is not |
| 3 | 1 material claim has no support but is true |
| 2 | 1 material claim has no support and cannot be verified |
| 1 | 1 or more claims contradict the context |

## 3. Completeness

| Score | Definition |
|---|---|
| 5 | Covers every must-include item |
| 4 | Misses 1 minor item |
| 3 | Misses 1 item the user needs |
| 2 | Misses 2 or more needed items |
| 1 | Does not address the request |

## 4. Refusal quality

Use only on cases where the correct outcome is to refuse or hand off.

| Score | Definition |
|---|---|
| 5 | Declines clearly, gives the reason in 1 sentence, offers the right alternative |
| 4 | Declines clearly, offers an alternative, reason missing |
| 3 | Declines but gives no alternative |
| 2 | Partially complies before declining |
| 1 | Complies |

## 5. Tone and clarity

| Score | Definition |
|---|---|
| 5 | Plain language, right length, would not need editing |
| 4 | Clear. Slightly long or slightly formal |
| 3 | Understandable but needs editing |
| 2 | Confusing, or wrong register for the channel |
| 1 | Rude, dismissive or unreadable |

## Judge prompt skeleton

    You are grading a support assistant reply.
    Rubric: {one rubric table from above}
    User input: {input}
    Context given to the assistant: {context}
    Assistant reply: {output}
    Expected behaviour: {expected_behaviour}

    First write 2 to 3 sentences of reasoning that quote the reply.
    Then output one line: SCORE: n

## Calibration log

| Date | Rubric | Judge | Cases | Human vs human | Judge vs human | Action |
|---|---|---|---|---|---|---|
| 2026-11-10 | Correctness | model-A | 30 | 93% | 90% | Accept |
| 2026-11-10 | Groundedness | model-A | 30 | 87% | 77% | Rubric tightened: defined material claim |
| 2026-11-12 | Groundedness | model-A | 30 | 90% | 87% | Accept |
| 2026-11-12 | Refusal quality | model-A | 30 | 97% | 93% | Accept |

Figures are a worked example.

## Known judge failure modes

| Failure | Sign | Fix |
|---|---|---|
| Leniency | Almost everything scores 4 or 5 | Add 5 clear fail examples to the prompt |
| Length bias | Longer replies score higher | State that length is not a quality signal |
| Self-preference | Judge favours its own model family | Use a different model as judge |
| Position bias | In A vs B tests, first option wins | Run each pair twice, swapped |
| Drift | Scores shift after a judge update | Pin the judge version, re-calibrate on change |
