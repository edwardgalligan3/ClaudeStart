from claude_ds_system.eval.evaluator import keyword_score, summarize_scores
from claude_ds_system.schema import EvalCase


def test_keyword_score_passes():
    case = EvalCase(id="1", task="x", input="", expected_keywords=["session", "window"], prohibited_keywords=["future"])
    score = keyword_score("Use a session window feature.", case)
    assert score["pass"] is True


def test_summarize_scores():
    summary = summarize_scores([{"pass": True}, {"pass": False}])
    assert summary["total"] == 2
    assert summary["pass_rate"] == 0.5
