---
name: software-architecture
description: Design or evolve software architecture by comparing options against requirements. Use for component boundaries, system tradeoffs, integration flows, and architecture decisions.
---

# Software Architecture

Make a design decision that is justified by the system's goals, constraints,
and operating conditions.

## Frame the decision

- Identify stakeholders, system boundaries, and the requirements that drive
  the design. Use the relevant quality goals, such as reliability, latency,
  maintainability, or operational effort. Distinguish constraints from
  assumptions that can still be tested.
- Consider the existing system and deployment context when present. Name
  which components own key responsibilities and data. Identify external
  dependencies and the contracts at their boundaries.
- Compare credible options using the requirements that actually distinguish
  them. Explain costs, failure modes, and reversibility. Recommend the
  simplest option that meets the known needs and name any condition that
  would change the recommendation.

Read [decisions and validation](references/decisions-and-validation.md) for
choices spanning several boundaries, hard-to-reverse decisions, or designs
that depend on an unverified assumption.

## Validate the design

1. Trace a representative successful flow from its trigger to its outcome.
   Identify the components, data, and decisions at important boundaries.
2. Walk through a relevant failure or interruption. Show how the system
   observes it, handles recovery, and preserves required behavior. Verify
   which guarantees depend on another component or an external contract.
3. Summarize the decision, its tradeoff, what remains uncertain, and a
   targeted check or prototype that could resolve that uncertainty.

Keep diagrams and decision records proportionate to the scope. A design
proposal calls for the agreed level of detail and scope of file changes.
