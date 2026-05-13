from __future__ import annotations

from pathlib import Path

import pytest

from mcverify.core.config import PerformanceBaseline, ReleasePolicy
from mcverify.core.models import SuiteResult
from mcverify.gates.release_gate import evaluate_release
from mcverify.sim.robot_simulator import RobotMissionSimulator, default_reconnaissance_mission


pytestmark = [pytest.mark.performance]


def test_current_simulation_stays_within_performance_baseline() -> None:
    root = Path(__file__).resolve().parents[2]
    policy = ReleasePolicy.from_yaml(root / "configs" / "release_policy.yaml")
    baseline = PerformanceBaseline.from_json(root / "configs" / "performance_baseline.json")
    simulator = RobotMissionSimulator(default_reconnaissance_mission())
    missions = [simulator.run(environment) for environment in policy.required_environments]
    metrics = {
        "p95_latency_ms": max(mission.metrics["p95_latency_ms"] for mission in missions),
        "cpu_percent": max(mission.metrics["cpu_percent"] for mission in missions),
        "memory_mb": max(mission.metrics["memory_mb"] for mission in missions),
        "mission_completion_seconds": max(mission.metrics["mission_completion_seconds"] for mission in missions),
    }

    decision = evaluate_release(
        policy,
        baseline,
        [SuiteResult("unit", True, 1), SuiteResult("sitl", True, 3), SuiteResult("performance", True, 1)],
        missions,
        metrics,
    )

    assert decision.approved is True
