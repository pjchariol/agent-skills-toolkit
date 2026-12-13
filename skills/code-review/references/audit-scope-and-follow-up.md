# Scope an audit and verify follow-up changes

## Establish the scope and depth

Start with the requirements, public contracts, and components whose failure
would have the greatest consequences. Record the revision, areas inspected,
behaviors covered, depth of review, and any missing evidence that limits the
conclusion. Trace tool findings to the relevant implementation and consumer
before treating them as findings.

## Separate impact, confidence, and repair order

Describe the consequence and who experiences it. State how strongly the code
and existing checks support the finding. A high-impact suspicion may warrant
verification before repair. When findings depend on one another, identify the
repair that needs to happen first.

Ground compatibility findings in a specific consumer and contract. Ground
maintainability findings in a concrete cost, such as two implementations of the
same rule that already disagree.

## Return to the reported scenario after a correction

Recheck the behavior that produced the finding, then check dependent callers
and preserved invariants when the change crosses a shared boundary. Report
whether resolution was established by inspection or an observed check. Keep
remaining evidence gaps and newly discovered defects visible.
