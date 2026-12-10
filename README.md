# Agent Skills Toolkit

[Lire en français](README.fr.md)

Agent Skills Toolkit is a project to develop reusable [Agent Skills](https://agentskills.io/)
for structured learning, software engineering, and project work.

The project explores how to turn repeatable methods into skills with clear
responsibilities, load supporting material when needed, and evaluate how those
skills behave across compatible assistants.

See the [installation guide](docs/installation/README.md) for product-specific
steps and compatibility status.

## Current pilots

[Codebase Orientation](skills/codebase-orientation/SKILL.md) helps developers
understand an unfamiliar codebase. It maps the relevant components, traces a
representative flow through the source, and leaves a guide for navigating the
code. Exploration is read-only by default.

The [evaluation guide](evals/codebase-orientation/README.md) explains how to
try the pilot with Codex CLI. It includes a fictional project and cases for
automatic selection in French and English, an edit-only request, and
orientation before a planned change.

[Debugging](skills/debugging/SKILL.md) helps investigate unexpected behavior,
check competing explanations, and verify a proposed fix. Its
[evaluation guide](evals/debugging/README.md) uses an ordering regression to
test diagnosis in French and English and checks routing between the two skills.

[Code Review](skills/code-review/SKILL.md) evaluates a diff against the intended
change and reports actionable findings. Its
[evaluation guide](evals/code-review/README.md) checks whether the reviewer can
distinguish an introduced regression from a pre-existing issue.

The [skill composition evaluation](evals/skill-composition/README.md) checks
how the skills are selected when a request combines multiple tasks.

Public examples and test cases use fictional or sanitized material.
Keep source prompts, personal settings, and raw evaluation transcripts outside
the repository.

## Run the checks locally

From the repository root, create a virtual environment with Python 3.11 or later
and install the check dependencies.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r scripts/requirements-checks.txt
```

Run the same checks as GitHub Actions before committing.

```sh
.venv/bin/python -B scripts/check.py
```

The checks validate skill metadata, local Markdown link targets and bilingual
README links, and run the fictional project's unit tests. Use the evaluation
guide for Codex behavior trials.
