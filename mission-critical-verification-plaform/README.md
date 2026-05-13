# Mission Critical Verification Platform

Python-based automation and verification framework that demonstrates how a
defense, aerospace, or robotics software platform can validate release
candidates across CI/CD, cloud environments, simulated robot workflows,
performance baselines, release gates, observability reports, and failure
analysis.

The folder name intentionally follows the requested project name:
`mission-critical-verification-plaform`.

## What This Demonstrates

- Automated verification suites at scale with `pytest` markers
- CI/CD release gates driven by machine-readable policy
- Python automation tooling with typed domain models
- Containerized test environments with Docker Compose
- Performance baseline validation
- Simulated SITL/HITL-style robot mission validation
- Observability dashboards and JSON/Markdown reports
- AI-assisted failure analysis using deterministic local heuristics
- Engineering documentation for architecture and release operations

## Architecture

```text
configs/
  release_policy.yaml      # Release gate thresholds and required suites
  performance_baseline.json

mcverify/
  core/                    # Config, models, orchestration
  sim/                     # Robot mission simulation
  gates/                   # Release policy evaluation
  observability/           # Reports, metrics, failure analysis

tests/
  unit/                    # Fast model and gate checks
  sitl/                    # Simulated robot workflow validation
  performance/             # Baseline regression checks

docs/
  architecture.md
  release_process.md

.github/workflows/
  verification.yml         # CI pipeline example
```

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -q
```

Run the release verification command:

```powershell
python -m mcverify.cli run-release `
  --policy configs/release_policy.yaml `
  --baseline configs/performance_baseline.json `
  --out reports
```

The command writes:

- `reports/release_report.json`
- `reports/release_report.md`

## Test Strategy

```text
Pull Request
  -> unit checks
  -> SITL mission simulation
  -> performance baseline comparison
  -> release gate decision
  -> reports and failure analysis artifacts
```

In a real program, this demo would connect to cloud test environments, hardware
benches, telemetry streams, artifact registries, and deployment platforms. Here,
those dependencies are simulated so the project is safe to run locally while
still showing architecture depth.

## Useful Commands

```powershell
python -m pytest -m unit -q
python -m pytest -m sitl -q
python -m pytest -m performance -q
python -m pytest --html=reports/pytest.html --self-contained-html
docker compose up --build verification
```

## Release Gate Example

A release is approved only when:

- required suites pass
- mission success rate meets threshold
- safety violations are zero
- latency and CPU remain within baseline budgets
- no critical failure signatures are detected

This gives an interview-ready story around quality architecture, risk-based
validation, and release governance.
