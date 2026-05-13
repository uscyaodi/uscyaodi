from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from mcverify.core.models import ReleaseDecision
from mcverify.observability.ai_failure_analysis import FailureAnalysis


def write_reports(decision: ReleaseDecision, analysis: FailureAnalysis, output_dir: str | Path) -> dict[str, str]:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    json_path = out / "release_report.json"
    markdown_path = out / "release_report.md"

    payload = {
        "decision": asdict(decision),
        "failure_analysis": asdict(analysis),
    }
    json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    markdown_path.write_text(_to_markdown(decision, analysis), encoding="utf-8")
    return {"json": str(json_path), "markdown": str(markdown_path)}


def _to_markdown(decision: ReleaseDecision, analysis: FailureAnalysis) -> str:
    lines = [
        "# Release Verification Report",
        "",
        f"Status: **{decision.status.value}**",
        "",
        "## Gate Reasons",
    ]
    lines.extend(f"- {reason}" for reason in decision.reasons or ["No blocking gate reasons."])
    lines.extend(
        [
            "",
            "## Metrics",
            *[f"- {name}: {value}" for name, value in sorted(decision.metrics.items())],
            "",
            "## AI-Assisted Failure Analysis",
            analysis.summary,
            "",
            "## Recommended Actions",
            *[f"- {action}" for action in analysis.recommended_actions],
            "",
            "## Mission Results",
        ]
    )
    for mission in decision.mission_results:
        lines.append(
            f"- {mission.environment}: success={mission.success}, "
            f"safety_violations={mission.safety_violations}, signatures={mission.failure_signatures}"
        )
    lines.append("")
    return "\n".join(lines)
