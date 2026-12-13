---
name: database-engineering
description: Design, operate, or migrate a database. Use for implementing a known invariant on stored data, schema changes, constraints, transactions, indexes, and rollout or backfill plans. Skip conceptual or logical domain modeling alone.
---

# Database Engineering

Tie database decisions to the data invariant, workload, and operating
constraints. Identify the engine and version where they affect the plan.

## Establish the baseline

- Examine the existing schema, data profiles, query patterns, and
  application versions relevant to the change. Check nullable values,
  duplicates, relationships, or transaction boundaries when they matter.
- Keep cleanup rules tied to business meaning. Quarantine unresolved records
  or ask for a decision when merging or deleting would discard information.
- Select constraints, indexes, and transaction scopes based on the invariant
  or workload. Identify effects on writes, concurrency, and application
  compatibility. Qualify benefits that have yet to be measured.

Read [migration integrity](references/compatible-migrations-and-integrity.md)
for staged schema changes, backfills, or constraints on existing data.

## Plan the migration

Choose a sequence that keeps active readers and writers compatible. When
versions overlap, consider adding compatible structures, migrating or checking
data, switching behavior, and removing obsolete structures separately.
Plan how to prevent new invalid rows before enforcing a stricter constraint.

Define integrity checks using representative cases and data-level comparisons.
State the stop conditions and how to recover if a step fails. Distinguish
reverting application code from undoing schema or data changes. Keep
migrations at the planning stage unless the user authorizes execution.
