---
name: devops-deployment
description: Plan or review an application rollout and recovery. Use for release readiness, deployment sequencing, health checks, compatibility, and rollback decisions.
---

# DevOps Deployment

Make the rollout verifiable and recoverable for the application's actual
environment and availability needs.

## Prepare the release

- Identify the artifact, version, dependencies, configuration changes,
  and environments. Check what the pipeline has already verified and
  which release prerequisites still need evidence.
- Identify compatibility between old and new instances, especially for
  schemas, APIs, configuration, and messages. Sequence changes so the
  versions that must coexist can use the same interfaces and data.
- Choose the simplest rollout strategy that meets the availability
  constraint. Define the preflight, release checks, observable success
  criteria, and a stopping condition.

Read [release evidence and
recovery](references/release-evidence-and-recovery.md) for pipelines promoting
artifacts between environments or rollouts that change shared data.

## Plan recovery before rollout

State how to halt the rollout, return traffic or execution to the previous
version, and verify recovery. Distinguish application rollback from schema
or data recovery. Mark irreversible changes and set their prerequisites
before scheduling them.

For a plan, give ordered steps and checkpoints. Apply releases, service
restarts, migrations, or changes to live infrastructure only when the
user authorizes the action for that environment.
