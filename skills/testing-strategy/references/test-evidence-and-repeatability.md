# Design reliable tests and useful checks

## Define evidence for each risk

Connect the risk to a condition, an observable behavior, and a source for the
expected result. Use a requirement, independently calculated result, trusted
contract, or invariant. Deriving the expectation by running the same logic
can reproduce the same mistake in both places. If the exact result is hard
to predict, use a property or relationship that should hold and justify any
numeric tolerance from the expected precision.

Choose distinct cases that can change behavior, including adjacent boundary
values, state transitions, or interrupted work. Use a test double to control
conditions such as time or a dependency failure. Exercise the actual contract
at an integration boundary when the interaction itself carries the risk.

## Make failures repeatable and informative

Isolate test data and control time, random seeds, or scheduling where relevant.
Ensure the test can run independently of execution order. Use an observed
state or signal for asynchronous completion when available. Treat retries as
diagnostic evidence when investigating instability and record which conditions
explain the difference.

## Put checks where they provide feedback

Balance critical coverage, stability, and runtime. Put fast checks for
high-priority risks on frequent changes. Place slower representative tests
at an appropriate integration or deployment stage and make that placement
visible. For a regression, confirm when feasible that the test fails for the
intended reason before using a passing run as evidence of repair.
