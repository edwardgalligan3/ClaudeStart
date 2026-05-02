# Claude DS System

Production-ready starter repo for using Claude in data science workflows, with emphasis on recommender systems, knowledge graphs, product retrieval, and search.

## What this repo gives you

- Claude client wrapper for direct Anthropic API or Claude on Vertex AI
- Prompt library with standardized outputs
- Feature engineering pipeline skeleton
- KG triple extraction pipeline skeleton
- Personalization copilot agent skeleton
- BigQuery, Neo4j, and Vertex Vector Search integration stubs
- Evaluation harness for prompt reliability
- Manager-ready documentation templates

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
cp .env.example .env
# edit .env with your keys/settings
```

Test Claude:

```bash
claude-ds ask "Generate 5 ranking features for ecommerce product recommendations."
```

Generate feature specs:

```bash
claude-ds features data/sample/event_schema.json "Improve product retrieval and purchase propensity ranking"
```

Extract KG triples:

```bash
cat > data/sample/product_text.txt <<'TXT'
A modern oak coffee table for living rooms. Pairs well with neutral sofas and woven rugs.
TXT
claude-ds kg data/sample/product_text.txt
```

## Architecture target

```text
BigQuery events/products
        │
        ├── Feature specs + SQL assistance via Claude
        ▼
Vertex AI training + Vector Search
        │
        ├── Candidate retrieval
        ▼
Neo4j product/customer/session KG
        │
        ├── Graph expansion + KG features
        ▼
Vertex AI ranking model
        │
        ├── Search + recommendations + product retrieval
        ▼
Claude diagnostics / explanations / experiment design
```

## Recommended development standards

1. Every prompt must define Goal, Context, Constraints, Output format.
2. Every production prompt should have eval cases.
3. Claude output used by pipelines should be JSON-validated before use.
4. Use BigQuery for reproducible offline datasets.
5. Use Vertex AI for model training, batch inference, and vector search.
6. Use Neo4j for relationship exploration, graph expansion, and graph-derived features.
7. Use Spanner only when you need globally consistent operational entity state or serving metadata.

## Claude access options

### Direct Anthropic API

Set:

```bash
USE_VERTEX_CLAUDE=false
ANTHROPIC_API_KEY=...
```

### Claude on Vertex AI

Set:

```bash
USE_VERTEX_CLAUDE=true
GCP_PROJECT_ID=...
GCP_REGION=global
```

Then authenticate:

```bash
gcloud auth application-default login
```

## 4-week advanced learning path mapped to this repo

### Week 1: Structured prompting

- Build prompts in `prompts/`
- Enforce JSON outputs
- Create test cases in `configs/eval_cases.json`

### Week 2: Claude + code workflows

- Use `pipelines/feature_pipeline.py`
- Generate BigQuery SQL patterns
- Build notebooks around ranking evaluation

### Week 3: Agent workflows

- Extend `agents/personalization_copilot.py`
- Add real Vertex AI Vector Search calls
- Add real Neo4j graph expansion

### Week 4: Evaluation and production readiness

- Extend `eval/evaluator.py`
- Add schema validation
- Add prompt versioning and CI checks

## Next implementation tasks

- Replace mock `VertexVectorSearchService.retrieve()` with your deployed Vector Search endpoint.
- Add BigQuery datasets for offline training and evaluation.
- Add Neo4j constraints and indexes.
- Add ranking model training pipeline.
- Add CI with pytest and prompt evaluation gates.
