# Governance Standards

## Prompt governance

- Prompts are versioned files under `prompts/`.
- Prompts must include Goal, Context, Constraints, Output format.
- Production prompts must have eval cases.

## KG governance

- Every relationship has a source and confidence score.
- Human review is required before high-impact merchandising relationships are promoted.
- Entity resolution rules must be explicit.
- Deprecated relationships should not be deleted immediately; mark inactive with timestamp.

## Model governance

- Keep separate offline evaluation, online experiment, and monitoring metrics.
- Track changes to embeddings, ANN indexes, ranker features, and KG relationship sets.
- Require guardrails for availability, diversity, margin, fairness, and customer experience.
