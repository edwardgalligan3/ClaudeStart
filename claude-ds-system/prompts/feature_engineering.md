Goal:
Generate production-ready feature specifications for a recommender/search/ranking system.

Context:
Business goal: {business_goal}
Event schema:
{event_schema}

Constraints:
- Avoid target leakage.
- Prefer features computable in BigQuery or a streaming feature service.
- Include session-level, user-level, product-level, query-level, and graph-derived ideas when relevant.
- Be explicit about aggregation windows.

Output format:
Return valid JSON only. Use this schema:
[
  {{
    "feature_name": "string",
    "definition": "string",
    "aggregation_window": "string",
    "source_table": "string",
    "leakage_risk": "low|medium|high",
    "expected_impact": "string"
  }}
]
