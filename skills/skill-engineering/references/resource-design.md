# Design supporting resources

## Adapt a long prompt

Read the existing skill and the source before deciding what to move or remove.
Identify choices that change the response, constraints that govern side
effects, checks that distinguish success from failure, and examples that clarify
an ambiguous case. Merge repeated directions and preserve exceptions that
would change what the agent does. Rewrite private examples with fictional data
and keep the original source outside shared skill files.

Keep constraints close to the decision they govern. Place a rule that applies
on every invocation in `SKILL.md`. Place a procedure that applies only to a
specific mode in a linked reference, and name the condition for reading it.
Preserve the existing workflow when someone uses the skill for a simple
request.

## Choose files for how they will be used

- Put a scenario guide, schema, or decision table in `references/` when the
  agent needs to read it to complete that part of the task.
- Put a template, document, or visual file in `assets/` when it will be copied
  or adapted into a deliverable. Link to it from the instruction that uses it.
- Put a repeatable transformation or check in `scripts/` when deterministic
  execution improves reliability. Explain its inputs, outputs, and side
  effects at the call site. Use tools that are available in the target
  environment or state the dependency.

## Check what the revision preserved

Choose a representative case that would fail if an important source rule were
lost. Define the expected decision or result before running the trial. For
conditional resources, check whether the agent can find the right file for
that case and handle a simple request without opening unrelated files.
Record whether the rule was checked by inspection or observed in a session.

When neighboring skills overlap, use a shared scenario and identify which
skill should own the outcome. Keep a project-specific preference in the
appropriate local guidance when it does not belong in the shared method.
For a private source, keep a local note of where significant requirements
were preserved when that traceability is needed.
