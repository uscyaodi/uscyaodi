from __future__ import annotations

import pytest

from mcverify.core.models import GateStatus, ReleaseDecision
from mcverify.observability.ai_failure_analysis import analyze_failures


pytestmark = [pytest.mark.unit]


def test_failure_analysis_recommends_latency_triage() -> None:
    decision = ReleaseDecision(
        status=GateStatus.FAIL,
        reasons=["p95_latency_ms=180.00 exceeds release budget 160.00"],
        suite_results=[],
        mission_results=[],
        metrics={"p95_latency_ms": 180},
    )

    analysis = analyze_failures(decision)

    assert "failed" in analysis.summary.lower()
    assert any("latency" in cause.lower() for cause in analysis.likely_root_causes)
    assert any("trace" in action.lower() for action in analysis.recommended_actions)
