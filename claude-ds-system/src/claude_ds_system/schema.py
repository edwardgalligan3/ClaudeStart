from __future__ import annotations

from typing import Literal
from pydantic import BaseModel, Field


class FeatureSpec(BaseModel):
    feature_name: str
    definition: str
    aggregation_window: str
    source_table: str
    leakage_risk: Literal["low", "medium", "high"]
    expected_impact: str


class KGTriple(BaseModel):
    subject: str
    predicate: str
    object: str
    confidence: float = Field(ge=0, le=1)
    source: str


class RankingFeatureGroup(BaseModel):
    group_name: str
    features: list[FeatureSpec]
    business_value: str


class EvalCase(BaseModel):
    id: str
    task: str
    input: str
    expected_keywords: list[str] = []
    prohibited_keywords: list[str] = []
