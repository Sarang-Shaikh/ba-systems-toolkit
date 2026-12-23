# Sign-off checklist

Run every eval through this list before it joins the suite.

## The eval

- [ ] Targets a failure seen in real traces
- [ ] Tests one thing
- [ ] Input is an exact message, written the way customers type
- [ ] Setup states the data the bot has
- [ ] Expected behaviour is written down
- [ ] Pass rule is pass or fail
- [ ] A second person reaches the same verdict from the rule alone

## The grader

- [ ] Uses a code check wherever a rule can decide
- [ ] Grades the result, not the route the bot took
- [ ] If an LLM judge: one criterion, examples included, reason before verdict
- [ ] If an LLM judge: compared with human labels, both rates recorded

## The suite

- [ ] Includes cases where the bot should not act (refuse, hand off, say "not covered")
- [ ] Includes messy inputs: typos, two questions, missing details
- [ ] Each case runs several times
- [ ] Each failure mode has a target pass rate agreed with the business owner
- [ ] Safety cases have a 100% target and block release on any failure
- [ ] New production failures are added every cycle
