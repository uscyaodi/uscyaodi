from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


@dataclass(frozen=True)
class ReleasePolicy:
    name: str
    required_suites: list[str]
    minimum_mission_success_rate: float
    maximum_safety_violations: int
    maximum_critical_failures: int
    performance_budgets: dict[str, float]
    required_environments: list[str]

    @classmethod
    def from_yaml(cls, path: str | Path) -> "ReleasePolicy":
        raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
        release = raw["release"]
        return cls(
            name=release["name"],
            required_suites=list(release["required_suites"]),
            minimum_mission_success_rate=float(release["minimum_mission_success_rate"]),
            maximum_safety_violations=int(release["maximum_safety_violations"]),
            maximum_critical_failures=int(release["maximum_critical_failures"]),
            performance_budgets={key: float(value) for key, value in release["performance_budgets"].items()},
            required_environments=list(release["required_environments"]),
        )


@dataclass(frozen=True)
class PerformanceBaseline:
    build_id: str
    metrics: dict[str, float]
    allowed_regression_percent: dict[str, float]

    @classmethod
    def from_json(cls, path: str | Path) -> "PerformanceBaseline":
        raw: dict[str, Any] = json.loads(Path(path).read_text(encoding="utf-8"))
        return cls(
            build_id=raw["build_id"],
            metrics={key: float(value) for key, value in raw["metrics"].items()},
            allowed_regression_percent={
                key: float(value) for key, value in raw["allowed_regression_percent"].items()
            },
        )
