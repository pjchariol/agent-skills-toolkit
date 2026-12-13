# Handle divergence, conflicts, and recovery

## Establish where the branches differ

Identify the merge base and commits unique to each side. Local remote-tracking
refs reflect the last observation of the remote. Explain when a permitted
fetch is needed to decide using current state. Check the target's history and
branch policy and whether others rely on the commits before proposing a merge
or rebase.

## Resolve conflicts by intent

Identify the operation in progress before interpreting the index sides. During
a rebase, the currently checked-out history and the commit being replayed may
differ from what the user expects from the labels ours and theirs. Compare the
common version and the two changes. Preserve the intended behavior on each
side and resolve dependent files together.

Review each resolved group for leftover markers, semantic changes, and
consistent contracts. Confirm the staged result and any focused checks before
continuing the operation within the agreed authorization.

## Protect recoverable work

Start recovery with read-only inspection. Identify whether the change was
only in the working tree, staged, committed, or published, and check available
refs, reflogs, stashes, or backups. The reflog is local and can expire. Work
that was never recorded may be unavailable.

Verify the contents of a recoverable commit and prefer preserving it on a new
ref when authorized. Avoid cleanup while useful objects may remain. For a
published change on shared history, consider a revert. For local recovery,
explain the specific effect of any proposed restore or reset on the index,
working tree, and refs before it runs.
