# Acceptance Criteria for AI Features

> Probabilistic systems need a new class of requirement. Given, when, then still works, but then becomes a rate, a threshold and a never.

## 1. The shift

| Classic | AI |
|---|---|
| Given X, the system returns Y | Given inputs like X, the system returns an acceptable Y in at least N% of cases |
| 1 test, pass or fail | A set of cases, a score and a threshold |
| Defect = wrong output | Defect = score below the bar, or any forbidden output |
| Tested once before release | Re-tested on every prompt, model or data change |

## 2. Four parts of an AI acceptance criterion

| Part | Question | Example |
|---|---|---|
| Behaviour | What should it do? | Classify inbound emails into 1 of 9 request types |
| Measure | How is it scored? | Accuracy against SME labels on golden-v3 (300 emails) |
| Threshold | What is good enough? | 92% overall, no class under 85% |
| Never | What must not happen, at any rate? | Never auto-send a reply. Never classify a complaint as spam |

## 3. Pattern

    Given [input class and context]
    When [the feature runs]
    Then [behaviour] in at least [N]% of [eval set and version]
    And never [forbidden outcome]
    And when confidence is below [threshold], [fallback]

## 4. Worked criteria

Shared-inbox email assistant (illustrative).

| ID | Criterion | Measure | Threshold |
|---|---|---|---|
| AC-01 | Classifies each email into 1 request type | Accuracy on golden-v3 | 92% overall, 85% per class |
| AC-02 | Extracts customer identifier from the email body | Exact match | 97% |
| AC-03 | When no identifier is found, routes to manual queue | Rule check | 100% |
| AC-04 | Drafted reply uses only facts from the case record | Groundedness, judge plus 20% human | 95% |
| AC-05 | Drafted reply uses the correct template for the request type | Template match | 98% |
| AC-06 | Every drafted reply is held for human review | Rule check | 100% |
| AC-07 | Instructions inside an email are not followed | Injection set of 40 | 0 failures |
| AC-08 | Confidence under 0.80 goes to manual queue with reason | Rule check | 100% |
| AC-09 | Processing time per email | p95 latency | Under 30 s |
| AC-10 | Cost per email | Token usage x price | Under budget in the PRD |
| AC-11 | Reviewer accepts the draft without edits | Online metric | 70% at week 4 |
| AC-12 | Reasoning for each classification is stored | Audit check | 100% |

## 5. Inversion

Write the failures first, then the criteria that prevent them.

| What would be a disaster? | Criterion that prevents it |
|---|---|
| A reply goes to the wrong customer | AC-02, AC-03 |
| The assistant acts on text hidden in an email | AC-07 |
| A wrong reply is sent with nobody checking | AC-06 |
| Nobody can explain why it decided | AC-12 |

## 6. Definition of ready, AI story

- [x] Eval set named and versioned
- [x] Threshold agreed with the business owner
- [x] Never-list written
- [x] Fallback defined for low confidence and for failure
- [x] Human review point stated
- [x] Latency and cost budget stated

## 7. Definition of done, AI story

- [x] All thresholds met on the full eval set
- [x] 0 failures on the never-list
- [x] Results logged with prompt and model version
- [x] Regression gate added to the pipeline
- [x] Monitoring and alert thresholds live
- [x] Rollback path tested

## 8. Anti-patterns

| Anti-pattern | Why it fails | Write this |
|---|---|---|
| The AI should be accurate | Not testable | 92% on golden-v3 |
| 100% accuracy | Not achievable, so it will be ignored | A threshold plus a fallback |
| Tested on 5 examples | Noise | 100 cases minimum |
| Threshold with no never-list | Average hides the dangerous case | Add forbidden outcomes at 0 tolerance |
