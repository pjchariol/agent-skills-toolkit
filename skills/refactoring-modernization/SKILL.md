---
name: refactoring-modernization
description: Plan or carry out safe refactoring and incremental modernization. Use to improve existing code or migrate components while preserving contracts and verifying behavior.
---

# Refactoring and Modernization

Identify why the change is needed and which behavior must survive it. Work
from the current system, constraints, and observable contracts.

## Establish the baseline

- Inspect the affected code, callers, supported environments, and existing
  tests. Identify public behavior such as return values, errors, data
  formats, output, and side effects.
- Distinguish required behavior, observed legacy behavior, and known defects.
  Put intentional behavior changes on a separate track so the structural
  change can be reviewed against its own goal.
- Add or propose characterization checks where coverage is thin. Verify the
  behavior before the first change and retain representative edge cases.

Read [characterization and cutover](references/characterization-and-cutover.md)
for code with thin test coverage or a migration that requires old and new paths
to coexist.

## Plan small, reversible steps

1. Choose a small step that improves the design or removes a migration
   dependency. State what moves, what stays compatible, and how to check it.
2. Keep structural changes focused. For a larger migration, decide whether
   old and new interfaces must coexist and define the conditions for
   retiring the old path. Account for data or deployment rollback when
   reverting code alone would be insufficient.
3. If the user requests a plan, stop after the plan. Otherwise, make only
   authorized changes and verify each coherent step before moving on.

Compare the result against the baseline, public contracts, and regression
checks. Record unresolved compatibility questions and verification that
still needs to run.
