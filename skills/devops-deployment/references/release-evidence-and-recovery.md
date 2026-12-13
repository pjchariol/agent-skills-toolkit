# Follow the release and recovery evidence

## Track the artifact across environments

Identify the source revision and the exact version or digest that passed
build and verification. When practical, promote that artifact between
environments and track environment-specific configuration separately. If an
environment requires rebuilding, identify what differs and where the
resulting artifact is tested.

Record which checks establish startup, readiness for traffic, and recovery.
Also check a user-facing operation and relevant errors, latency, or job
backlog when they determine whether to continue.

## Handle shared data deliberately

Identify which application versions and workers can still read or write
during a rollout. Check compatibility in both directions where coexistence
requires it. Schedule data backfills or contract removal around the time
the old version and lagging consumers can safely disappear.

Define the measured conditions for holding, continuing, or stopping a
rollout. If the application can be rolled back while changed data remains,
state what the older version will observe. When a migration crosses a
point that prevents returning to the prior version, identify the separate
data recovery or roll-forward path and the evidence that makes it usable.
