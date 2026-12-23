# BA to eval mapping

You already know most of eval practice under other names.

| What you do today | Eval equivalent |
| --- | --- |
| Acceptance criteria | Grader or rubric |
| Test case | Task (input plus expected behaviour) |
| UAT test pack | Dataset or eval suite |
| Test run | Experiment |
| Defect log | Error analysis notes |
| Defect categories | Failure modes |
| Regression pack | Regression evals |
| Exit criteria for sign-off | Target pass rate |

## What is new

1. **Outputs vary.** The same input can pass on one run and fail on the next. One run proves nothing. Run each case several times.
2. **"Correct" is often a judgement.** Tone, completeness and groundedness need a rubric, not an exact expected value.
3. **A second AI may be the marker.** An LLM judge applies your rubric at scale. It must be checked against human labels first.

## From user story to eval

Take a normal acceptance criterion and convert it in four moves.

**Acceptance criterion**

> Given a customer asks about returns, when the bot replies, then the reply reflects the published returns policy.

| Move | Question | Result |
| --- | --- | --- |
| 1. Name the failure | What does "does not reflect" look like in practice? | Bot states a rule that is not in the policy |
| 2. Write exact inputs | What would a customer actually type? | "can i return something i bought on sale?" |
| 3. Fix the setup | What does the bot know in this test? | Policy page: sale items are final sale |
| 4. Write the pass rule | What can a stranger check? | PASS if every rule stated appears in the policy page |

"Reflects the policy" cannot be marked. "Every rule stated appears in the policy page" can.

## Who owns what

| Activity | BA or PM | Engineer | Domain expert |
| --- | --- | --- | --- |
| Reading traces and noting failures | Leads | Joins | Joins |
| Naming and ranking failure modes | Owns | Consulted | Consulted |
| Writing test cases | Owns | Reviews | Reviews |
| Writing rubrics | Owns | Reviews | Approves |
| Labelling pass and fail | Supports | Not involved | Owns |
| Building code checks and the harness | Specifies | Owns | Not involved |
| Setting target pass rates | Facilitates | Consulted | Owns with the business |
| Eval report and ship or hold call | Owns | Contributes | Approves |
