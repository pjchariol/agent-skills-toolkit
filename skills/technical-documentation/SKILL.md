---
name: technical-documentation
description: Draft or update a README, quickstart, or reference from code, configuration, and tests. Use when documenting a project or reconciling its actual behavior with existing docs.
---

# Technical Documentation

Help a particular reader complete a task or find an authoritative answer.
Identify the intended audience, its starting point, and what it should be
able to do after reading.

## Establish the facts

- Inspect the relevant code, configuration, tests, and existing documentation
  before describing behavior. Identify the source for each important command,
  default, prerequisite, and limitation.
- Resolve discrepancies using the available evidence and state what still
  needs verification. Distinguish current behavior, intended behavior, and
  examples. Verify links and examples when authorized.
- Use safe, generic examples and omit private paths, credentials, or other
  sensitive data from shareable material.

Read [documentation by reader task](references/documentation-by-reader-task.md)
for a documentation set, an interface reference, or material maintained in
multiple languages.

## Write and verify

1. Choose the format that supports the reader's task. A quickstart should
   lead to a first successful result. A reference should answer targeted
   questions with precise options, defaults, and examples.
2. Put shared instructions in one maintained location and link to them from
   other documents. Preserve useful information from existing material and
   check navigation when reorganizing files.
3. Use a short example with prerequisites and an observable outcome. Record
   which commands or examples were actually checked and label any remaining
   assumptions. In a quickstart, mark unresolved setup details that could
   change whether the reader can run or reach the service.

Respect the requested deliverable. A draft or documentation audit can be
returned without changing the project. Make only authorized file changes.
