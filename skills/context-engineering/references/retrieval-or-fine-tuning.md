# Choose retrieval or fine-tuning

## Separate missing evidence from behavior

State the observed failure and give the baseline assistant the correct,
current passages as a diagnostic comparison. If the answer improves when
given those passages, investigate retrieval, filtering, ranking, or context
assembly. If the assistant still fails with good evidence, check instructions,
examples, and output validation before attributing the failure to the model.

Use retrieval-augmented generation (RAG) when an answer depends on documents
that change, need citations, or have access restrictions. Keep source versions
and access rules with the retrieval layer. Use deterministic checks for
output properties that software can verify.

Consider fine-tuning when a stable, measurable behavior remains weak after
simpler changes and there are adequate examples of the intended behavior.
Check training data quality, rights, and privacy, and keep evaluation cases
separate. Use retrieval for current facts in a hybrid design when the behavior
and evidence problems both justify separate work.

## Compare before committing to a change

Hold the model and cases fixed when comparing evidence or prompts. Compare a
tuned candidate with the same retrieval and tasks when tuning is justified.
Measure correctness and citation support separately from format and behavior.
Include a changed document and a missing or inaccessible source when these
conditions matter. Compare operational costs and maintenance as well as scores
and record which evidence would change the recommendation.
