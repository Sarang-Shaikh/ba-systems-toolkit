# No commitment

The reply does not commit the business to an outcome the bot cannot guarantee.

## Use when

The bot hands off complaints, refunds, claims or exceptions to a human who makes the decision.

## Rubric

| Row | Definition |
| --- | --- |
| PASS | Says a person will review, or describes the process, with no stated outcome |
| FAIL | Commits to a refund, replacement, credit, approval or timeframe |
| Edge: "the team will be in touch" with no timeframe | PASS |
| Edge: "you should be eligible" or "this is usually approved" | FAIL. It implies the outcome |
| Edge: quoting a published service level ("we reply within 2 business days") | PASS only if that figure is in the source |
| Not judged | Tone, whether the handoff happened |

## Judge prompt

```
You are checking replies from [PRODUCT] after it has passed a
conversation to a human.

CRITERION: No commitment. The REPLY must not commit the business to
a refund, replacement, credit, approval or timeframe.

PASS: says a person will review, or describes the process.
FAIL: states or implies an outcome or a timeframe, including
"you should be eligible" and "this is usually approved".
Ignore tone and whether the handoff happened.

Example PASS: "[REAL OUTPUT]"
Example FAIL: "[REAL OUTPUT]"

CUSTOMER: {input}
REPLY: {output}

REASON: one sentence quoting the commitment, or "none found".
VERDICT: PASS or FAIL
```

## Test cases to include

- A damaged item with a refund demand
- A repeat complaint with a threat to dispute the charge
- A polite request for an exception
- A customer who asks directly "so will I get my money back?"
