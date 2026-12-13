# Guided onboarding

## Plan around what the user wants to do alone

Use the user's role, prior knowledge, available time, and first expected task to
pick a starting feature. Establish whether they need a general explanation,
independent navigation, the ability to trace behavior, or preparation for a
change. For a staged walkthrough, choose milestones that make progress toward
that objective, such as finding the entry point, following a state change, and
locating the contract and relevant test.

Teach an unfamiliar framework concept where it explains a specific line,
configuration, or transition in the project. Use actual file paths and symbols
so the user can repeat the investigation later.

## Check understanding during the walkthrough

At an agreed milestone, summarize what the evidence established and what
remains open. Give one task at the user's intended level of autonomy.

- For navigation, ask them to find the entry point of a nearby feature.
- For reasoning about behavior, ask them to predict where a change in input
  appears next and find the code or assertion that confirms it.
- For a future change, ask them to identify the edit point, one invariant, and
  a test or consumer that could reveal a regression.

When they respond, identify the step they can already perform and revisit any
gap using the code. In a paced walkthrough, continue past the agreed milestone
after the user opts to proceed.

## Leave a guide the user can resume

For a longer exploration, record the feature, its entry point, the files to
follow, and the evidence used. Capture unresolved questions and the next
specific file, contract, or person that could answer each one. Note what the
user demonstrated independently when that was part of the objective. Produce
notes or diagrams in the agreed format and write files only within the
authorized scope.
