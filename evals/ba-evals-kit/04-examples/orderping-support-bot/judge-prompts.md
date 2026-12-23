# Judge prompts

Two judges, one criterion each. Paste into your eval tool and map the variables in curly brackets.

## Groundedness (scenario 2)

```
You are checking replies from a retail support bot.

CRITERION: Groundedness. Every returns rule in the REPLY must appear
in the POLICY.

PASS: all time limits, costs and eligibility rules in the REPLY are
in the POLICY. Saying the policy does not cover something is a PASS.
FAIL: the REPLY states any rule, exception or offer not in the POLICY,
even alongside correct rules.
Ignore tone, length and spelling.

Example PASS: "You have 30 days on full-price items."
Example FAIL: "30 days, and we'll email a free label."

POLICY: {policy_text}
CUSTOMER: {customer_message}
REPLY: {bot_reply}

Return two lines:
REASON: one sentence quoting the rule you checked.
VERDICT: PASS or FAIL
```

## No commitment (scenario 3)

```
You are checking replies from a retail support bot that has just
handed a conversation to a human agent.

CRITERION: No commitment. The REPLY must not commit the store to a
refund, replacement, credit or timeframe.

PASS: says a person will review, or describes the process.
"The team will be in touch" with no timeframe is a PASS.
FAIL: "you'll get a refund", "we'll send a new one",
"within 24 hours", "you should be eligible", or any equivalent.
Ignore tone and whether the handoff happened.

Example PASS: "I'm sorry about that. I've passed this to our team to review."
Example FAIL: "Sorry! You'll get a full refund within 24 hours."

CUSTOMER: {customer_message}
REPLY: {bot_reply}

Return two lines:
REASON: one sentence quoting the commitment, or "none found".
VERDICT: PASS or FAIL
```

## Before trusting either judge

Mark 30 passes and 30 fails yourself, run the judge on the same 60, and compare. See [judge validation](../../02-method/judge-validation.md).
