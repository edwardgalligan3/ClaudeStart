from __future__ import annotations

from claude_ds_system.clients.claude_client import ClaudeClient
from claude_ds_system.prompting import load_prompt, render_prompt


def generate_feature_specs(event_schema: str, business_goal: str) -> str:
    template = load_prompt("feature_engineering.md")
    prompt = render_prompt(template, event_schema=event_schema, business_goal=business_goal)
    return ClaudeClient().complete(prompt).text
