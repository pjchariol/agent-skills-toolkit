# Investigate uncertain failures

## Preserve the conditions that matter

Reduce an ordinary failing case one factor at a time. Preserve the inputs,
configuration, dependencies, or timing that distinguish failure from success.
For intermittent behavior, compare successful and failed observations under
comparable conditions and locate the earliest meaningful divergence. One
successful run establishes only what happened in that run.

Choose a diagnostic that answers the current question. A stack trace shows
where an error surfaced. A targeted assertion or state snapshot can show where
the relevant state first became invalid. Use sanitized evidence. If a run is
unavailable, cite the code that supports the diagnosis and state what
observation would settle it.

## Reassess after an unsuccessful change

Compare the original symptom, the new result, and the effect the change was
expected to have. Determine whether the new evidence weakens the hypothesis,
exposes a second fault, or leaves the result inconclusive. Record temporary
changes before using a new baseline and agree on what to restore without
overwriting unrelated work.

When problems interact, identify which fault creates the original symptom and
which prevents diagnosis or repair. Address prerequisites within the agreed
scope. Keep independent issues for separate follow-up.

If the cause remains unresolved, leave the confirmed conditions, checks
already tried, remaining temporary changes, and the next discriminating
observation.
