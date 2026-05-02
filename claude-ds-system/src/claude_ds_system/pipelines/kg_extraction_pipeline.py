from __future__ import annotations

from claude_ds_system.clients.claude_client import ClaudeClient
from claude_ds_system.prompting import load_prompt, render_prompt


def extract_kg_triples(product_text: str, source: str = "product_content") -> str:
    template = load_prompt("kg_extraction.md")
    prompt = render_prompt(template, product_text=product_text, source=source)
    return ClaudeClient().complete(prompt).text
