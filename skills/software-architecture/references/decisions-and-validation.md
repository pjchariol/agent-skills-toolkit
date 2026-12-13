# Record and validate architecture decisions

## Work through boundaries

Describe measurable quality goals with the scenario, workload, and threshold
when known. Identify the owner of the data and invariants, the consumer, and
the public contract at each relevant boundary. For distributed flows, state
when partial results are visible and trace interruption, retries, or duplicate
work where they affect the guarantees.

Choose diagrams to answer concrete questions. A context view shows actors and
dependencies, a sequence view shows ordering, and a deployment view shows
operating dependencies. Keep names and interfaces consistent across views.

## Establish the evidence needed

Trace a representative success, a failure with state to recover, and a plausible
change that would affect the decision. For an existing system, identify how
consumers would move to the new contract and what must stay compatible
during rollout.

For a prototype, fix the assumption it tests, the workload or constraints, the
criterion for success, and what the result cannot establish. Keep conceptual
walkthroughs, prototype evidence, and production observations distinct. Defer
choices when waiting preserves useful options at acceptable cost.

## Record decisions that will matter later

Capture the status, context, alternatives, rationale, consequences, and
conditions that should trigger reconsideration. A short entry is sufficient
for a small project. When a decision is superseded, link the old and new
records and explain why the choice changed.
