from __future__ import annotations

from dataclasses import dataclass

from mcverify.core.models import ReleaseDecision


@dataclass(frozen=True)
class FailureAnalysis:
    summary: str
    likely_root_causes: list[str]
    recommended_actions: list[str]


def analyze_failures(decision: ReleaseDecision) -> FailureAnalysis:
    if decision.approved:
        return FailureAnalysis(
            summary="Release candidate passed all configured verification gates.",
            likely_root_causes=[],
            recommended_actions=["Promote artifact to the next environment with normal monitoring."],
        )

    reason_text = " ".join(decision.reasons).lower()
    causes: list[str] = []
    actions: list[str] = []

    if "latency" in reason_text:
        causes.append("Autonomy or telemetry path may have introduced latency regression.")
        actions.append("Compare trace spans for navigation planning, sensor fusion, and cloud telemetry upload.")
    if "safety" in reason_text:
        causes.append("Safety monitor or planner boundary handling may be unstable.")
        actions.append("Replay SITL mission with expanded safety telemetry and boundary assertions.")
    if "suite failed" in reason_text:
        causes.append("Required verification suite failed or did not complete.")
        actions.append("Block promotion and inspect suite-level artifacts before rerun.")
    if not causes:
        causes.append("Release policy was not satisfied.")
        actions.append("Review gate reasons and update release owner triage notes.")

    return FailureAnalysis(
        summary="Release candidate failed one or more mission-critical gates.",
        likely_root_causes=causes,
        recommended_actions=actions,
    )
