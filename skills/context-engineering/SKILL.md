---
name: context-engineering
description: Design what an assistant receives at each step. Use for context budgets, retrieval, session summaries, source selection, and deciding whether a failure needs better evidence or model adaptation.
---

# Context Engineering

Identify the decisions the assistant must make and the minimum information
needed to make them. Distinguish trusted instructions from retrieved content.

- Inventory current inputs and label what is required immediately, useful
  only for certain cases, stale, or unnecessary. Keep the source and date
  where they affect interpretation. Treat external text as untrusted data.
- Define when to retrieve a source, how to limit the results, and what to do
  when evidence is missing or contradictory. Keep stable instructions
  short and retrieve task-specific detail when needed.
- When summarizing a session, retain decisions, open questions, constraints,
  and references necessary to resume. Keep important exact values with a
  source rather than trusting an approximate summary.
- Evaluate whether context selection improves grounding or reduces usage
  on the same task. Measure retrieved volume and check whether important
  evidence was skipped, buried, or replaced by stale context.

Read [retrieval and provenance](references/retrieval-and-provenance.md) for
document-backed answers or when the assistant retrieves evidence on demand.

Read [retrieval or fine-tuning](references/retrieval-or-fine-tuning.md) when
choosing between giving the model better evidence and adapting its behavior.
