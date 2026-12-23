# Judge prompt template

Replace everything in square brackets. Keep one criterion per prompt.

```
You are checking replies from [PRODUCT, ONE LINE].

CRITERION: [NAME]. [ONE SENTENCE DEFINITION].

PASS: [OBSERVABLE CONDITION].
FAIL: [THE SPECIFIC FAILURE].
[EDGE RULING, IF ANY].
Ignore [WHAT IS OUT OF SCOPE].

Example PASS: "[REAL OUTPUT]"
Example FAIL: "[REAL OUTPUT]"

[SOURCE MATERIAL]: {source}
CUSTOMER: {input}
REPLY: {output}

Return two lines:
REASON: one sentence quoting the evidence.
VERDICT: PASS or FAIL
```

## The five parts

| Part | Purpose |
| --- | --- |
| Role | Tells the judge what product it is marking |
| Criterion | The one thing being judged |
| PASS and FAIL | Definitions a stranger could apply |
| Examples | One real pass, one real fail |
| Output format | Reason first, then verdict, so you can audit it |

## Before you use it

- [ ] One criterion only
- [ ] PASS and FAIL are observable
- [ ] Examples come from real outputs
- [ ] Out-of-scope properties are named
- [ ] Checked against 60 or more human labels ([judge validation](../02-method/judge-validation.md))
