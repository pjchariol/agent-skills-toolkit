---
name: system-configuration
description: Plan, install, or change software and system settings safely. Use to inventory an environment, migrate a configuration, or define verification and rollback before a change.
---

# System Configuration

Establish what the user wants to change, what must remain working, and
which machine, account, or environment is in scope.

## Inspect before changing

- Identify the OS, relevant versions, installation method, and active
  configuration. Check precedence, ownership, symlink targets, and local
  modifications when they affect the outcome. Avoid exposing secrets.
- Compare the current state with the proposed state. Preserve existing
  settings or user changes that the new configuration does not replace.
  Consult the official instructions for the applicable version where needed.
- Identify what must be backed up and how it can be restored, including
  metadata, service access, or a previous target. Distinguish a proposed
  recovery method from one that has been verified.

Read [configuration migrations](references/configuration-migrations.md) for
dotfiles, symlink changes, or settings that may take effect in more than one
context.

## Plan and verify the change

Break the change into steps with an expected result and a check for each
important effect. Use the least privilege necessary. Follow the agreed
authorization before installing software or modifying files, services, or
access. When the request is for a plan, stop at planning.

Verify the active configuration and the behavior it was meant to change.
State which checks were run, what still needs verification, and how to return
to the earlier working state if the change fails.
