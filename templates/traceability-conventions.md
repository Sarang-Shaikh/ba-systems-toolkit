# Traceability Conventions

> Every statement in a requirements artefact is confirmed, inferred or to be confirmed. Never silently mix them. This is the convention I use on regulated AI and banking work.

## 1. The 3 tags

| Tag | Meaning | Rule |
|---|---|---|
| [C] | Confirmed from a named source | Cite the source: document and section, or person and date |
| [I] | Inferred by the analyst | Say what it was inferred from. Needs confirmation before build |
| [TBC] | Unknown, to be confirmed | Has an owner and a due date |

## 2. Confidence levels for [C]

| Level | Colour | Source | Good enough for |
|---|---|---|---|
| Document confirmed | Green | Signed-off document, system export, written reply | Build |
| Verbal confirmed | Amber | SME said it in a workshop | Design. Get it in writing before build |
| Open | Red or blank | Nobody has confirmed | Nothing. Do not build |

Verbal confirmations are valid. They are not the same as written ones, especially for system-of-record claims.

## 3. Row-level example

| ID | Statement | Tag | Source | Owner | Due |
|---|---|---|---|---|---|
| R-01 | Templates are stored in the document library | [C] amber | Ops SME, workshop 3 | BA | Written confirmation by 12 Dec |
| R-02 | The case manager is the system of record for status | [C] green | Solution overview v2.1, s4.2 | - | - |
| R-03 | Identifier is derived from the email subject line | [I] | Pattern seen in 12 of 14 sample emails | Tech lead | 10 Dec |
| R-04 | Retention period for drafts | [TBC] | - | Compliance | 15 Dec |
| R-05 | Non-partner accounts do not trigger data cleansing | [C] green | Business rules v3, rule 7 | - | - |

## 4. Rules

1. Tag at row level, not document level.
2. When content is reshaped, merged or inferred, say so in the row. Nobody should discover an inference later.
3. An [I] row blocks build on anything that depends on it.
4. If a source document contains a likely error, mark it do not build as written and raise it. Do not silently correct it.
5. Run an inference audit before every handoff: list all [I] and [TBC] rows on 1 page.

## 5. Inference audit

| Artefact | Rows | [C] green | [C] amber | [I] | [TBC] | Ready for build |
|---|---|---|---|---|---|---|
| Functional requirements | 63 | 51 | 7 | 3 | 2 | 81% |
| Non-functional requirements | 15 | 12 | 2 | 0 | 1 | 80% |
| API contract A | 38 | 24 | 4 | 10 | 0 | 63% |
| UAT scenarios | 71 | 71 | 0 | 0 | 0 | 100% |

Figures are a worked example. Ready for build = [C] green / rows.

## 6. Question status

| Status | Meaning |
|---|---|
| ANSWERED | Confirmed, source recorded |
| PARTIAL | Part answered. Remaining gap written down |
| OPEN | No answer yet. Owner and date set |

See the [workshop question log](workshop-question-log.md).

## 7. Why it matters

| Without it | With it |
|---|---|
| Developers build an assumption as if it were a rule | Assumptions are visible and blocked |
| Sign-off is given on a document nobody can audit | Each row has a source |
| The same question is re-asked every month | Status and owner are on the page |
