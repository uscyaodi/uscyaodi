from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class GateStatus(str, Enum):
    PASS = "PASS"
    FAIL = "FAIL"
    WARN = "WARN"


@dataclass(frozen=True)
class Metric:
    name: str
    value: float
    unit: str


@dataclass(frozen=True)
class MissionStep:
    name: str
    expected_duration_seconds: float
    risk_level: str = "medium"


@dataclass
class MissionResult:
    mission_id: str
    environment: str
    success: bool
    safety_violations: int
    metrics: dict[str, float]
    events: list[str] = field(default_factory=list)

    @property
    def failure_signatures(self) -> list[str]:
        signatures: list[str] = []
        if not self.success:
            signatures.append("MISSION_INCOMPLETE")
        if self.safety_violations:
            signatures.append("SAFETY_BOUNDARY_BREACH")
        if self.metrics.get("p95_latency_ms", 0) > 160:
            signatures.append("LATENCY_REGRESSION")
        return signatures


@dataclass(frozen=True)
class SuiteResult:
    name: str
    passed: bool
    total: int
    failed: int = 0
    skipped: int = 0
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class ReleaseDecision:
    status: GateStatus
    reasons: list[str]
    suite_results: list[SuiteResult]
    mission_results: list[MissionResult]
    metrics: dict[str, float]

    @property
    def approved(self) -> bool:
        return self.status == GateStatus.PASS
