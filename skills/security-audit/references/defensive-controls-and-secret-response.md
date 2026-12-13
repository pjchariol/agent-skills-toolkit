# Review defensive controls and credential exposure

## Assess controls at a trust boundary

Identify the asset, the authorized actors, and the operation that needs
protection. Trace the decision to the layer that owns it. Check whether that
layer applies the same policy consistently across the authorized artifacts
under review. Record the invariant, relevant code or configuration, and any
missing service policy or deployment setting that limits the finding.

Recommend remediation at the layer responsible for the policy. State how to
verify that the intended permissions work and that the defensive control
rejects unauthorized operations, using safe checks of the policy with
synthetic identities.

## Respond to a suspected credential exposure

Do not reproduce the credential in findings. Record the credential type,
locations, scope, possible exposure window, and who owns the response. Among
the authorized response options, prioritize containment and revocation or
rotation. Removing a value from the current source does not revoke it.

Coordinate replacement with service owners and verify that authorized
consumers still work and that the old credential is no longer valid. Review
available logs with the responsible team and record remaining uncertainty.
Address how the value entered the exposed surface and specify a check that
would prevent recurrence.
