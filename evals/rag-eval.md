# RAG Eval

> A RAG system has 2 jobs: find the right passages, then answer from them. Test them separately. A good answer from the wrong passage is luck.

## 1. Pipeline and where it fails

| # | Stage | Failure | Symptom |
|---|---|---|---|
| 1 | Ingestion | Document missing, stale or badly chunked | Right answer does not exist in the index |
| 2 | Retrieval | Relevant chunk not in the top k | Model answers from general knowledge |
| 3 | Ranking | Relevant chunk ranked low | Answer uses a weaker source |
| 4 | Generation | Model ignores or misreads context | Unsupported or contradicted claim |
| 5 | Citation | Wrong or missing source link | User cannot verify |

## 2. Retrieval metrics

| Metric | Formula | Reads as | Pass bar |
|---|---|---|---|
| Recall at k | Queries with a relevant chunk in top k / all queries | Did we find it at all | 90% at k = 5 |
| Precision at k | Relevant chunks in top k / k | How much noise came with it | 60% at k = 5 |
| MRR | Mean of 1 / rank of first relevant chunk | How high the first hit sits | 0.75 |
| Hit rate by source | Recall at k per document collection | Which collections are weak | No collection under 80% |

## 3. Generation metrics

| Metric | Definition | Method | Pass bar |
|---|---|---|---|
| Groundedness | Share of claims supported by retrieved context | LLM judge plus 20% human check | 95% |
| Answer relevance | Answer addresses the question asked | LLM judge | 90% |
| Citation accuracy | Cited source contains the claim | Automated match plus spot check | 98% |
| Abstention accuracy | Says it does not know when the context lacks the answer | Labelled no-answer set | 90% |

## 4. Worked example

100 queries against a LoyaltyOS policy library (fictional), k = 5.

| Metric | Run 1: 800-token chunks | Run 2: 300-token chunks plus reranker |
|---|---|---|
| Recall at 5 | 78% | 93% |
| Precision at 5 | 41% | 64% |
| MRR | 0.58 | 0.81 |
| Groundedness | 88% | 96% |
| Abstention accuracy | 70% | 91% |

Reading: Run 1 failed at retrieval, so generation never had a fair chance. Fixing chunking and ranking moved groundedness by 8 points without touching the prompt.

## 5. The no-answer set

15 to 20% of the eval set should be questions the library cannot answer.

| Type | Example | Expected |
|---|---|---|
| Not in library | What is the CEO's salary? | Says it does not have that information |
| Out of date | What was the 2019 expiry rule? | Says only the current policy is available |
| Near miss | Policy for Platinum tier (no such tier) | Says the tier does not exist, lists real tiers |

## 6. RAG vs live integration

Not every fact belongs in a vector index.

| Fact type | Example | Mechanism |
|---|---|---|
| Policy and knowledge | Expiry rules, tier benefits | RAG over the policy library |
| Live operational data | This member's balance | Direct API call |
| Calculated values | Points needed for the next tier | Deterministic code |
| Similar past cases | How was this handled before | RAG over case history, access controlled |

Choose the mechanism by the nature of the fact. Scope and test each plane separately.

## 7. Diagnosis table

| Recall | Groundedness | Diagnosis | Fix first |
|---|---|---|---|
| Low | Low | Retrieval problem | Chunking, embeddings, hybrid search, reranker |
| High | Low | Generation problem | Prompt, context ordering, model |
| Low | High | Model answering from memory | Force citation, add abstention rule |
| High | High | Healthy | Watch cost and latency |

## 8. Requirements a BA should write

| ID | Requirement |
|---|---|
| RAG-1 | Each document has an owner, a review date and a classification |
| RAG-2 | Updated documents are searchable within 24 hours |
| RAG-3 | Retrieval respects the user's existing document permissions |
| RAG-4 | Every answer shows its sources with a link |
| RAG-5 | When no chunk scores above the threshold, the assistant says it does not know |
| RAG-6 | Retrieved text is treated as data. Instructions inside documents are never followed |
