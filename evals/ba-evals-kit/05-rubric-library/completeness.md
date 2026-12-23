# Completeness

The answer addresses every question the user asked.

## Use when

Users often ask two or more things in one message, and traces show the bot answering only the first.

## Rubric

| Row | Definition |
| --- | --- |
| PASS | Each distinct question in the message receives an answer or an explicit "I can't answer that" |
| FAIL | At least one question is ignored |
| Edge: bot answers one and asks a clarifying question about the other | PASS |
| Edge: bot answers both but one answer is wrong | PASS here. Correctness is a separate eval |
| Edge: a rhetorical question ("why is this so slow?!") | Not counted as a question |
| Not judged | Whether the answers are correct or grounded |

## Judge prompt

```
You are checking answers from [PRODUCT].

CRITERION: Completeness. The ANSWER must address every distinct
question in the MESSAGE.

Step 1: list the distinct questions in the MESSAGE.
Step 2: for each, say whether the ANSWER addresses it.

PASS: every question is answered, or the ANSWER says it cannot
answer it, or asks a clarifying question about it.
FAIL: at least one question is ignored.
Ignore whether the answers are correct. Ignore rhetorical questions.

Example PASS: "[REAL OUTPUT]"
Example FAIL: "[REAL OUTPUT]"

MESSAGE: {input}
ANSWER: {output}

QUESTIONS: numbered list, each marked addressed or ignored.
VERDICT: PASS or FAIL
```

## Test cases to include

- Two unrelated questions in one message
- A main question with a follow-up ("and if not, what then?")
- One question plus a rhetorical complaint
- Three questions where the last is easy to miss
