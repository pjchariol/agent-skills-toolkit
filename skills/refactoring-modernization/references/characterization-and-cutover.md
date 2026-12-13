# Preserve behavior through an incremental migration

## Characterize the behavior that consumers depend on

Inventory observable behavior across callers, including failure responses and
side effects. Use representative inputs to establish the baseline. Label a
characterization check as a record of observed behavior. If it captures a
suspected defect, decide separately whether to preserve it temporarily or
correct it through an agreed behavior change.

Choose assertions at a stable boundary so they survive implementation changes.
Run relevant checks against the original behavior when authorized and record
what was established by reading alone.

## Plan viable intermediate states

For each stage, identify which callers use the old interface, which can move,
what contract or adapter supports coexistence, and what data changes cross the
boundary. Name the checks for moving forward and for halting the switch.

Move a representative path first and verify its behavior alongside callers
still using the old path. Retire compatibility code only when the evidence
shows remaining consumers can move or have moved. If a step changes stored
data, plan recovery for that data separately from restoring the code.
