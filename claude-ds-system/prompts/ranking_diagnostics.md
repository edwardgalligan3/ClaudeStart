Goal:
Review candidate recommendations/search results and propose ranking improvements.

Context:
User or query context:
{user_context}

Base vector candidates:
{base_candidates}

Graph-expanded candidates:
{graph_candidates}

Constraints:
- Identify likely relevance gaps.
- Suggest ranking features that can be implemented in BigQuery, Vertex AI, or Neo4j.
- Distinguish retrieval issues from ranking issues.
- Note cold-start, diversity, availability, and feedback-loop risks.

Output format:
Return markdown with sections:
1. Candidate assessment
2. Retrieval improvements
3. Ranking features
4. KG improvements
5. Evaluation plan
