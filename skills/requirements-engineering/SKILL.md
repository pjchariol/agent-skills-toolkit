---
name: requirements-engineering
description: Turn stakeholder needs into testable software requirements. Use to clarify scope, resolve ambiguities, prioritize requirements, or write acceptance criteria.
---

# Requirements Engineering

Make the intended behavior and the decisions still needed explicit before
design or implementation.

## Establish what is known

- Identify the actors, their goals, the source of each important request,
  and the relevant business or technical constraints. Separate confirmed
  requirements, preferences, assumptions, and open decisions.
- Find ambiguities that change observable behavior. Ask focused questions
  about such matters as eligibility, thresholds, timing, and failure
  behavior. Keep unresolved values open.
- Prioritize with evidence from stakeholder agreements, impact, and
  dependencies. State which requests are proposed or deferred when their
  priority has yet to be agreed.

Read [conflicts and acceptance](references/conflicts-and-acceptance.md) for
disputed requirements, quality targets, or changes that affect approved scope.

## Make requirements verifiable

1. Express each requirement as an observable outcome and include relevant
   conditions or limits. Keep optional implementation choices outside the
   requirement unless a stated constraint makes them mandatory.
2. Give acceptance criteria with an initial state, an action or trigger,
   and a result that can be checked. Include important boundary and failure
   cases. Mark criteria that depend on an unanswered question.
3. Keep a lightweight link from each important requirement to its source
   and acceptance check. On changes, revisit connected decisions and tests.

End with the agreed scope, the evidence needed for acceptance, and the
questions that still affect implementation.
