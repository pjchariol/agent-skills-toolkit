# Migrate active configuration

## Establish ownership and precedence

Trace the active value to its file, profile, environment override, or managed
setting. For a symlink, identify both the link and the target and decide which
is meant to change. Note differences between interactive sessions, automated
jobs, and services when they read different startup files.

For shared dotfiles, keep installable defaults separate from machine-local
overrides and private values. Check what would enter the shared repository
before suggesting a commit. Preserve settings outside the migration's scope.

## Switch and verify

Record the old and new paths, required permissions, and anything needed to
restore a usable session. Give each meaningful step its expected effect and
a check that would detect the wrong target or wrong precedence. Keep a
working session available when the change could affect startup or access.

After switching, check the actual value and exercise the affected behavior in
a fresh session or relevant process. Where persistence matters, describe how
to verify it after a reload or authorized restart. Record what was observed,
including checks that still require a restart or a different user context.
