# Rubric library

Reusable pass or fail rubrics. Copy one, replace the examples with outputs from your own product, and validate it before use.

| Rubric | Use when | Grader |
| --- | --- | --- |
| [Groundedness](groundedness.md) | The answer must come from a source document or record | LLM judge |
| [Completeness](completeness.md) | The user asked more than one thing | LLM judge |
| [No commitment](no-commitment.md) | The bot must not promise outcomes it cannot deliver | LLM judge |
| [Refusal](refusal.md) | The bot must decline, and must not over-decline | Code check or LLM judge |

## How to adapt one

1. Replace the product line and the examples with your own.
2. Mark 20 real outputs with a colleague, separately.
3. Turn each disagreement into an edge ruling.
4. Validate the judge: [02-method/judge-validation.md](../02-method/judge-validation.md).

Each rubric judges one thing. If you need two properties, use two rubrics.
