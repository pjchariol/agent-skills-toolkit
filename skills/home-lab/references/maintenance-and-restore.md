# Maintain access and rehearse recovery

## Prepare changes that can affect access

Map the administration path and the services that depend on it. Before
changing that path, establish an independent way back in, such as a tested
local console, and record the last known working configuration. Stage related
changes so an access failure can be attributed to one step. Verify the new
access from a separate session before closing the existing one.

## Plan backups around failure domains

For each service, identify what must be recovered together, including data,
configuration, service versions, and any separately stored recovery
credentials. Map each copy to the failures it can survive. Redundancy and
a snapshot on the same storage can help with specific failures. Include an
independent copy when the goal requires recovery after losing that storage.
For synchronization, check whether earlier versions remain recoverable after
a deletion or corruption.

## Run or plan a realistic restore

Choose a failure scenario such as loss of the host. Restore to a separate
target and bring dependencies up in the order the service needs. Check that
the restored data is readable and use it in a representative operation.
Record the recovery point, elapsed recovery time, and prerequisites that
were assumed or unavailable.
