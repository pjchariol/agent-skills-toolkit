# Stage schema changes and verify data integrity

## Check existing data and active writers

Identify representative violations, concurrent writers, compatibility needs,
and the database engine features that affect enforcement. Decide how to stop
new violations during the migration. Confirm business rules for ambiguous rows
before merging or removing data.

Where old and new versions overlap, separate introducing compatible structures,
moving writers or readers, backfilling existing records, switching behavior,
and removing obsolete structures. Choose the ordering that preserves the
actual read and write contracts. For large changes, plan batches, checkpoints,
and what makes a retry safe after interruption.

## Define evidence and recovery for each stage

Compare representative rows and business totals as well as row counts.
Verify identifiers, relationships, null handling, and constraints that the
change is meant to preserve. Where relevant, check lock impact and concurrent
writes in a representative environment. Record exceptions and the condition
that stops further migration.

State which intermediate states the previous application version can read
and write. Treat reverting application code and recovering changed data as
separate steps. Identify the point after which forward repair or data
recovery is needed and confirm the appropriate recovery plan before execution.
