from __future__ import annotations

from dataclasses import dataclass

from mcverify.core.models import MissionResult, MissionStep


@dataclass(frozen=True)
class RobotMission:
    mission_id: str
    steps: list[MissionStep]
    safety_radius_meters: float
    expected_completion_seconds: float


class RobotMissionSimulator:
    def __init__(self, mission: RobotMission) -> None:
        self.mission = mission

    def run(self, environment: str, *, injected_latency_ms: float = 0, safety_offset: float = 0) -> MissionResult:
        step_duration = sum(step.expected_duration_seconds for step in self.mission.steps)
        completion_seconds = step_duration + injected_latency_ms / 100
        p95_latency_ms = 120 + injected_latency_ms
        safety_violations = 1 if safety_offset > self.mission.safety_radius_meters else 0
        success = safety_violations == 0 and completion_seconds <= self.mission.expected_completion_seconds * 1.15

        return MissionResult(
            mission_id=self.mission.mission_id,
            environment=environment,
            success=success,
            safety_violations=safety_violations,
            metrics={
                "p95_latency_ms": round(p95_latency_ms, 2),
                "mission_completion_seconds": round(completion_seconds, 2),
                "cpu_percent": 61 + injected_latency_ms / 10,
                "memory_mb": 430 + injected_latency_ms,
            },
            events=[
                f"{environment}: mission loaded",
                f"{environment}: navigation plan generated",
                f"{environment}: safety monitor armed",
                f"{environment}: mission completed" if success else f"{environment}: mission failed",
            ],
        )


def default_reconnaissance_mission() -> RobotMission:
    return RobotMission(
        mission_id="recon-grid-alpha",
        safety_radius_meters=2.0,
        expected_completion_seconds=42.0,
        steps=[
            MissionStep("boot autonomy stack", 4.0, "low"),
            MissionStep("load map and mission plan", 5.0, "medium"),
            MissionStep("navigate waypoint grid", 22.0, "high"),
            MissionStep("stream telemetry to cloud observer", 4.5, "medium"),
            MissionStep("return to safe standby", 3.0, "high"),
        ],
    )
