---
name: codebase-orientation
description: Map an unfamiliar or inherited codebase and trace its behavior. Use for onboarding, repository walkthroughs, or explaining existing features. Skip implementation, debugging, or review alone.
---

# Codebase Orientation

Help the user build a mental model of the system and find their way back to the
code. Match the depth and vocabulary to what they want to do next.

## Establish the scope

- Use the request and available project materials to identify the repositories,
  the user's goal, and the part of the system that matters. Establish what the
  user wants to explain, find, or change independently by the end. Inventory the
  evidence available for that goal and note missing sources. Ask only questions
  whose answers would change the scope, depth, or permissions.
- Default to read-only exploration. Obtain explicit approval before running
  builds, tests, project code, or experiments, or writing files. Check what an
  approved command will invoke and use an isolated environment when practical.
- Give a quick tour in one pass when the scope is small. For a deeper or
  multi-repository investigation, propose a sequence around the user's goals.
  When the user chooses a paced walkthrough, pause at agreed milestones.

Read the relevant guide when the request needs more depth.

- [System boundaries and data](references/system-boundaries.md) covers multiple
  repositories, external services, shared contracts, and data ownership.
- [Startup and runtime](references/startup-runtime.md) covers initialization,
  environment differences, delivery pipelines, and authorized experiments.
- [Guided onboarding](references/guided-onboarding.md) covers staged learning,
  multi-session progress, and checks for independent navigation or change.

## Build the map and trace a flow

1. Identify what the system does, who or what uses it, and its inputs and
   outputs. Use the README, build manifests, configuration, and tests as leads
   to find entry points and the files that establish component responsibilities.
2. Map the components that matter to the request. Explain each component's
   responsibility, the contract with its neighbors, and the dependencies that
   matter to the flow. Where repository, component, and deployment boundaries
   differ, show how they connect. Describe inaccessible components using the
   interfaces or calls you can see.
3. Trace one representative flow from its trigger through the actual
   implementation to its result. Follow meaningful calls, data transformations,
   state changes, and external interactions. Check routing, registration, or
   configuration when it determines which implementation is selected. Cite
   repository-relative paths and symbols, with line numbers when reliable.

Distinguish claims made in documentation, expectations expressed by tests,
behavior inferred from code and configuration, and behavior directly observed
during an authorized run. When sources disagree, cite both and explain what
would resolve the discrepancy. Report blocked portions and continue wherever
the available evidence supports a useful explanation. Attribute architectural
rationale to a source when one exists. Label inferred rationale and identify the
missing evidence needed to confirm it.

## Leave a navigation guide

End the walkthrough with a compact guide that links a feature to its entry
point, the key components and files to follow, and relevant tests when
available. Include open questions that materially affect the user's next step.
Keep any incidental issues brief and continue the orientation.

If the user expects to change a feature, point to the likely edit location and
the callers or downstream components it could affect. Identify the contract or
invariant to preserve and the specific tests to consult, if available. Flag any
impact that still depends on an unverified assumption. For a change across
boundaries, include any affected consumers, configuration, or migration and
deployment constraints that the evidence supports.

When the user's goal includes learning or independent navigation, offer one
concrete check, such as finding the entry point of a second feature or predicting
which component handles a change in input. Use their response to decide what
needs another explanation.
