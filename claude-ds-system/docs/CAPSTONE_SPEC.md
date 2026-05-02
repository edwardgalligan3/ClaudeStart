# Capstone Spec: Personalization AI Copilot

## Objective

Build a Claude-assisted system that helps a data science team improve product recommendations, product retrieval, and search relevance using BigQuery, Vertex AI, Neo4j, and optional Spanner serving metadata.

## Core capabilities

1. Generate feature specs from event schemas.
2. Extract KG relationships from product text, style guides, and review text.
3. Retrieve candidates using Vertex AI Vector Search.
4. Expand candidates using Neo4j graph relationships.
5. Diagnose ranking gaps and propose experiments.
6. Produce manager-ready artifacts: evaluation plan, roadmap, and executive narrative.

## Technical architecture

- BigQuery: source of truth for events, product metadata, offline labels, and evaluation tables.
- Vertex AI: model training, batch prediction, ranking models, embeddings, and Vector Search.
- Neo4j: relationship-rich product/customer/session graph.
- Spanner: optional operational entity store for highly available serving state.
- Claude: reasoning layer for feature design, KG extraction, diagnostics, experiment planning, and documentation.

## Success criteria

- Offline Recall@K / NDCG@K improvement versus baseline retrieval.
- Search relevance lift for head and torso queries.
- Cold-start product improvement using KG/content features.
- Reduced DS cycle time for feature ideation and experiment design.
- Clear governance for KG schema, entity resolution, and relationship confidence.

## Leadership outputs

1. Unified candidate engine spec.
2. Offline/online evaluation framework.
3. 6-month roadmap.
4. Executive-ready architecture and business value narrative.
