from __future__ import annotations

from mcverify.core.config import PerformanceBaseline, ReleasePolicy
from mcverify.core.models import GateStatus, MissionResult, ReleaseDecision, SuiteResult


def evaluate_release(
    policy: ReleasePolicy,
    baseline: PerformanceBaseline,
    suite_results: list[SuiteResult],
    mission_results: list[MissionResult],
    current_metrics: dict[str, float],
) -> ReleaseDecision:
    reasons: list[str] = []
    suites_by_name = {suite.name: suite for suite in suite_results}

    for required_suite in policy.required_suites:
        suite = suites_by_name.get(required_suite)
        if not suite:
            reasons.append(f"Missing required suite: {required_suite}")
        elif not suite.passed:
            reasons.append(f"Required suite failed: {required_suite}")

    if mission_results:
        success_rate = sum(1 for result in mission_results if result.success) / len(mission_results)
        if success_rate < policy.minimum_mission_success_rate:
            reasons.append(f"Mission success rate {success_rate:.2f} is below required threshold")

    safety_violations = sum(result.safety_violations for result in mission_results)
    if safety_violations > policy.maximum_safety_violations:
        reasons.append(f"Safety violations exceeded limit: {safety_violations}")

    critical_failures = sum(len(result.failure_signatures) for result in mission_results)
    if critical_failures > policy.maximum_critical_failures:
        reasons.append(f"Critical failure signatures exceeded limit: {critical_failures}")

    reasons.extend(_evaluate_performance_budgets(policy, baseline, current_metrics))

    return ReleaseDecision(
        status=GateStatus.PASS if not reasons else GateStatus.FAIL,
        reasons=reasons,
        suite_results=suite_results,
        mission_results=mission_results,
        metrics=current_metrics,
    )


def _evaluate_performance_budgets(
    policy: ReleasePolicy, baseline: PerformanceBaseline, current_metrics: dict[str, float]
) -> list[str]:
    reasons: list[str] = []
    for metric_name, current_value in current_metrics.items():
        budget = policy.performance_budgets.get(metric_name)
        if budget is not None and current_value > budget:
            reasons.append(f"{metric_name}={current_value:.2f} exceeds release budget {budget:.2f}")

        baseline_value = baseline.metrics.get(metric_name)
        allowed_regression = baseline.allowed_regression_percent.get(metric_name)
        if baseline_value is None or allowed_regression is None:
            continue
        max_allowed = baseline_value * (1 + allowed_regression / 100)
        if current_value > max_allowed:
            reasons.append(
                f"{metric_name}={current_value:.2f} regressed more than {allowed_regression:.1f}% "
                f"from baseline {baseline_value:.2f}"
            )
    return reasons
