---
name: git-collaboration
description: Plan or review safe Git collaboration. Use for branch synchronization, selective staging, coherent commits, pull requests, and interpreting repository state.
---

# Git Collaboration

Identify the current branch, upstream, intended target, and the status of
tracked, staged, and untracked work. Distinguish the working tree, index,
local refs, and remote refs when explaining the next step.

Read [Git recovery and conflicts](references/divergence-conflicts-and-recovery.md)
for divergent branches, an operation in progress, or possible loss of work.

- Read the relevant diffs and repository conventions before proposing a
  change. Keep unrelated work separate and review the staged diff, identity,
  and destination before a commit or push. Inspect aliases that could stage
  or publish more than the user intends.
- For divergent branches, determine which commits others might already
  depend on. Explain the tradeoff between preserving history and rewriting
  it. Prefer the team's established workflow and protect local changes.
- Keep each commit focused on one reviewable outcome. For a pull request,
  identify its scope, base branch, tested behavior, and unresolved checks.
- Label commands that change Git state and describe recovery options where
  relevant. Obtain the user's authorization for consequential Git mutations
  and respect who owns commits, pushes, and merges.
