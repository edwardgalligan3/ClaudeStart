from __future__ import annotations

import typer
from rich import print

from claude_ds_system.clients.claude_client import ClaudeClient
from claude_ds_system.pipelines.feature_pipeline import generate_feature_specs
from claude_ds_system.pipelines.kg_extraction_pipeline import extract_kg_triples

app = typer.Typer(help="Claude DS System CLI")


@app.command()
def ask(prompt: str):
    """Send a prompt to Claude."""
    print(ClaudeClient().complete(prompt).text)


@app.command()
def features(schema_file: str, goal: str):
    """Generate feature specs from an event schema file."""
    with open(schema_file, "r", encoding="utf-8") as f:
        schema = f.read()
    print(generate_feature_specs(schema, goal))


@app.command()
def kg(text_file: str):
    """Extract KG triples from product/content text."""
    with open(text_file, "r", encoding="utf-8") as f:
        text = f.read()
    print(extract_kg_triples(text))


if __name__ == "__main__":
    app()
