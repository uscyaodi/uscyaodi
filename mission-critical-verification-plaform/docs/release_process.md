# Release Process

1. Build the candidate artifact in CI.
2. Run unit verification for fast feedback.
3. Launch containerized SITL validation.
4. Compare performance results against the approved baseline.
5. Evaluate release policy.
6. Publish reports and block promotion if any gate fails.

## Go/No-Go Criteria

- All required suites pass.
- Mission success rate meets the configured threshold.
- Safety violations remain at zero.
- Performance budgets and regression thresholds are respected.
- Failure analysis contains no unresolved critical signature.

## Operational Notes

For a real mission-critical platform, release ownership should be explicit:
quality lead, software owner, safety reviewer, and deployment owner. A gate
failure should create a triage item with logs, metrics, mission replay data,
and the release report attached.
