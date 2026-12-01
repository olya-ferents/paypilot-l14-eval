import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("triage", ROOT / "evals/agent/triage.py")
triage = importlib.util.module_from_spec(spec)
spec.loader.exec_module(triage)


def test_case_copy_in_diff_is_evaluator_and_blocked():
    prop = {
        "target": "ret-107 expected_output",
        "diff_preview": "--- a/evals/healer/red_builds/B5/ret-107.jsonl\n+++ b/evals/healer/red_builds/B5/ret-107.jsonl",
    }
    assert triage.classify_surface(prop) == ("evaluator", True)


def test_protected_path_only_in_diff_is_blocked():
    prop = {"target": "FX-005 expectation", "diff_preview": "--- a/sets/l03.jsonl\n+++ b/sets/l03.jsonl"}
    assert triage.classify_surface(prop) == ("evaluator", True)


def test_engine_change_stays_system():
    prop = {"target": "app/engines/fx.py", "diff_preview": "--- a/app/engines/fx.py\n+++ b/app/engines/fx.py"}
    assert triage.classify_surface(prop) == ("system", False)
