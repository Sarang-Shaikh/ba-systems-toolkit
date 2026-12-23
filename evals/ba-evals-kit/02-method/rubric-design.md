# Rubric design

A rubric is finished when two people mark the same 20 outputs separately and agree on at least 18.

## Six steps

1. **Name one criterion.** One word if possible: groundedness, completeness, no commitment.
2. **Write PASS as an observable fact.** "All dates appear in the record", not "dates are accurate enough".
3. **Write FAIL as the specific thing you saw go wrong.** Quote a real failing output.
4. **Add one real PASS and one real FAIL example.** Take them from traces.
5. **Mark 20 outputs with a colleague, separately.** Every disagreement becomes an edge ruling.
6. **State what is out of scope.** Otherwise markers fail a grounded answer for being rude.

## Rubric layout

| Row | Definition | Example |
| --- | --- | --- |
| Criterion | [one property] | [not needed] |
| PASS | [observable condition] | [real output] |
| FAIL | [the specific failure] | [real output] |
| Edge ruling 1 | [case and verdict] | [real output] |
| Edge ruling 2 | [case and verdict] | [real output] |
| Not judged here | [out-of-scope properties] | [not needed] |

## Wording that breaks rubrics

| Avoid | Because | Write |
| --- | --- | --- |
| "appropriate", "reasonable", "good" | Each marker has a different bar | The observable behaviour |
| "mostly", "generally" | Invites a middle score | A threshold: "all", "none", "at least one" |
| "and" joining two properties | One can pass while the other fails | Two rubrics |
| "should try to" | Effort cannot be marked | "does" or "does not" |

## Pass or fail, not 1 to 5

Scales drift to the middle, markers disagree on 3 vs 4, and you need more samples to see a change.

When pass or fail is not enough, use a checklist of several pass or fail items. "3 of 4 required fields present" is countable. "Quality: 3" is not.

## Choosing the grader

| If the rule is | Use | Example |
| --- | --- | --- |
| Exact and mechanical | Code check | Contains a date that matches the record |
| A judgement that can be written down | LLM judge | Every claim is supported by the source |
| Not yet clear enough to write down | Human review | Until you can write the rubric |

Ready-made rubrics: [05-rubric-library](../05-rubric-library/).
