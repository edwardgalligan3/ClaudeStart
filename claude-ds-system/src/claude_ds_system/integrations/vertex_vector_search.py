from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from claude_ds_system.config import get_settings


@dataclass
class Candidate:
    product_id: str
    score: float
    metadata: dict[str, Any] | None = None


class VertexVectorSearchService:
    """Placeholder abstraction for Vertex AI Vector Search.

    Replace `retrieve` with your deployed index endpoint call once the index is ready.
    Keeping this as an interface lets your agent/eval code remain stable.
    """

    def __init__(self) -> None:
        settings = get_settings()
        self.index_endpoint = settings.vertex_index_endpoint
        self.deployed_index_id = settings.vertex_deployed_index_id

    def retrieve(self, embedding: list[float], k: int = 50) -> list[Candidate]:
        # TODO: Wire to google.cloud.aiplatform.MatchingEngineIndexEndpoint.find_neighbors
        # Return mock candidates for local development.
        return [Candidate(product_id=f"SKU_{i:05d}", score=1.0 / (i + 1)) for i in range(k)]
