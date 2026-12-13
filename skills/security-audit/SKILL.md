---
name: security-audit
description: Review code, configurations, and designs for defensive security findings. Use for trust boundaries, access controls, data exposure, and remediation planning.
---

# Defensive Security Audit

Establish the assets, trust boundaries, actors, and material consequences.
Keep the audit within the authorized artifacts and scope.

1. Inspect the relevant code, configuration, or design. Trace sensitive
   data and privileged actions to the controls that should protect them.
   Use redacted values in findings and avoid requesting live credentials.
2. Identify supported control gaps. Give the evidence and location, the
   prerequisite conditions, the potential consequence, and the degree of
   confidence. Distinguish confirmed exposure from missing evidence.
3. Recommend a narrowly scoped remediation and a defensive check that
   shows the control works. Prioritize according to impact and
   exposure. State what remains to verify.

Read [control review and response](references/defensive-controls-and-secret-response.md)
for access-boundary reviews or suspected credential exposure.

Keep verification focused on code inspection, configuration review, or safe
tests of the intended control. Exclude exploit construction, attack
replication, and autonomous offensive activity from the workflow.
