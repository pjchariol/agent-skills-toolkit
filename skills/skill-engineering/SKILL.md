---
name: skill-engineering
description: Design or improve reusable Agent Skills. Use to define triggers, scope instructions, choose supporting files, and verify discovery, behavior, and portability.
---

# Skill Engineering

Identify the user requests a skill should handle, the outcome it should
produce, and nearby requests that require different behavior.

## Define or revise the skill

- Check existing skills that may already cover the request. For a revision,
  compare the current skill with its source requirements and preserve
  decisions, guardrails, and edge cases that affect the outcome. Keep sensitive
  originals outside shared files and use synthetic examples.
- Write a description that names the tasks that should select the skill. Add
  an exclusion when a neighboring skill could otherwise be selected for the
  same request. Keep the workflow and recurring constraints in `SKILL.md`.
- Route conditional procedures to `references/` and say when to read each
  one. Add `assets/` for reusable output files and `scripts/` when an
  executable helper makes a repeatable operation more reliable. For a skill
  with several modes or a long source prompt, read the
  [resource design guide](references/resource-design.md).
- Preserve existing installation and invocation settings unless the task
  calls for changing them. Treat repository and external actions according
  to the user's actual permissions.

## Verify packaging and behavior

- Check the current Agent Skills specification and target assistant's
  documentation for the formats and features the skill uses. Check discovery,
  frontmatter, and resource paths in the relevant layout. Exercise any new
  helper with representative input and an expected failure case when applicable.
- Use a representative request in a fresh session without naming the skill to
  check automatic selection. Use a nearby request when skills overlap. Check
  the trace for activation and judge the output against specific criteria
  separately. Record which version, platform, and cases were actually tried.
