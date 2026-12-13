---
name: ai-evaluation
description: Evaluate AI behavior with repeatable tasks and observable criteria. Use to compare prompts, skills, retrieval, or model workflows and interpret their results.
---

# AI Evaluation

State the behavior to evaluate, the baseline, and what decision the result
will inform. Define observable criteria before seeing the outputs.

- Use representative, boundary, and negative cases as relevant. Keep
  expected answers and scoring criteria outside the assistant's workspace.
  Use synthetic or shareable inputs and keep private traces protected.
- Compare conditions with the same inputs, model, and settings except for
  the intended difference. Use fresh sessions where history would affect
  the result. Record exact versions and distinguish missing traces from
  confirmed activation or execution.
- Assess factual correctness, grounding, and behavior against explicit
  criteria. For retrieval, assess the evidence returned separately from
  the answer it supports. Score automatic selection separately from
  answer quality.
- Report sample sizes, observed variation, and any cost or latency actually
  measured. Separate deterministic checks from model behavior and qualify
  conclusions based on a small sample.

Read [comparisons and scoring](references/comparisons-and-scoring.md) when
attributing a change to one component, designing a rubric, or using a model to
score qualitative outputs.
