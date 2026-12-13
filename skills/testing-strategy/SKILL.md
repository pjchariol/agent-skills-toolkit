---
name: testing-strategy
description: Design a risk-based test strategy for a feature or system. Use to prioritize behaviors, choose test levels, set up test data, or define regression coverage.
---

# Testing Strategy

Build a test plan around the behaviors that matter and the failures the team
needs to catch. Use requirements, contracts, changes, and known defects as
inputs. Record important assumptions when requirements are unclear.

## Prioritize the risks

- Identify what could fail and the effect on users, data, or dependent
  components. Focus the deepest checks on consequential or likely failures.
- For each priority risk, state the behavior to exercise, its inputs or
  setup, and the observable result that distinguishes success from failure.
  Tie that result to a contract, requirement, or independent check. Cover
  boundaries, retries, and error paths where they change the outcome.
- Prefer the smallest test boundary that exercises the risk. Use isolated
  tests for deterministic rules, integration tests for interactions and
  persistence, and a few system tests for essential cross-component journeys.

Read [reliable test design](references/test-evidence-and-repeatability.md)
when expected results are difficult to establish, tests are unstable, or the
suite needs to be split across CI stages.

## Make the plan executable

Choose representative data and isolate side effects. Simulate dependencies
where control is useful and include real or representative integration
coverage where the dependency itself carries the risk.

Order the checks within the time and environment available. Identify what
should run on each change and what belongs in a slower suite. For a bug fix,
propose a regression test that fails for the original reason and passes
after the correction. Track behavior coverage separately from line coverage.

Report the tests proposed, implemented, and actually run separately. Call
out the important risks that still lack coverage.
