---
name: debugging
description: Diagnose an observed software failure or unexpected behavior. Use for failing tests, build or runtime errors, regressions, and incorrect results when the user wants to find the cause or verify a fix.
---

# Debugging

Explain how the observed failure arises and establish what would show that a
correction works. Match the investigation to the impact and the evidence at hand.

## Capture the failure

- State the expected behavior, the observed behavior, and the smallest known
  input or condition that exposes the difference. Read available code, tests,
  and redacted logs before asking for missing details that change the next step.
- Establish the baseline before changing anything. Record relevant versions,
  configuration, or recent changes when they affect the result. In a Git
  workspace, inspect the relevant working changes and preserve them.
- When authorized and safe, reproduce the same failure with the smallest
  representative input in an isolated environment. Keep inputs and conditions
  comparable. For intermittent failures, record what was tried and the conditions
  under which the failure did or did not appear. Continue from the available
  evidence when reproduction is unavailable.

## Test competing explanations

1. Trace the failure from the visible symptom to the first state or decision
   that diverges from the expected behavior. Cite the code, test, or observation
   that supports each important link.
2. If the cause is unclear, identify the plausible alternatives and the result
   each predicts. Choose a focused check that can distinguish them or eliminate
   several at once. Prefer checks with low cost and few side effects.
3. Update the diagnosis after each dependent check. Explain what the evidence
   establishes, which hypotheses it rules out, and what is still uncertain.
   Confirm a cause only when the evidence connects it to the original symptom.

Read [investigation and recovery](references/investigation-and-recovery.md)
for intermittent failures, interacting faults, or unsuccessful changes.

## Propose and verify a correction

- Recommend a targeted correction that addresses the identified mechanism.
  Describe any temporary workaround and its limits separately. If the cause
  remains uncertain, give the strongest hypothesis, the evidence still needed,
  and the next useful check.
- Follow the agreed collaboration mode. When applying a fix is authorized,
  change one logical cause at a time and preserve unrelated work. Before a
  risky or hard-to-reverse change, explain its effects and rollback options and
  get approval. When a change fails, inspect the new evidence before trying
  another fix and account for temporary changes before reusing the baseline.
- Rerun the original failing case and check the expected functional result. Use
  or propose a focused regression test that fails on the original behavior and
  passes with the correction. Run relevant neighboring tests when authorized.
  When advising only, describe the steps that would verify the proposed fix.

Close with the established or suspected cause, the correction proposed or
applied, and which checks passed, failed, or remain unrun.
