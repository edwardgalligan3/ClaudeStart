from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable

from claude_ds_system.schema import EvalCase


def load_eval_cases(path: str | Path) -> list[EvalCase]:
    data = json.loads(Path(path).read_text())
    return [EvalCase(**row) for row in data]


def keyword_score(output: str, case: EvalCase) -> dict:
    lower = output.lower()
    expected_hits = [kw for kw in case.expected_keywords if kw.lower() in lower]
    prohibited_hits = [kw for kw in case.prohibited_keywords if kw.lower() in lower]
    expected_score = len(expected_hits) / max(1, len(case.expected_keywords))
    pass_fail = expected_score >= 0.7 and not prohibited_hits
    return {
        "case_id": case.id,
        "expected_score": expected_score,
        "expected_hits": expected_hits,
        "prohibited_hits": prohibited_hits,
        "pass": pass_fail,
    }


def summarize_scores(scores: Iterable[dict]) -> dict:
    rows = list(scores)
    passed = sum(1 for row in rows if row["pass"])
    return {"total": len(rows), "passed": passed, "pass_rate": passed / max(1, len(rows))}
