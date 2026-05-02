from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from anthropic import Anthropic, AnthropicVertex

from claude_ds_system.config import get_settings


@dataclass
class ClaudeResponse:
    text: str
    raw: Any


class ClaudeClient:
    """Thin wrapper around Anthropic Messages API.

    Supports either direct Anthropic API access or Claude on Vertex AI.
    """

    def __init__(self) -> None:
        settings = get_settings()
        self.model = settings.claude_model
        if settings.use_vertex_claude:
            if not settings.gcp_project_id:
                raise ValueError("GCP_PROJECT_ID is required when USE_VERTEX_CLAUDE=true")
            self.client = AnthropicVertex(project_id=settings.gcp_project_id, region=settings.gcp_region)
        else:
            if not settings.anthropic_api_key:
                raise ValueError("ANTHROPIC_API_KEY is required when USE_VERTEX_CLAUDE=false")
            self.client = Anthropic(api_key=settings.anthropic_api_key)

    def complete(self, user_prompt: str, system_prompt: str | None = None, max_tokens: int = 1200) -> ClaudeResponse:
        kwargs: dict[str, Any] = {
            "model": self.model,
            "max_tokens": max_tokens,
            "messages": [{"role": "user", "content": user_prompt}],
        }
        if system_prompt:
            kwargs["system"] = system_prompt
        response = self.client.messages.create(**kwargs)
        text = "\n".join(block.text for block in response.content if getattr(block, "type", None) == "text")
        return ClaudeResponse(text=text, raw=response)
