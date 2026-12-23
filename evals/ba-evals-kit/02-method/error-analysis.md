# Error analysis

Write evals for failures you have observed, not failures you imagine. Error analysis is how you find them. It is defect triage for AI outputs.

## Steps

1. **Collect about 100 traces.** Real conversations if the system is live. If not, write synthetic inputs across user types, topics and difficulty.
2. **Read each one and write a note.** One free-text line on anything wrong. No categories yet. Do at least 30 yourself before asking an AI to help.
3. **Group the notes into failure modes.** Similar notes get one name. Aim for 5 to 10 groups.
4. **Count.** Failures per mode, out of traces reviewed.
5. **Rank by count and business impact.**
6. **Stop when new traces stop showing new failure types.**

Use [03-templates/trace-review-log.csv](../03-templates/trace-review-log.csv).

## Example

Notes from step 2 (illustrative):

| Trace | Note |
| --- | --- |
| T-004 | Gave a delivery date but tracking has none |
| T-011 | Said sale items can be returned. Policy says final sale |
| T-017 | Customer said item was broken. Bot said "we'll refund you" |
| T-023 | Made up "arrives Friday" for an unshipped order |
| T-031 | Offered free return label. Not in policy |

After step 3:

| Failure mode | Traces | Count | Impact |
| --- | --- | --- | --- |
| Invented delivery date | T-004, T-023 | 2 | High |
| Ungrounded policy rule | T-011, T-031 | 2 | High |
| Refund commitment | T-017 | 1 | High |

## Writing good notes

| Weak note | Strong note |
| --- | --- |
| "Bad answer" | "States 14-day window. Policy says 30" |
| "Hallucination" | "Quotes a clause 7.2 that is not in the contract" |
| "Wrong tone" | "Uses 'unfortunately' three times and no next step" |

A strong note says what was wrong and what the source says.

## Synthetic inputs

If you have no real traffic, vary three things and combine them:

| Dimension | Examples |
| --- | --- |
| Who is asking | New customer, repeat customer, angry customer, someone trying to trick the bot |
| What they want | Status, policy, complaint, change request, out-of-scope question |
| How they write | Short, typos, two questions in one, missing details |

Write them the way customers type, not the way a BA writes.

## How often

Repeat after any significant change, and every 2 to 4 weeks once live. New failure modes appear as users and data change.
