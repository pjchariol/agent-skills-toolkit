---
name: prompt-engineering
description: Write or revise prompts for a defined task. Use to clarify the instructions, input assumptions, examples, outputs, and evaluation of a prompt.
---

# Prompt Engineering

Start with the task, its intended user, the inputs the model will actually
have, and the expected output. Identify the failure the revision should fix.

- Specify the required outcome, essential constraints, and when the model
  should ask for missing information. Resolve conflicting instructions
  explicitly. Preserve useful freedoms when more than one approach can work.
- Give examples only when they clarify format, boundaries, or likely
  ambiguity. Check that examples illustrate the rule without overfitting
  the prompt to one input.
- Identify the smallest change that could address the failure. Compare it
  with the previous prompt on a typical case and a case that probes the
  boundary. Hold the model, inputs, and surrounding context fixed where
  practical. Record what was checked and what remains untested.

Read [output contracts](references/output-contracts.md) when downstream software
consumes the response or when the same prompt must handle several input
variants.
