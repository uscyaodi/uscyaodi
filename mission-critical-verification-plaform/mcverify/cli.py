from __future__ import annotations

import argparse

from mcverify.core.config import PerformanceBaseline, ReleasePolicy
from mcverify.core.orchestrator import run_release_verification


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Mission-critical release verification runner")
    subcommands = parser.add_subparsers(dest="command", required=True)
    run_release = subcommands.add_parser("run-release", help="Run release verification and write reports")
    run_release.add_argument("--policy", required=True, help="Path to release policy YAML")
    run_release.add_argument("--baseline", required=True, help="Path to performance baseline JSON")
    run_release.add_argument("--out", default="reports", help="Output report directory")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.command == "run-release":
        policy = ReleasePolicy.from_yaml(args.policy)
        baseline = PerformanceBaseline.from_json(args.baseline)
        artifacts = run_release_verification(policy, baseline, args.out)
        for artifact_type, path in artifacts.items():
            print(f"{artifact_type}: {path}")
        return 0
    raise ValueError(f"Unknown command: {args.command}")


if __name__ == "__main__":
    raise SystemExit(main())
