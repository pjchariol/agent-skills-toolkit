# Agent instructions

## Skills and documentation

- Put each skill in `skills/<name>/SKILL.md`. Give it a clear trigger,
  a distinct responsibility, and instructions that work on their own.
- Keep private source prompts, personal data, credentials, and raw
  evaluation traces outside this repository. Use fictional examples.
- Update both root README catalogs when adding or renaming a skill.
  Link to the matching evaluation guide in each language when one exists.
  Distinguish documented platform support from behavior actually tested.

## Validation and Git

- The shared local and CI checks are documented in the
  [README](README.md#run-the-checks-locally). Leave the local checks to
  the maintainer unless asked to run them.
- Keep behavioral trials separate from the deterministic checks. Use
  representative cases and report which results were actually observed.
- Preserve unrelated changes. Group changes into coherent commits and
  suggest a message after reviewing the scope. The maintainer performs
  commits, pushes, and releases.
