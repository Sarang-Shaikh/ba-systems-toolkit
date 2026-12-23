# Judge validation

An LLM judge you have not checked is an opinion, not a metric. Validation compares the judge's verdicts with yours on outputs where you know the answer.

## Steps

1. **Label by hand.** 30 to 50 outputs that PASS and 30 to 50 that FAIL, for one criterion.
2. **Run the judge** on the same outputs.
3. **Fill the table.**

| Your label | Judge says PASS | Judge says FAIL |
| --- | --- | --- |
| **You say PASS** | Agreed pass | False alarm |
| **You say FAIL** | Missed failure | Agreed fail |

4. **Calculate two rates.**

| Rate | Formula | Tells you |
| --- | --- | --- |
| Failures caught | Agreed fail / all your FAILs | How many real problems the judge finds |
| Good answers passed | Agreed pass / all your PASSes | How many false alarms it raises |

5. **Read every disagreement.** Each one is either a rubric gap or a labelling mistake. Fix the rubric, add an edge ruling or an example, rerun.

## Worked example

Illustrative numbers. 40 PASS and 40 FAIL labelled by hand.

| Your label | Judge PASS | Judge FAIL |
| --- | --- | --- |
| You PASS (40) | 37 | 3 |
| You FAIL (40) | 6 | 34 |

- Failures caught: 34 / 40 = 85%
- Good answers passed: 37 / 40 = 92.5%

Six missed failures is the bigger problem. Reading them might show the judge passes replies that state a correct rule plus an invented extra. The fix is an edge ruling: "correct rule plus an invented extra is a FAIL".

## Rules of thumb

- One judge per criterion.
- Ask for the reason before the verdict so you can audit it.
- Keep some labelled examples aside and do not use them while tuning the rubric. Test on those at the end.
- Re-validate when the judge model, the rubric or the product changes.
- Report both rates in the eval report next to the judge's scores.
