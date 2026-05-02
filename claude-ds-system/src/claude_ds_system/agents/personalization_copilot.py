from __future__ import annotations

from dataclasses import dataclass

from claude_ds_system.clients.claude_client import ClaudeClient
from claude_ds_system.integrations.vertex_vector_search import VertexVectorSearchService
from claude_ds_system.integrations.neo4j_client import Neo4jService
from claude_ds_system.prompting import load_prompt, render_prompt


@dataclass
class RecommendationRequest:
    user_context: str
    seed_embedding: list[float]
    explain: bool = True


class PersonalizationCopilot:
    """Claude-assisted recommender/search orchestration skeleton.

    Production pattern:
      1. Retrieve candidates from Vertex AI Vector Search.
      2. Expand candidates using Neo4j product KG.
      3. Ask Claude to propose ranking rationale / diagnostics / feature improvements.
      4. Return a structured recommendation package for DS review or downstream serving.
    """

    def __init__(self, use_neo4j: bool = False) -> None:
        self.claude = ClaudeClient()
        self.vector_search = VertexVectorSearchService()
        self.neo4j = Neo4jService() if use_neo4j else None

    def run(self, request: RecommendationRequest) -> dict:
        base_candidates = self.vector_search.retrieve(request.seed_embedding, k=25)
        candidate_ids = [c.product_id for c in base_candidates]
        graph_candidates = self.neo4j.expand_candidates(candidate_ids, limit=25) if self.neo4j else []

        template = load_prompt("ranking_diagnostics.md")
        prompt = render_prompt(
            template,
            user_context=request.user_context,
            base_candidates=str([c.__dict__ for c in base_candidates[:10]]),
            graph_candidates=str(graph_candidates[:10]),
        )
        diagnosis = self.claude.complete(prompt).text if request.explain else ""
        return {
            "base_candidates": [c.__dict__ for c in base_candidates],
            "graph_candidates": graph_candidates,
            "diagnosis": diagnosis,
        }
