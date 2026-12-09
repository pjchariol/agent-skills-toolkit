# Agent Skills Toolkit

[Lire en français](README.fr.md)

Agent Skills Toolkit is a project to develop reusable [Agent Skills](https://agentskills.io/)
for structured learning, software engineering, and project work.

The project explores how to turn repeatable methods into skills with clear
responsibilities, load supporting material when needed, and evaluate how those
skills behave across compatible assistants.

## Current pilot

[Codebase Orientation](skills/codebase-orientation/SKILL.md) helps developers
understand an unfamiliar codebase. It maps the relevant components, traces a
representative flow through the source, and leaves a guide for navigating the
code. Exploration is read-only by default.

The [evaluation guide](evals/codebase-orientation/README.md) explains how to
try the pilot with Codex CLI. It includes a fictional project and cases for
automatic selection in French and English, an edit-only request, and
orientation before a planned change.

Public examples and test cases use fictional or sanitized material.
Keep source prompts, personal settings, and raw evaluation transcripts outside
the repository.
