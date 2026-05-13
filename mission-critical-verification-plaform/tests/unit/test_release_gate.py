from __future__ import annotations

import pytest

from mcverify.core.config import PerformanceBaseline, ReleasePolicy
from mcverify.core.models import MissionResult, SuiteResult
from mcverify.gates.release_gate import evaluate_release


pytestmark = [pytest.mark.unit, pytest.mark.release_gate]


def test_release_gate_approves_clean_candidate() -> None:
    policy = _policy()
    baseline = _baseline()
    decision = evaluate_release(
        policy,
        baseline,
        [SuiteResult("unit", True, 10), SuiteResult("sitl", True, 3), SuiteResult("performance", True, 4)],
        [_mission("ci"), _mission("cloud-sim"), _mission("edge-container")],
        {"p95_latency_ms": 130, "cpu_percent": 61, "memory_mb": 430},
    )

    assert decision.approved is True
    assert decision.reasons == []


def test_release_gate_blocks_latency_regression() -> None:
    policy = _policy()
    baseline = _baseline()
    decision = evaluate_release(
        policy,
        baseline,
        [SuiteResult("unit", True, 10), SuiteResult("sitl", True, 3), SuiteResult("performance", True, 4)],
        [_mission("ci")],
        {"p95_latency_ms": 180, "cpu_percent": 61, "memory_mb": 430},
    )

    assert decision.approved is False
    assert any("p95_latency_ms" in reason for reason in decision.reasons)


def test_release_gate_blocks_safety_violation() -> None:
    policy = _policy()
    baseline = _baseline()
    unsafe_mission = _mission("cloud-sim", safety_violations=1, success=False)

    decision = evaluate_release(
        policy,
        baseline,
        [SuiteResult("unit", True, 10), SuiteResult("sitl", False, 3, failed=1), SuiteResult("performance", True, 4)],
        [unsafe_mission],
        {"p95_latency_ms": 130, "cpu_percent": 61, "memory_mb": 430},
    )

    assert decision.approved is False
    assert any("Safety violations" in reason for reason in decision.reasons)


def _policy() -> ReleasePolicy:
    return ReleasePolicy(
        name="test-policy",
        required_suites=["unit", "sitl", "performance"],
        minimum_mission_success_rate=0.95,
        maximum_safety_violations=0,
        maximum_critical_failures=0,
        performance_budgets={"p95_latency_ms": 160, "cpu_percent": 72, "memory_mb": 512},
        required_environments=["ci", "cloud-sim", "edge-container"],
    )


def _baseline() -> PerformanceBaseline:
    return PerformanceBaseline(
        build_id="baseline",
        metrics={"p95_latency_ms": 145, "cpu_percent": 64, "memory_mb": 448},
        allowed_regression_percent={"p95_latency_ms": 10, "cpu_percent": 12, "memory_mb": 15},
    )


def _mission(environment: str, safety_violations: int = 0, success: bool = True) -> MissionResult:
    return MissionResult(
        mission_id="mission",
        environment=environment,
        success=success,
        safety_violations=safety_violations,
        metrics={"p95_latency_ms": 130, "cpu_percent": 61, "memory_mb": 430},
    )
