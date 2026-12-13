---
name: code-review
description: Review code or proposed changes for defects, regressions, broken contracts, and missing test coverage. Use for pull requests, diffs, branch reviews, or an explicit audit of existing code.
---

# Code Review

Evaluate the code against the project's requirements and identify actionable
findings. Default to reviewing and reporting. Apply changes only when authorized.

## Establish the comparison

- Identify the review scope, the intended change, and the relevant contracts.
  For a diff, locate the base and candidate before attributing a regression.
  If the baseline is unavailable, report what can be established and qualify
  any claim about when the issue appeared.
- Read changed code and the callers, contracts, or tests it affects. Prioritize
  concrete behavior, compatibility, and failure cases. Use project conventions
  and requirements to distinguish defects from optional improvements.
- Inspect tests against the intended behavior. When a test changes with the
  implementation, check whether the new assertion preserves the contract.
  Existing passing tests can leave affected inputs or execution paths uncovered.

## Validate and classify findings

1. For each candidate finding, trace a specific input, state, or call path to
   its consequence. Compare the same case against the baseline when available.
2. Attribute the issue to the change when the evidence shows it was introduced
   or made worse. For a diff review, mention relevant pre-existing issues
   separately and explain whether they affect the change being reviewed.
3. Distinguish impact, confidence, and repair priority. Explain the condition
   under which a defect matters and cite the evidence. When a claim needs
   more verification, state what is missing. Report test results only for
   checks actually run.

Read [audit scope and follow-up](references/audit-scope-and-follow-up.md)
for broad reviews of existing code or reviews after corrections.

## Deliver the review

Lead with actionable findings, ordered by their impact on the change. For each
finding, identify the file and line or symbol, describe the scenario and its
consequence, and suggest a focused correction or test. Combine observations
that describe the same underlying defect.

If there are no actionable findings, say so and mention any material gaps in
coverage. Keep optional improvements and pre-existing concerns distinct from
the findings that determine whether the change is ready.
