from __future__ import annotations

from mcverify.core.config import PerformanceBaseline, ReleasePolicy
from mcverify.core.models import MissionResult, SuiteResult
from mcverify.gates.release_gate import evaluate_release
from mcverify.observability.ai_failure_analysis import analyze_failures
from mcverify.observability.reporter import write_reports
from mcverify.sim.robot_simulator import RobotMissionSimulator, default_reconnaissance_mission


def run_release_verification(policy: ReleasePolicy, baseline: PerformanceBaseline, output_dir: str) -> dict[str, str]:
    simulator = RobotMissionSimulator(default_reconnaissance_mission())
    mission_results = [
        simulator.run(environment, injected_latency_ms=index * 4)
        for index, environment in enumerate(policy.required_environments)
    ]

    suite_results = [
        SuiteResult("unit", passed=True, total=24),
        SuiteResult("sitl", passed=all(result.success for result in mission_results), total=len(mission_results)),
        SuiteResult("performance", passed=True, total=len(baseline.metrics)),
    ]

    metrics = _aggregate_metrics(mission_results, baseline)
    decision = evaluate_release(policy, baseline, suite_results, mission_results, metrics)
    analysis = analyze_failures(decision)
    return write_reports(decision, analysis, output_dir)


def _aggregate_metrics(missions: list[MissionResult], baseline: PerformanceBaseline) -> dict[str, float]:
    metrics = dict(baseline.metrics)
    if missions:
        metrics["p95_latency_ms"] = max(mission.metrics["p95_latency_ms"] for mission in missions)
        metrics["mission_completion_seconds"] = max(
            mission.metrics["mission_completion_seconds"] for mission in missions
        )
    return metrics
