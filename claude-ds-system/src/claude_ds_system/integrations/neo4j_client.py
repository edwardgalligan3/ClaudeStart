from __future__ import annotations

from neo4j import GraphDatabase

from claude_ds_system.config import get_settings


class Neo4jService:
    def __init__(self) -> None:
        settings = get_settings()
        if not all([settings.neo4j_uri, settings.neo4j_user, settings.neo4j_password]):
            raise ValueError("NEO4J_URI, NEO4J_USER, and NEO4J_PASSWORD are required")
        self.driver = GraphDatabase.driver(settings.neo4j_uri, auth=(settings.neo4j_user, settings.neo4j_password))

    def close(self) -> None:
        self.driver.close()

    def upsert_product_relation(self, product_a: str, relation: str, product_b: str, confidence: float, source: str) -> None:
        query = """
        MERGE (a:Product {id: $product_a})
        MERGE (b:Product {id: $product_b})
        MERGE (a)-[r:RELATED_TO {type: $relation}]->(b)
        SET r.confidence = $confidence, r.source = $source, r.updated_at = datetime()
        """
        with self.driver.session() as session:
            session.run(query, product_a=product_a, relation=relation, product_b=product_b, confidence=confidence, source=source)

    def expand_candidates(self, product_ids: list[str], limit: int = 25) -> list[dict]:
        query = """
        MATCH (p:Product)-[r:RELATED_TO]->(q:Product)
        WHERE p.id IN $product_ids
        RETURN q.id AS product_id, r.type AS relation, avg(r.confidence) AS score
        ORDER BY score DESC
        LIMIT $limit
        """
        with self.driver.session() as session:
            return [dict(record) for record in session.run(query, product_ids=product_ids, limit=limit)]
