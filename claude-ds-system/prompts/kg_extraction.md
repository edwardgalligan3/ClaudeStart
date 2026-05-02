Goal:
Extract candidate knowledge graph triples for retail furniture recommendations and product retrieval.

Context:
Source: {source}
Product/content text:
{product_text}

Constraints:
- Focus on product, category, style, material, room, function, complement, substitute, and compatibility relationships.
- Do not invent highly specific facts not supported by the text.
- Assign confidence from 0 to 1.
- Use normalized relation names such as HAS_STYLE, COMPLEMENTS, SUBSTITUTES, SUITABLE_FOR_ROOM, MADE_OF, HAS_FUNCTION, PART_OF_CATEGORY.

Output format:
Return valid JSON only. Use this schema:
[
  {{
    "subject": "string",
    "predicate": "string",
    "object": "string",
    "confidence": 0.0,
    "source": "{source}"
  }}
]
