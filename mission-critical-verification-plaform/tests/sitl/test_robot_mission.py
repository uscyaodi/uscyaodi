from __future__ import annotations

import pytest

from mcverify.sim.robot_simulator import RobotMissionSimulator, default_reconnaissance_mission


pytestmark = [pytest.mark.sitl]


@pytest.mark.parametrize("environment", ["ci", "cloud-sim", "edge-container"])
def test_reconnaissance_mission_completes_in_required_environments(environment: str) -> None:
    simulator = RobotMissionSimulator(default_reconnaissance_mission())
    result = simulator.run(environment)

    assert result.success is True
    assert result.safety_violations == 0
    assert "mission completed" in result.events[-1]


def test_sitl_detects_safety_boundary_breach() -> None:
    simulator = RobotMissionSimulator(default_reconnaissance_mission())
    result = simulator.run("cloud-sim", safety_offset=3.0)

    assert result.success is False
    assert result.failure_signatures == ["MISSION_INCOMPLETE", "SAFETY_BOUNDARY_BREACH"]
