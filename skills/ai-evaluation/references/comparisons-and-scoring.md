# Compare AI behavior and score the evidence

## Design the comparison

Choose observable criteria for the task and identify outcomes that are
unacceptable regardless of an aggregate score. If a change involves several
components, first compare the complete workflows. Use a focused ablation
to test an individual contribution where the comparison remains meaningful.
Run comparable inputs and settings, and keep development examples separate
from cases reserved to check generalization.

## Score behavior from evidence

Prefer deterministic checks for parseability, required fields, or observed
state transitions. Use explicit rubrics for quality judgments. For a
model-based judge, confirm its decisions against some independently reviewed
examples. Check whether reversing response order or varying length and style
changes judgments while the substance remains equivalent.

Record scores by criterion, disagreement, number of runs, and uncertainty.
Keep an absent trace separate from confirmed tool use or skill detection.
Explain which observed difference matters to the decision and which would
need more runs or a different example.
