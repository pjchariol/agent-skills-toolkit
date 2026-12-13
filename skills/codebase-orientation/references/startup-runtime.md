# Startup and runtime

## Trace startup to readiness

- Find what starts each relevant process from manifests, service definitions,
  launch scripts, or container configuration. Follow configuration loading,
  assembly of dependencies, route or worker registration, and the connections
  needed for the feature. Include background tasks when they are part of the
  flow the user is trying to understand.
- Identify what the service requires before accepting work. Check whether a
  launch dependency only starts another process or waits for a readiness
  condition. When the service starts but its readiness is unverified, say what
  check or configuration would establish readiness.
- Compare the environments relevant to the request. Identify which runtime
  version, profile, dependency, or override changes behavior. Refer to
  environment variables by name and omit secret values. Describe absent
  deployment configuration as a gap in the evidence.

## Follow delivery when it explains the system

Trace the repository's declared build and CI steps to the artifact or image, the
deployment target, and any migrations or health checks that affect the outcome.
Point to the source of each step. Use run records or authorized observations to
establish what was actually deployed.

## Design an authorized experiment

State the question, what result would distinguish the plausible explanations,
the command or temporary edit, and what it can touch. Inspect invoked scripts
for writes, network calls, or migrations. Prefer synthetic input and an
isolated environment. Obtain authorization for the specified execution and any
writes, and agree on how to handle temporary changes.

Start with the smallest observation that can answer the question, such as a
targeted test or a read-only trace already available. Record the environment,
conditions, and observed result separately from the expected behavior. When a
run is unavailable, cite the relevant branch and assertion and describe what
the run could confirm.
