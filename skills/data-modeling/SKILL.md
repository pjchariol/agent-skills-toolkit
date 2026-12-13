---
name: data-modeling
description: Create or revise a conceptual or logical business data model with entities, relationships, identities, and cardinalities. Use when the requested outcome is a domain model or when the business rules themselves need modeling. Skip migration-only requests where the rule is already given.
---

# Data Modeling

Represent the domain's meaning and constraints. Start with the information
the system needs to preserve and the questions it must answer.

## Establish the domain rules

- Identify entities, events, and relationships. Derive cardinality and
  optionality from the stated rules. Mark missing rules that affect the model,
  such as whether an assignment can overlap or a record can be deleted.
- Separate stable identifiers from editable labels. Represent a relationship
  as its own record when it has attributes, a lifecycle, or a history.
- Distinguish current state from historical facts. Define what can be
  changed, what must remain attributable, and what happens on deletion.

Read [identity and history](references/identity-and-history.md) when business
rules involve time, optional relationships, or records that must remain
attributable after changes.

## Validate the model

Sketch the conceptual model before choosing storage or implementation
details. When a logical schema is requested, derive keys, relationships,
and constraints from the domain rules. Identify where a rule must be enforced
and whether it can be enforced by the proposed model alone.

Walk through concrete cases to check valid and invalid states, history, and
the questions the user needs to answer. Keep unresolved business rules visible
and explain what would change if the user resolves them differently.
