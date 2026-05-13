# Architecture

The framework is organized around release confidence rather than individual
test scripts.

```text
Release candidate
  -> suites: unit, SITL, performance
  -> telemetry and mission metrics
  -> release policy evaluation
  -> AI-assisted failure analysis
  -> reports and promotion decision
```

## Design Principles

- Keep tests readable and focused on business or mission risk.
- Put shared automation mechanics in framework modules.
- Treat performance baselines as versioned release artifacts.
- Make release gates deterministic and auditable.
- Generate artifacts that an engineering lead can use in triage.

## Extension Points

- Replace the local simulator with a real SITL stack.
- Add HITL adapters for hardware bench scheduling.
- Publish metrics to Prometheus, Datadog, or CloudWatch.
- Attach report artifacts to CI runs.
- Add model-backed failure analysis while preserving deterministic fallback
  rules for regulated environments.
