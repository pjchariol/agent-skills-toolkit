# Design interaction states and evaluate the flow

## Specify what the interface does at each state

For actions involving input or waiting, describe the initial state, the
trigger, progress, success, and failure. Show where data is retained and
where the user can retry or cancel. Keep field errors associated with their
inputs and explain what the user can do next. Consider a repeated submission
and interruption when they can change the outcome.

Trace keyboard navigation and focus through the actual task, including
validation, dialogs, and a return from failure. Check that labels, feedback,
and status work without relying on color or pointer interaction. Include
narrow layouts or assistive technology when relevant to the audience.

## Make assistant behavior visible where it affects the user

Show what the assistant can access, what it used, and where results remain
uncertain. For external actions, show the pending action, the expected effect,
and how the user can approve, change, or cancel it when confirmation
applies. Distinguish a simulated result from an observed outcome.

## Evaluate a representative task

Give the participant a realistic goal without revealing the intended route.
Observe completion, errors, requests for help, and recovery. Include an
alternate state when it carries meaningful risk. Separate findings from
observed sessions and findings from design inspection.
