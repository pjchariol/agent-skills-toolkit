---
name: home-lab
description: Design, maintain, or troubleshoot a home lab or self-hosted service. Use for host and service inventory, local DNS and connectivity, storage, backups, and recovery planning.
---

# Home Lab

Design for the services and people that depend on the lab. Start with
available hosts, storage, network boundaries, and the user's tolerance for
maintenance and downtime.

## Plan the service

- Map dependencies, data locations, and how users or administrators
  should reach the service. Identify which access must remain local and
  which credentials or settings need separate handling.
- Prefer a topology the user can maintain. Record single points of
  failure, dependencies needed at restart, and the checks that would show
  the service is healthy. Keep any changes inside the authorized lab.
- Plan backups from the tolerated data loss and recovery time. Include the
  data, configuration, and recovery prerequisites. Record which hardware
  failures each copy can survive and keep important copies on independent
  storage.

Read [lab maintenance and restore](references/maintenance-and-restore.md) for
changes that could break management access or for recovery across hosts,
services, or storage.

Read [network and DNS diagnosis](references/network-and-dns-diagnosis.md) when
a service works for some clients or when its name and address behave
differently.

## Prove recoverability

Plan or perform an authorized restore to a separate location. Check that
the restored data is readable, the service can use it, and the measured
recovery time meets the goal. Keep production data intact during a practice
restore. State which failure scenarios remain unsupported or untested.
