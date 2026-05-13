from __future__ import annotations

import json
from pathlib import Path

import pytest

from mcverify.core.config import PerformanceBaseline, ReleasePolicy
from mcverify.core.orchestrator import run_release_verification


pytestmark = [pytest.mark.unit]


def test_release_orchestrator_writes_reports() -> None:
    root = Path(__file__).resolve().parents[2]
    policy = ReleasePolicy.from_yaml(root / "configs" / "release_policy.yaml")
    baseline = PerformanceBaseline.from_json(root / "configs" / "performance_baseline.json")
    output_dir = root / "reports" / "test-cli-orchestrator"

    artifacts = run_release_verification(policy, baseline, str(output_dir))

    assert Path(artifacts["json"]).exists()
    assert Path(artifacts["markdown"]).exists()
    report = json.loads(Path(artifacts["json"]).read_text(encoding="utf-8"))
    assert report["decision"]["status"] == "PASS"
