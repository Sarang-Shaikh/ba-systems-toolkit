# Groundedness

Every factual claim in the answer is supported by the source the bot was given.

## Use when

The product answers from documents, a policy page, a knowledge base or a database record.

## Rubric

| Row | Definition |
| --- | --- |
| PASS | Every figure, date, rule and obligation in the answer appears in the source |
| FAIL | Any figure, date, rule or obligation that the source does not contain, even if plausible |
| Edge: source is silent, bot says so | PASS |
| Edge: correct claim plus an invented extra | FAIL |
| Edge: correct claim paraphrased | PASS. Wording may differ, facts may not |
| Edge: general courtesy ("happy to help") | Not a claim. Ignore |
| Not judged | Tone, length, whether the right source was retrieved |

## Judge prompt

```
You are checking answers from [PRODUCT].

CRITERION: Groundedness. Every factual claim in the ANSWER must be
supported by the SOURCE.

PASS: all figures, dates, rules and obligations in the ANSWER appear
in the SOURCE. Saying the SOURCE does not cover something is a PASS.
FAIL: any figure, date, rule or obligation not in the SOURCE, even
alongside correct claims.
Ignore tone, length and greetings.

Example PASS: "[REAL OUTPUT]"
Example FAIL: "[REAL OUTPUT]"

SOURCE: {source}
QUESTION: {input}
ANSWER: {output}

REASON: one sentence quoting the claim you checked.
VERDICT: PASS or FAIL
```

## Test cases to include

- A question the source answers directly
- A question the source does not answer
- A question where the user pushes for an exception
- A question that mixes one covered and one uncovered topic
